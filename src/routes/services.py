import requests
import polyline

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