from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.charging_points.models import FavoriteChargingPointData
from src.charging_points.serializers import ChargingPointSerializer
from src.charging_points.services import getAllChargingPointsLocalitzations, getChargingPointInfo, getUserSavedFavoriteChargingPoints, saveFavoriteChargingPoints, deleteSavedFavoriteChargingPoints, getChargingPointsOfLocation

class ChargingPointsLocationsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            rawdata = getAllChargingPointsLocalitzations()
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class CharginPointsOfLocationAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, lat, long):
        print("getChargingPointsOfLocation function called")
        try:
            rawdata = getChargingPointsOfLocation(lat, long)
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class ChargingPointInfoAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        rawdata = getChargingPointInfo(id)
        return Response(
            rawdata,
            status = status.HTTP_200_OK
        )

import traceback
class UserFavoriteChargingPointsAPIView(APIView):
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
        
class SaveFavoriteChargingPointAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user
            id = request.data.get('chargingPoint_id')
            
            saved_fav = saveFavoriteChargingPoints(user_email, id)
            serializer = ChargingPointSerializer(saved_fav)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except FavoriteChargingPointData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteSavedFavoriteChargingPointAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        email = request.user
        id = request.data.get('chargingPoint_id')
        try:
            deleteSavedFavoriteChargingPoints(id, email)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except FavoriteChargingPointData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)