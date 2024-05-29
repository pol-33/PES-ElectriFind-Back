from audioop import avg
import json
from django.db import IntegrityError
from django.http import JsonResponse
import requests
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.parsers import MultiPartParser, FormParser

from src.bike_stations.models import BikeStationEvaluation, EvaluationStationReport, FavoriteBikeStation, StationReport
from src.bike_stations.serializers import BikeStationEvaluationSerializer, BikeStationSerializer, EvaluationStationReportSerializer, ReportSerializer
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

class BikeStationEvaluationAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    
    def post(self, request, bike_station_id):
        data = request.data.copy()
        data['bike_station_id'] = bike_station_id
        data['user'] = request.user.pk

        try:
            evaluation = BikeStationEvaluation.objects.get(bike_station_id=bike_station_id, user_id=request.user.pk)
            
            if 'picture' not in data:
                data['picture'] = None
                
            # If it exists, update the evaluation
            serializer = BikeStationEvaluationSerializer(evaluation, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except BikeStationEvaluation.DoesNotExist:
            # If it does not exist, create a new evaluation
            serializer = BikeStationEvaluationSerializer(data=data)
            if serializer.is_valid():
                try:
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
                except IntegrityError:
                    return Response({'detail': 'You have already rated this bike station.'}, status=status.HTTP_400_BAD_REQUEST)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    
    def delete(self, request, bike_station_id, evaluation_id):
        try:
            evaluation = BikeStationEvaluation.objects.get(pk=evaluation_id, bike_station_id=bike_station_id)
        except BikeStationEvaluation.DoesNotExist as e:
            return Response({"message": str(e)}, status=status.HTTP_404_NOT_FOUND)

        if evaluation.user != request.user:
            return Response({"message": "No tens permís per eliminar aquesta valoració"}, status=status.HTTP_403_FORBIDDEN)

        evaluation.delete()
        return Response({"message": "Valoració eliminada amb èxit"}, status=status.HTTP_204_NO_CONTENT)

    
    def get(self, request, bike_station_id):
        evaluations = BikeStationEvaluation.objects.filter(bike_station_id=bike_station_id)
        serializer = BikeStationEvaluationSerializer(evaluations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def get_average_rating(self, request, bike_station_id):
        evaluations = BikeStationEvaluation.objects.filter(bike_station_id=bike_station_id)
        average_rating = evaluations.aggregate(avg_rating=avg('rating'))['avg_rating']
        return Response({'average_rating': average_rating}, status=status.HTTP_200_OK)
     
     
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
    
class BikeStationReportRatingAPIView(CreateAPIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = EvaluationStationReportSerializer
    queryset = EvaluationStationReport.objects.all()
    
    def create(self, request, bike_station_id, evaluation_id, *args, **kwargs):
        data = request.data.copy()
        data['bike_station_id'] = bike_station_id
        data['evaluation'] = evaluation_id
        data['user'] = request.user.pk
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        print('Report successfully created')
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
class BikeStationEvaluationAIRecapAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, bike_station_id):
        try:
            evaluations = list(BikeStationEvaluation.objects.filter(bike_station_id=bike_station_id).order_by('-created_at')[:30].values())
            if not evaluations:
                return JsonResponse({'error': 'Aquesta estació de bicis no disposa d\'evaluations'}, status=400)

            evaluations_text = ' '.join(evaluation['comment'] for evaluation in evaluations if evaluation['comment'])

            if evaluations_text == '':
                return JsonResponse({'error': 'Aquesta estació de bicis no disposa d\'evaluations amb comentari'}, status=400)

            prompt_text = 'The following content are comments over a bike station. Write a very brief summary of them. Answer in less than 30 words.' + evaluations_text
            url = 'http://ollama:11434/api/generate/'
            headers = {'Content-Type': 'application/json'}
            data = {
                'model': 'electrifind-trini-phi3',
                'prompt': prompt_text,
                'stream': False,
            }

            response = requests.post(url, headers=headers, data=json.dumps(data))
            if response.status_code == 200:
                ollama_response = response.json()
                generated_response = ollama_response.get('response')
                return JsonResponse({'response': generated_response}, status=200)
            else:
                print(response)
                return JsonResponse({'error': 'Error communicating with Ollama Docker container'}, status=response.status_code)
        
        except requests.RequestException as e:
            return JsonResponse({'error': 'RequestException: ' + str(e)}, status=500)
        except Exception as e:
            return JsonResponse({'error': 'Exception: ' + str(e)}, status=500)
