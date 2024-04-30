import pandas as pd
import requests
from sodapy import Socrata
from typing import List, Set

#client = Socrata("analisi.transparenciacatalunya.cat", None)
#results = client.get("tb2m-m33b", limit=1500)
#print(results)
#results_df = pd.DataFrame.from_records(results)
from src.bike_stations.models import FavoriteBikeStation as Fav
from src.users.models import UserData

def getAllBikeStationsLocalitzations():
    r = requests.get('https://opendata-ajuntament.barcelona.cat/data/ca/dataset/informacio-estacions-bicing/resource/f60e9291-5aaa-417d-9b91-612a9de800aa/download/recurs.json', headers={'Authorization': 'c5276f4a6bcc70fd156d36165cc3c2a4424c55bf0014b0c59a00cb5f92aea991'})
    df = pd.DataFrame(r.json())
    df = pd.DataFrame(df['data'][0])
    df = df.filter(items=['station_id', 'lat', 'lon', 'altitude', 'address', 'post_code', 'capacity'])
    return df.to_dict(orient="records")

def getBikeStationInfo(id):
    df = getAllBikeStationsLocalitzations()
    result = "not found"
    for ind in df:
        if(ind['station_id'] == int(id)):
            result = ind
            break
    return result

def getUserSavedFavoriteBikeStations(user_email: str):
    user = UserData.objects.get(email=user_email)
    saved_favs = Fav.objects.filter(user=user)
    array = []
    for x in saved_favs:
        array.append(getBikeStationInfo(x.getStationId()))
    return array

def saveFavoriteBikeStations(user_email: str, fav_id: str) -> Fav:
    user = UserData.objects.get(email=user_email)
    fav_to_save = Fav(user=user, bikeStation_id=fav_id)
    fav_to_save.save()
    return fav_to_save

def deleteSavedFavoriteBikeStations(fav_id:str, user_email: str) -> None:
    fav = Fav.objects.get(bikeStation_id=fav_id, user=user_email)
    fav.delete()
