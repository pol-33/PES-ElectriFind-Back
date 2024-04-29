import requests
import polyline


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


def get_nearest_bike_station(location: str):        # como parametro, el punto donde queremos buscar las bicis, quiza tmb cal añadir la lista de puntos de bici


    return 0