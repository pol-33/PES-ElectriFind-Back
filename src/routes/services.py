from typing import List
from django.core.exceptions import ObjectDoesNotExist
import requests
import polyline
import math
import queue

from src.routes.models import Route
from src.cars.models import Car
from src.users.models import UserData


def get_user_routes(email: str) -> List[Route]:
    user = UserData.objects.get(email=email)
    return Route.objects.filter(user=user)

def save_route(
        user_email: str,
        origin: str,
        destination: str,
        created_at: str,
        car_id: int,
        battery: int
) -> Route:
    user = UserData.objects.get(email=user_email)
    route = Route(
        user=user,
        origin=origin,
        destination=destination,
        created_at=created_at,
        car_id=car_id,
        battery=battery)
    route.save()
    return route

def delete_saved_route(route_id: int) -> None:
    route = Route.objects.get(id=route_id)
    route.delete()

def delete_user_routes(email: str) -> None:
    try:
        user = UserData.objects.get(email=email)
        Route.objects.filter(user=user).delete()
    except ObjectDoesNotExist:
        pass


def dijkstra(durations, distances, n, ini_range, car_range):
    visited = [False] * n
    dur = [math.inf] * n
    dur[0] = 0
    path = [-1] * n

    # sempre comencem des del 0 pq es l'orígen
    pq = queue.PriorityQueue()
    pq.put((0, 0))

    while not pq.empty():
        node = pq.get()
        v = node[1]
        if not visited[v]:
            visited[v] = True
            for w in range(n):
                if dur[w] > dur[v] + durations[v][w] and distances[v][w] < car_range:
                    if v == 0 and distances[v][w] > ini_range:
                        continue
                    dur[w] = dur[v] + durations[v][w]
                    path[w] = v
                    pq.put((dur[w], w))

    return path


def get_distance_and_time_matrix(points):
    body = {
        "locations": points,
        "metrics": [
            "distance",
            "duration"
        ]
    }

    headers = {
        'Accept': 'application/json, application/geo+json, application/gpx+xml, img/png; charset=utf-8',
        'Authorization': '5b3ce3597851110001cf6248c37fa6fa0566442db29767959f3a9b79',
        'Content-Type': 'application/json; charset=utf-8'
    }

    response = requests.post('https://api.openrouteservice.org/v2/matrix/driving-car', json=body,
                             headers=headers).json()

    return response['durations'], response['distances']


def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


def get_points_and_filter(origin_information, destination_information, charging_points):
    # 0 -> origin, 1 -> destination, 2..n -> chargers
    points = []

    points.append([origin_information['location']['lng'], origin_information['location']['lat']])
    points.append([destination_information['location']['lng'], destination_information['location']['lat']])

    for charging_point in charging_points:
        points.append([charging_point['location']['lng'], charging_point['location']['lat']])

    # find the nearest charging point
    nearest_point = points[1]
    for i in range(2, len(points)):
        if distance(points[0], points[i]) < distance(points[0], nearest_point):
            nearest_point = points[i]

    filtered_points = [points[0], points[1], nearest_point]

    for point in points:

        found = False
        for fp in filtered_points:
            if distance(point, fp) < 0.1:
                found = True
                break

        if not found:
            filtered_points.append(point)

    return filtered_points


def get_route_charging_points(origin_information, destination_information):
    response = requests.get('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json?$limit=1600').json()

    marge = 0.1
    max_latitude = max(origin_information['location']['lat'], destination_information['location']['lat']) + marge
    min_latitude = min(origin_information['location']['lat'], destination_information['location']['lat']) - marge
    max_longitude = max(origin_information['location']['lng'], destination_information['location']['lng']) + marge
    min_longitude = min(origin_information['location']['lng'], destination_information['location']['lng']) - marge

    route_charging_points = []

    for charging_point in response:
        c_id = charging_point['id']
        c_latitude = float(charging_point['latitud'])
        c_longitude = float(charging_point['longitud'])

        if min_latitude <= c_latitude <= max_latitude and min_longitude <= c_longitude <= max_longitude:
            route_charging_points.append({
                'id': c_id,
                'power': float(charging_point['kw']),
                'location': {
                    'lat': c_latitude,
                    'lng': c_longitude
                }
            })

    return route_charging_points


