import pandas as pd

from src.charging_points.models import ChargingPointEvaluation, FavoriteChargingPointData as Fav
from src.payments.models import ChargingSession
from src.users.models import UserData


def calculate_price(kw):
    if kw < 12:
        return 0.15
    elif kw < 70:
        return 0.36
    else:
        return 0.66


def check_if_occupied(id):
    return ChargingSession.objects.filter(charger_id=id, end_time=None).count() > 0


def getAllChargingPointsLocalitzations():
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json?$limit=2000')
    #df = df.filter(items=['id', 'latitud', 'longitud'])
    df = df.drop(columns=['promotor_gestor', 'acces', 'ac_dc', 'adre_a', 'codiprov', 'nplaces_estaci', 'tipus_vehicle', 'geocoded_column', ':@computed_region_bh64_c7uy', ':@computed_region_wvic_k925'])
    df = df.rename(columns={"id": "charging_point_id", "designaci_descriptiva": "adreca", "tipus_connexi": "connexio"})

    # Add a column for the price based on the power of the charging point, rounding to 4 decimals
    df['preu'] = df['kw'].apply(calculate_price)
    df['occupied'] = df['charging_point_id'].apply(check_if_occupied)
    df['occupied_by_you'] = False
    return df.to_dict(orient="records")


def getChargerTypes():
    #df = getAllChargingPointsLocalitzations()
    conections = ["MENNEKES", "Schuko", "TESLA", "MENNEKES.M", "MENNEKES.F", "CCS Combo2", "ChadeMO"]
    #typeSet = { df[0]['connexio'] }
    #for x in df:
    #    typeSet.add(x['connexio'])
    #df = list(filter(None, df))
    return conections


def getFilteredChargingPointsLocations(minkw, maxkw, stars, typeChrg):
    df = getAllChargingPointsLocalitzations()
    for i in range(len(df)):
        charging_rating = 0
        info = ChargingPointEvaluation.objects.filter(charging_point_id=df[i]['charging_point_id'])
        for j in info:
            charging_rating += j.getRating()
        if len(info) != 0:
            charging_rating = float(charging_rating) / float(len(info))
        if (typeChrg is not None and typeChrg not in df[i]['connexio']) or (minkw is not None and maxkw is not None and (df[i]['kw'] < int(minkw) or df[i]['kw'] > int(maxkw))) or (stars is not None and charging_rating < float(stars) - 0.5):
            df[i] = None
    df = list(filter(None, df))
    return df


def getChargingPointInfo(id, user_email=None) -> str:
    df = getAllChargingPointsLocalitzations()
    result = "not found"
    for ind in df:
        if int(ind['charging_point_id']) == int(id):
            result = ind
            charger_session = ChargingSession.objects.filter(charger_id=id, end_time=None).first()
            if charger_session and user_email:
                user = UserData.objects.get(email=user_email)
                result['occupied_by_you'] = charger_session.user == user
            break
    return result


def getUserSavedFavoriteChargingPoints(user_email: str):
    user = UserData.objects.get(email=user_email)
    saved_favs = Fav.objects.filter(user=user)
    favorites = []
    df = getAllChargingPointsLocalitzations()
    array = []
    for x in saved_favs:
        favorites.append(int(x.getChrgId()))
    favorites.sort()
    for x in df:
        for f in favorites:
            if int(x['charging_point_id']) == f:
                array.append(x)
                break
            elif int(x['charging_point_id']) < f:
                break
    return array


def saveFavoriteChargingPoints(user_email: str, fav_id: str) -> Fav:
    localUser = UserData.objects.get(email=user_email)
    fav_to_save = Fav(user=localUser, charging_point_id=fav_id)
    fav_to_save.save()
    return fav_to_save


def deleteSavedFavoriteChargingPoints(fav_id: str, user_email: str) -> None:
    localUser = UserData.objects.get(email=user_email)
    fav = Fav.objects.get(charging_point_id=fav_id, user=localUser)
    fav.delete()


def getChargingPointsOfLocation(lat: float, long: float) -> str:
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json?$limit=2000')
    #df = df.filter(items=['id', 'latitud', 'longitud'])
    df = df.drop(columns=['promotor_gestor', 'acces', 'ac_dc', 'adre_a', 'codiprov', 'nplaces_estaci', 'tipus_vehicle', 'geocoded_column', ':@computed_region_bh64_c7uy', ':@computed_region_wvic_k925'])
    df = df.rename(columns={"id": "charging_point_id", "designaci_descriptiva": "adreca", "tipus_connexi": "connexio"})

    # Add a column for the price based on the power of the charging point, rounding to 4 decimals
    df['preu'] = df['kw'].apply(calculate_price)

    # Calculate latitude and longitude range
    min_lat, max_lat = lat - float(0.01), lat + float(0.01)
    min_long, max_long = long - float(0.01), long + float(0.01)

    # Filter based on latitude and longitude range
    df = df[(df['latitud'] >= min_lat) & (df['latitud'] <= max_lat) & (df['longitud'] >= min_long) & (df['longitud'] <= max_long)]
    
    result = df.to_json(orient="records")
    return result
    

