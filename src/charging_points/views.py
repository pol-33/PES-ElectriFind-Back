from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.charging_points.models import FavoriteChargingPointData
from src.charging_points.serializers import ChargingPointSerializer
from src.charging_points.services import getAllChargingPointsLocalitzations, getChargingPointInfo, getUserSavedFavoriteChargingPoints, saveFavoriteChargingPoints, deleteSavedFavoriteChargingPoints

class ChargingPointsLocationsAPIView(APIView):
    #authentication_classes = [JWTAuthentication]
    #permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            chargingPointsLocations = getAllChargingPointsLocalitzations()
            #serializer = ChargingPointSerializer(chargingPointsLocations, many=True)
            return Response(chargingPointsLocations, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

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
    
class UserFavoriteChargingPointsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            saved_favs = getUserSavedFavoriteChargingPoints(user_email)
            serializer = ChargingPointSerializer(saved_favs, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class SaveFavoriteChargingPointAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user
            id = request.data.get('id')
            latitud = request.data.get('latitud')
            longitud = request.data.get('longitud')
            
            saved_fav = saveFavoriteChargingPoints(user_email, id, latitud, longitud)
            serializer = ChargingPointSerializer(saved_fav)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except FavoriteChargingPointData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteSavedFavoriteChargingPointAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request, saved_fav_id):
        try:
            deleteSavedFavoriteChargingPoints(saved_fav_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except FavoriteChargingPointData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)