def get_location_information(origin, api_key):
    response = requests.get(f'https://maps.googleapis.com/maps/api/geocode/json?address={origin}&key={api_key}').json()

    location_information = {
        'name': response['results'][0]['formatted_address'],
        'location': response['results'][0]['geometry']['location']
    }

    return location_information


def get_final_route(path, points, api_key, distances):
    start_point = str(points[0][1]) + "," + str(points[0][0])
    end_point = str(points[1][1]) + "," + str(points[1][0])

    intermediate_points = ""
    previous_point = 1

    stops = []
    distances_to_next = []

    while True:
        if path[previous_point] == 0 or path[previous_point] == -1:
            break
        if previous_point != 1:
            intermediate_points = "|" + intermediate_points
        intermediate_points = str(points[path[previous_point]][1]) + "," + str(points[path[previous_point]][0]) + intermediate_points
        stops.append(points[path[previous_point]])
        distances_to_next.append(distances[previous_point][path[previous_point]])
        previous_point = path[previous_point]

    distances_to_next.reverse()

    response = requests.get(f'https://maps.googleapis.com/maps/api/directions/json?origin={start_point}&destination={end_point}&waypoints={intermediate_points}&key={api_key}').json()
    encoded_polyline = response['routes'][0]['overview_polyline']['points']

    legs = response['routes'][0]['legs']

    route_duration = 0

    for leg in legs:
        route_duration += leg['duration']['value']

    route_duration = route_duration / 60

    return encoded_polyline, stops, distances_to_next, route_duration


def calculate_stop_duration(power, car_battery, car_range, distance, prev_range):
    range_to_add = abs(distance - prev_range)
    battery_to_charge = (car_battery / car_range) * range_to_add
    return int((battery_to_charge / power) * 60)


def calculate_stops(stops, car_battery, charging_points, distances_to_next, car_range, ini_range):
    total_stops_duration = 0
    stops_result = []
    prev_range = ini_range
    for i, stop in enumerate(stops):
        power = 50
        stop_duration = calculate_stop_duration(power, car_battery, car_range, distances_to_next[i], prev_range)
        total_stops_duration += stop_duration

        stops_result.append({
            'duration': str(stop_duration) + ' min',
            'location': {
                'lat': stop[1],
                'lng': stop[0]
            }
        })

        prev_range = 0

    return stops_result, total_stops_duration


def calculate_total_duration(stops_duration, route_duration):
    total_duration = stops_duration + route_duration
    hours = total_duration // 60
    minutes = total_duration % 60

    result = ''
    if hours != 0:
        result += str(int(hours)) + 'h '
    result += str(int(minutes)) + 'min'

    return result


def find_route(origin, destination, ini_range, car_range, car_battery, api_key):
    origin_information = get_location_information(origin, api_key)

    destination_information = get_location_information(destination, api_key)

    charging_points = get_route_charging_points(origin_information, destination_information)

    all_points = get_points_and_filter(origin_information, destination_information, charging_points)

    durations, distances = get_distance_and_time_matrix(all_points)

    path = dijkstra(durations, distances, len(all_points), ini_range, car_range)

    if path[1] == -1:
        raise Exception('No tens prou bateria o autonomia per arribar a aquest destí')

    encoded_polyline, stops, distances_to_next, route_duration = get_final_route(path, all_points, api_key, distances)

    calculated_stops, stops_duration = calculate_stops(stops, car_battery, charging_points, distances_to_next, car_range, ini_range)

    total_duration = calculate_total_duration(stops_duration, route_duration)

    response = {
        'start_address': origin_information['name'],
        'start_location': origin_information['location'],
        'end_address': destination_information['name'],
        'end_location': destination_information['location'],
        'total_duration': total_duration,
        'stops': calculated_stops,
        'points': polyline.decode(encoded_polyline)
    }

    return response

def get_route(origin, destination, car_id, battery_percentage, api_key):

    if not 0 < battery_percentage <= 100:
        raise Exception("El percentatge de bateria ha de ser un valor entre l'1 i el 100")

    car = Car.objects.get(id=car_id)
    car_battery = car.battery_kwh
    car_range = car.range_km * 1000
    ini_range = car_range * (battery_percentage / 100)
    return find_route(origin, destination, ini_range, car_range, car_battery, api_key)

