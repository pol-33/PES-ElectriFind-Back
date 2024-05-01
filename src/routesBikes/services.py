import math
import requests
import polyline
from src.bike_stations.services import getAllBikeStationsLocalitzations


def get_total_rute(origin: str, destination: str, api_key: str):

    origin_station = get_nearest_bike_station(origin, api_key)               # estacion más cercana al origen

    destination_station = get_nearest_bike_station(destination, api_key)     # estacion más cercana al destino

    route_to_origin_station = get_route(origin, origin_station, api_key, mode='walking')    # ruta origen - estacion bicis

    route_between_stations = get_route(origin_station, destination_station, api_key, mode='bicycling')    # ruta entre estaciones de bici

    route_from_destination_station = get_route(destination_station, destination, api_key, mode='walking')   # ruta estacion bici - destino

    return {
        'origin_station': origin_station,
        'destination_station': destination_station,
        'route_to_origin_station': route_to_origin_station,
        'route_between_stations': route_between_stations,
        'route_from_destination_station': route_from_destination_station,
    }


def get_nearest_bike_station(location: str, api_key: str):

    bike_stations = getAllBikeStationsLocalitzations()

    # transformamos la location a coordenadas
    url = f'https://maps.googleapis.com/maps/api/geocode/json?address={location}&key={api_key}'
    response = requests.get(url).json()

    lat = response['results'][0]['geometry']['location']['lat']
    lng = response['results'][0]['geometry']['location']['lng']

    coords_location = (lat, lng)

    # buscamos el punto más cercano
    min_distance = float('inf')
    nearest_station = None

    for station in bike_stations:
        station_coords = ((station['latitud']), (station['longitud']))

        distance = math.dist(coords_location, station_coords)

        if distance < min_distance:
            min_distance = distance
            nearest_station = station

    return nearest_station



def get_route(origin: str, destination: str, api_key: str, mode:str):

    url = f'https://maps.googleapis.com/maps/api/directions/json?origin={origin}&destination={destination}&mode={mode}&key={api_key}'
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
        'mode': mode,
        'start_address': start_address,
        'start_location': start_location,
        'end_address': end_address,
        'end_location': end_location,
        'points': points
    }

    return route



