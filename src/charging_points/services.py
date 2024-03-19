import pandas as pd
from sodapy import Socrata

#client = Socrata("analisi.transparenciacatalunya.cat", None)
#results = client.get("tb2m-m33b", limit=1500)
#print(results)
#results_df = pd.DataFrame.from_records(results)


def getAllChargingPointsLocalitzations():
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json')
    df = df.filter(items=['id', 'latitud', 'longitud'])
    result = df.to_json(orient="records")
    return result

def getChargingPointInfo(id):
    df = pd.read_json('https://analisi.transparenciacatalunya.cat/resource/tb2m-m33b.json')
    df = df.drop(columns=['promotor_gestor', 'acces', 'ac_dc', 'adre_a', 'codiprov', 'nplaces_estaci', 'tipus_vehicle', 'geocoded_column', ':@computed_region_bh64_c7uy', ':@computed_region_wvic_k925'])
    df = df.rename(columns={"designaci_descriptiva": "adreca", "tipus_connexi": "connexio"})
    
    result = "nothing"
    for ind in df.index:
        if(str(df['id'][ind]) == id):
            result = ('{"id": "' +  str(df['id'][ind]) + 
                      '", "adreca": "' + str(df['adreca'][ind]) +
                      '", "tipus_velocitat": "' + str(df['tipus_velocitat'][ind]) + 
                      '", "connexio": "' + str(df['connexio'][ind]) + 
                      '", "latitud": ' + str(df['latitud'][ind]) + 
                      ', "longitud": ' + str(df['longitud'][ind]) + 
                      ', "kw": ' + str(df['kw'][ind]) + 
                      ', "provincia": "' + str(df['provincia'][ind]) + 
                      '", "municipi": "' + str(df['municipi'][ind]) + 
                      '", "codimun": "' + str(df['codimun'][ind]) + 
                      '"}')
            break
    return result