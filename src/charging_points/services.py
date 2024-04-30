import pandas as pd
from sodapy import Socrata
from typing import List, Set

#client = Socrata("analisi.transparenciacatalunya.cat", None)
#results = client.get("tb2m-m33b", limit=1500)
#print(results)
#results_df = pd.DataFrame.from_records(results)
from src.charging_points.models import FavoriteChargingPointData as Fav
from src.users.models import UserData
from src.users.models import UserManager

def getAllChargingPointsLocalitzations() -> str:
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json')
    df = df.filter(items=['id', 'latitud', 'longitud'])
    result = df.to_json(orient="records")
    return result

def getChargingPointsOfLocation(lat: float, long: float) -> str:
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json')
    df = df.filter(items=['id', 'latitud', 'longitud'])
    
    # Convert 'latitud' and 'longitud' to numeric type
    df['latitud'] = pd.to_numeric(df['latitud'], errors='coerce')
    df['longitud'] = pd.to_numeric(df['longitud'], errors='coerce')

    # Calculate latitude and longitude range
    min_lat, max_lat = lat - float(0.01), lat + float(0.01)
    min_long, max_long = long - float(0.01), long + float(0.01)

    # Filter based on latitude and longitude range
    df = df[(df['latitud'] >= min_lat) & (df['latitud'] <= max_lat) & (df['longitud'] >= min_long) & (df['longitud'] <= max_long)]
    
    result = df.to_json(orient="records")
    return result

def getChargingPointInfo(id) -> str:
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json')
    df = df.drop(columns=['promotor_gestor', 'acces', 'ac_dc', 'adre_a', 'codiprov', 'nplaces_estaci', 'tipus_vehicle', 'geocoded_column', ':@computed_region_bh64_c7uy', ':@computed_region_wvic_k925'])
    df = df.rename(columns={"designaci_descriptiva": "adreca", "tipus_connexi": "connexio"})
    
    result = "nothing"
    for ind in df.index:
        if(str(df['id'][ind]) == id):
            result = ("{\"id\": \"" +  str(df['id'][ind]) + 
                      "\", \"adreca\": \"" + str(df['adreca'][ind]) +
                      "\", \"tipus_velocitat\": \"" + str(df['tipus_velocitat'][ind]) + 
                      "\", \"connexio\": \"" + str(df['connexio'][ind]) + 
                      "\", \"latitud\": " + str(df['latitud'][ind]) + 
                      ", \"longitud\": " + str(df['longitud'][ind]) + 
                      ", \"kw\": " + str(df['kw'][ind]) + 
                      ", \"provincia\": \"" + str(df['provincia'][ind]) + 
                      "\", \"municipi\": \"" + str(df['municipi'][ind]) + 
                      "\", \"codimun\": \"" + str(df['codimun'][ind]) + 
                      "\"}")
            break
    return result

def getUserSavedFavoriteChargingPoints(user_email: str) -> str:
    user = UserData.objects.get(email=user_email)
    saved_favs = Fav.objects.filter(user=user)
    firstTime = True
    rawdata = '['
    
    for x in saved_favs:
        cp_info = getChargingPointInfo(x.getChrgId())
        if (cp_info != "nothing"):
            if (firstTime):
                firstTime = False
            else:
                rawdata += ", "
            rawdata += cp_info
    rawdata += ']'
    return rawdata

def saveFavoriteChargingPoints(user_email: str, fav_id: str) -> Fav:
    localUser = UserData.objects.get(email=user_email)
    fav_to_save = Fav(user=localUser, chargingPoint_id=fav_id)
    fav_to_save.save()
    return fav_to_save

def deleteSavedFavoriteChargingPoints(fav_id: str, user_email: str) -> None:
    localUser = UserData.objects.get(email=user_email)
    fav = Fav.objects.get(chargingPoint_id=fav_id, user=localUser)
    fav.delete()