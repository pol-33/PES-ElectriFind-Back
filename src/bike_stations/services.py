import pandas as pd
import requests

from src.bike_stations.models import FavoriteBikeStation as Fav
from src.users.models import UserData

def getAllBikeStationsLocalitzations():
    authorization = 'c5276f4a6bcc70fd156d36165cc3c2a4424c55bf0014b0c59a00cb5f92aea991'
    r = requests.get('https://opendata-ajuntament.barcelona.cat/data/ca/dataset/informacio-estacions-bicing/resource/f60e9291-5aaa-417d-9b91-612a9de800aa/download/recurs.json', headers={'Authorization': authorization})
    
    estat = requests.get('https://opendata-ajuntament.barcelona.cat/data/ca/dataset/estat-estacions-bicing/resource/1b215493-9e63-4a12-8980-2d7e0fa19f85/download/recurs.json', headers={'Authorization': authorization})
    estat = pd.DataFrame(estat.json())
    estat = pd.DataFrame(estat['data'][0])
    estat['num_bikes_available_mechanical'] = pd.DataFrame(estat['num_bikes_available_types'].to_list())['mechanical']
    estat['num_bikes_available_electrical'] = pd.DataFrame(estat['num_bikes_available_types'].to_list())['ebike']
    estat = estat.filter(items=['station_id', 'num_bikes_available', 'num_docks_available', 'num_bikes_available_mechanical', 'num_bikes_available_electrical'])
    
    df = pd.DataFrame(r.json())
    df = pd.DataFrame(df['data'][0])
    df = df.filter(items=['station_id', 'lat', 'lon', 'altitude', 'address', 'post_code', 'capacity'])
    df = df.rename(columns={'lat': 'latitud', 'lon': 'longitud', 'address':'adreca', 'altitude':'altitud', 'post_code':'codi_postal', 'capacity':'capacitat'})
    
    df = df.join(estat.set_index('station_id'), on='station_id')
    #df.merge(estat, left_on='station_id', right_on='station_id')
    return df.to_dict(orient='records')

def getBikeStationInfo(id):
    id = int(id)
    allStations = getAllBikeStationsLocalitzations()
    result = "not found"
    if id-1 < len(allStations) and int(allStations[id-1]['station_id']) == id:
        return allStations[id-1]
    for i in allStations:
        if(int(i['station_id']) == id):
            result = i
            break
    return result

def getUserSavedFavoriteBikeStations(user_email: str):
    user = UserData.objects.get(email=user_email)
    saved_favs = Fav.objects.filter(user=user)

    favorites = []
    df = getAllBikeStationsLocalitzations()
    array = []
    for x in saved_favs:
        favorites.append(int(x.getStationId()))
    favorites.sort()
    for x in df:
        for f in favorites:
            if int(x['station_id']) == f:
                array.append(x)
                break
            elif int(x['station_id']) < f:
                break
    return array

def saveFavoriteBikeStations(user_email: str, fav_id: str) -> Fav:
    user = UserData.objects.get(email=user_email)
    fav_to_save = Fav(user=user, bikeStation_id=fav_id)
    fav_to_save.save()
    return fav_to_save

def deleteSavedFavoriteBikeStations(fav_id:str, user_email: str) -> None:
    fav = Fav.objects.get(bikeStation_id=fav_id, user=user_email)
    fav.delete()