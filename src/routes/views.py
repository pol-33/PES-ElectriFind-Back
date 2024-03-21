import requests

from django.shortcuts import render
from django.conf import settings
from django.http import JsonResponse

def obtener_ruta(request):

    if request.method == 'GET':
        origen = request.GET.get('origen')
        destino = request.GET.get('destino')
        api_key = request.GET.get('key')

        # Solicitamos a la API
        if origen and destino and api_key:
            url = f'https://maps.googleapis.com/maps/api/directions/json?origin={origen}&destination={destino}&key={api_key}'
            response = requests.get(url)
            data = response.json()

            if data['status'] == 'OK':
                ruta = data['routes'][0]
                return JsonResponse({'ruta': ruta})
            else:
                return JsonResponse({'error': 'Error al obtener la ruta'}, status=400)
        else:
            return JsonResponse({'error': 'Faltan parametros'}, status=400)

    else:
        return JsonResponse({'error': 'Método no permitido'}, status=405)


def cancelar_ruta(request):
    if request.method == 'POST':
        #acabar de implementar
        return JsonResponse({'mensaje': 'Ruta cancelada con exito'})

    else:
        return JsonResponse({'error':'Metodo no permitido'}, status=405)
