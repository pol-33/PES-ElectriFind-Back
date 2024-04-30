import requests
import polyline
import json
import src.charging_points.services as getAllChargingPointsLocalitzations


def get_total_rute(origin: str, destination: str, api_key: str):

    origin_station = get_nearest_bike_station(origin)               # estacion más cercana al origen

    #destination_station = get_nearest_bike_station(destination)     # estacion más cercana al destino

    route_to_origin_station = get_route(origin, origin_station, api_key)    # ruta origen - estacion bicis

    #route_between_stations = get_route(origin_station, destination_station, api_key)    # ruta entre estaciones de bici

    #route_from_destination_station = get_route(destination_station, destination, api_key)   # ruta estacion bici - destino

    return {
        'origin_station': origin_station,
        # 'destination_station': destination_station
        'route_to_origin_station': route_to_origin_station,
       # 'route_from_destination_station': route_from_destination_station,
       # 'route_between_stations': route_between_stations,
    }

def get_route(origin: str, destination: str, api_key: str):

    url = f'https://maps.googleapis.com/maps/api/directions/json?origin={origin}&destination={destination}&key={api_key}'
    route_data = requests.get(url).json()

    distance = route_data['routes'][0]['legs'][0]['distance']['text']
    duration = route_data['routes'][0]['legs'][0]['duration']['text']

    start_address = route_data['routes'][0]['legs'][0]['start_address']
    start_location = route_data['routes'][0]['legs'][0]['start_location']

    end_address = route_data['routes'][0]['legs'][0]['end_address']
    end_location = route_data['routes'][0]['legs'][0]['end_location']

    encoded_polyline = route_data['routes'][0]['overview_polyline']['points']
    points = polyline.decode(encoded_polyline)

    route = {
        'distance': distance,
        'duration': duration,
        'start_address': start_address,
        'start_location': start_location,
        'end_address': end_address,
        'end_location': end_location,
        'points': points
    }

    return route


def get_nearest_bike_station(location: str):

    charging_points_str = getAllChargingPointsLocalitzations()  # cogemos los json (x ahora, coches)

    charging_points = json.loads(charging_points_str)  # los transformamos a json

    barcelona_coords = (41.3851, 2.1734)  # Coordenadas de bcn

    min_distance = float('inf')
    nearest_station = None


    for point in charging_points:
        point_coords = (float(point['latitud']), float(point['longitud']))

        distance = ((barcelona_coords[0] - point_coords[0]) ** 2 + (barcelona_coords[1] - point_coords[1]) ** 2) ** 0.5

        if distance < min_distance:
            min_distance = distance
            nearest_station = point

    return f"{nearest_station['latitud']},{nearest_station['longitud']}"