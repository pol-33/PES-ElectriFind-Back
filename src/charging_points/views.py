from audioop import avg
import json

from django.db import IntegrityError
from django.http import JsonResponse
import requests
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from rest_framework.generics import CreateAPIView
from rest_framework.parsers import MultiPartParser, FormParser

from django.contrib.auth.models import User

from src.charging_points.models import ChargingPointEvaluation, ChargingPointReport, EvaluationReport, FavoriteChargingPointData
from src.charging_points.serializers import ChargingPointEvaluationSerializer, ChargingPointSerializer, ReportSerializer, EvaluationReportSerializer
from src.charging_points.services import getAllChargingPointsLocalitzations, getChargingPointInfo, getUserSavedFavoriteChargingPoints, saveFavoriteChargingPoints, deleteSavedFavoriteChargingPoints, getChargingPointsOfLocation, getChargerTypes, getFilteredChargingPointsLocations

from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
import requests
import json

class ChargingPointsLocationsAPIView(APIView):

    def get(self, request):
        try:
            minkw = request.GET.get('minkw')
            maxkw = request.GET.get('maxkw')
            stars = request.GET.get('stars')
            typeChrg = request.GET.get('typeChrg')
            rawdata = getFilteredChargingPointsLocations(minkw, maxkw, stars, typeChrg)
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class CharginPointsOfLocationAPIView(APIView):

    def get(self, request, lat, long):
        try:
            rawdata = getChargingPointsOfLocation(lat, long)
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class ChargingPointInfoAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        user_email = request.user
        rawdata = getChargingPointInfo(id, user_email)
        return Response(
            rawdata,
            status = status.HTTP_200_OK
        )


class UserFavoriteChargingPointsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            rawdata = getUserSavedFavoriteChargingPoints(user_email)
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class SaveFavoriteChargingPointAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user
            id = request.data.get('charging_point_id')
            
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
        id = request.data.get('charging_point_id')
        try:
            deleteSavedFavoriteChargingPoints(id, email)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except FavoriteChargingPointData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class ChargingPointEvaluationAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    
    def post(self, request, charging_point_id):
        data = request.data.copy()
        data['charging_point_id'] = charging_point_id
        data['user'] = request.user.pk

        try:
            evaluation = ChargingPointEvaluation.objects.get(charging_point_id=charging_point_id, user_id=request.user.pk)
            
            if 'picture' not in data:
                data['picture'] = None
                
            # If it exists, update the evaluation
            serializer = ChargingPointEvaluationSerializer(evaluation, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ChargingPointEvaluation.DoesNotExist:
            # If it does not exist, create a new evaluation
            serializer = ChargingPointEvaluationSerializer(data=data)
            if serializer.is_valid():
                try:
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
                except IntegrityError:
                    return Response({'detail': 'You have already rated this charging point.'}, status=status.HTTP_400_BAD_REQUEST)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
    def delete(self, request, charging_point_id, evaluation_id):
        try:
            evaluation = ChargingPointEvaluation.objects.get(pk=evaluation_id, charging_point_id=charging_point_id)
        except ChargingPointEvaluation.DoesNotExist as e:
            return Response({"message": str(e)}, status=status.HTTP_404_NOT_FOUND)

        if evaluation.user != request.user:
            return Response({"message": "No tens permís per eliminar aquesta valoració"}, status=status.HTTP_403_FORBIDDEN)

        evaluation.delete()
        return Response({"message": "Valoració eliminada amb èxit"}, status=status.HTTP_204_NO_CONTENT)

    def get(self, request, charging_point_id):
        evaluations = ChargingPointEvaluation.objects.filter(charging_point_id=charging_point_id)
        serializer = ChargingPointEvaluationSerializer(evaluations, many=True)
        print(serializer.data) 
        return Response(serializer.data, status=status.HTTP_200_OK)

    def get_average_rating(self, request, charging_point_id):
        evaluations = ChargingPointEvaluation.objects.filter(charging_point_id=charging_point_id)
        average_rating = evaluations.aggregate(avg_rating=avg('rating'))['avg_rating']
        return Response({'average_rating': average_rating}, status=status.HTTP_200_OK)


class ChargingTypesAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            rawdata = getChargerTypes()
            return Response(rawdata, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class ChargingPointReportAPIView(CreateAPIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = ReportSerializer
    queryset = ChargingPointReport.objects.all()

    def create(self, request, charging_point_id, *args, **kwargs):
        data = request.data.copy()
        data['charging_point_id'] = charging_point_id
        data['user'] = request.user.pk
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        print('Report successfully created')
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    
class CheckReportStatusAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, charging_point_id):
        is_reported = ChargingPointReport.objects.filter(charging_point_id=charging_point_id).exists()
        return Response({'reported': is_reported})

class ChargingPointReportRatingAPIView(CreateAPIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = EvaluationReportSerializer
    queryset = EvaluationReport.objects.all()
    
    def create(self, request, charging_point_id, evaluation_id, *args, **kwargs):
        data = request.data.copy()
        data['charging_point_id'] = charging_point_id
        data['evaluation'] = evaluation_id
        data['user'] = request.user.pk
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        print('Report successfully created')
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
class ChargingPointEvaluationAIRecapAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, charging_point_id):
        try:
            evaluations = list(ChargingPointEvaluation.objects.filter(charging_point_id=charging_point_id).order_by('-created_at')[:30].values())
            if not evaluations:
                return JsonResponse({'error': 'Aquest carregador no disposa d\'evaluations'}, status=400)

            evaluations_text = ' '.join(evaluation['comment'] for evaluation in evaluations if evaluation['comment'])

            if evaluations_text == '':
                return JsonResponse({'error': 'Aquest carregador no disposa d\'evaluations amb comentari'}, status=400)

            prompt_text = 'The following content are comments over a charging point. Write a very brief summary of them. Answer in less than 30 words.' + evaluations_text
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
