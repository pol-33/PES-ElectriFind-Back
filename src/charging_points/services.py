import pandas as pd
from sodapy import Socrata

client = Socrata("analisi.transparenciacatalunya.cat", None)
results = client.get("tb2m-m33b", limit=1500)
#results_df = pd.DataFrame.from_records(results)

df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json')
print(df.tail(1))

def getAllChargingPointsLocalitzations():
    results = client.get("tb2m-m33b", limit=1500)
    return results

def getChargingPointInfo(id: int):
    results = client.get("tb2m-m33b", limit=1500)
    result = 0
    i = 0
    for x in results:
        if (i == id): #cambia la condicion
            result = x
            break
        i += 1
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json')
    return df.tail(1)#result