from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.bike_stations.models import FavoriteBikeStation
from src.bike_stations.serializers import BikeStationSerializer
from src.bike_stations.services import getAllChargingPointsLocalitzations, getChargingPointInfo, getUserSavedFavoriteChargingPoints, saveFavoriteChargingPoints, deleteSavedFavoriteChargingPoints

class BikeStationLocationsAPIView(APIView):
    #authentication_classes = [JWTAuthentication]
    #permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            rawdata = getAllChargingPointsLocalitzations()
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class BikeStationInfoAPIView(APIView):
    #authentication_classes = [JWTAuthentication]
    #permission_classes = [IsAuthenticated]

    def get(self, request, id):
        rawdata = getChargingPointInfo(id)
        return Response(
            rawdata,
            status = status.HTTP_200_OK
        )

import traceback
class UserFavoriteBikeStationsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            rawdata = getUserSavedFavoriteChargingPoints(user_email)
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            traceback.print_exc()  # This will print the exception traceback
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class SaveFavoriteBikeStationAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user
            id = request.data.get('id')
            
            saved_fav = saveFavoriteChargingPoints(user_email, id)
            serializer = ChargingPointSerializer(saved_fav)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except FavoriteChargingPointData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteSavedFavoriteBikeStationAPIView(APIView):
    #authentication_classes = [JWTAuthentication]
    #permission_classes = [IsAuthenticated]

    def delete(self, request):
        email = request.user
        id = request.id
        try:
            deleteSavedFavoriteChargingPoints(id, email)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except FavoriteChargingPointData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)