from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

#from src.charging_points.models import ChargingPointData
#from src.charging_points.serializers import ChargingPointSerializer
from src.charging_points.services import getAllChargingPointsLocalitzations, getChargingPointInfo

#class ChargingPointsLocationsAPIView(APIView):
#    authentication_classes = [JWTAuthentication]
#    permission_classes = [IsAuthenticated]
#
#    def get(self, request):
#        try:
#            chargingPointsLocations = getAllChargingPointsLocalitzations()
#            serializer = ChargingPointSerializer(chargingPointsLocations, many=True)
#            return Response(serializer.data, status=status.HTTP_200_OK)
#        except Exception as e:
#            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class ChargingPointInfoAPIView(APIView):
    #authentication_classes = [JWTAuthentication]
    #permission_classes = [IsAuthenticated]

    def get(self, request):
        id = 0#request.id
        serializer = getChargingPointInfo(id)
        return Response(
            serializer,
            status = status.HTTP_200_OK
        )