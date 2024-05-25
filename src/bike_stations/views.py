from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.bike_stations.models import FavoriteBikeStation, StationReport
from src.bike_stations.serializers import BikeStationSerializer, ReportSerializer
from src.bike_stations.services import getAllBikeStationsLocalitzations, getBikeStationInfo, getUserSavedFavoriteBikeStations, saveFavoriteBikeStations, deleteSavedFavoriteBikeStations

class BikeStationLocationsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            rawdata = getAllBikeStationsLocalitzations()
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class BikeStationInfoAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        rawdata = getBikeStationInfo(id)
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
            rawdata = getUserSavedFavoriteBikeStations(user_email)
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
            id = request.data.get('bikeStation_id')
            
            saved_fav = saveFavoriteBikeStations(user_email, id)
            serializer = BikeStationSerializer(saved_fav)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except FavoriteBikeStation.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteSavedFavoriteBikeStationAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        email = request.user
        id = request.data.get('bikeStation_id')
        try:
            deleteSavedFavoriteBikeStations(id, email)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except FavoriteBikeStation.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class ReportStationAPIView(CreateAPIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = ReportSerializer
    queryset = StationReport.objects.all()

    def create(self, request, bike_station_id, *args, **kwargs):
        data = request.data.copy()
        data['bike_station_id'] = bike_station_id
        data['user'] = request.user.pk
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        print('Report successfully created')
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    
class CheckReportStatusAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, bike_station_id):
        is_reported = StationReport.objects.filter(bike_station_id=bike_station_id).exists()
        return Response({'reported': is_reported})