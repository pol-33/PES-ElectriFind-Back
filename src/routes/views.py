from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from src.routes.services import get_route


class GetRouteAPIView(APIView):
    def get(self, request):
        try:
            origin = request.GET.get('origin')
            destination = request.GET.get('destination')
            api_key = request.GET.get('apiKey')
            car_id = request.GET.get('carId')
            battery_percentage = int(request.GET.get('batteryPercentage'))
            route = get_route(origin, destination, car_id, battery_percentage, api_key)
            return Response(route, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
