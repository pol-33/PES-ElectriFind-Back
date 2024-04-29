from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from src.routesBikes.services import get_total_rute


class GetRouteBikeAPIView(APIView):
    def get(self, request):
        try:
            origin = request.GET.get('origin')
            destination = request.GET.get('destination')
            api_key = request.GET.get('apiKey')
            route = get_total_rute(origin, destination, api_key)
            return Response(route, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)