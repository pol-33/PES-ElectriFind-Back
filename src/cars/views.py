from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.cars.models import Car
from src.cars.serializers import SavedCarSerializer, CarSerializer
from src.cars.services import get_user_saved_cars, save_car, get_all_cars


class UserSavedCarsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            saved_cars = get_user_saved_cars(user_email)
            serializer = SavedCarSerializer(saved_cars, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class SaveCarAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user
            car_id = request.data.get('car_id')
            car_name = request.data.get('car_name')
            car_description = request.data.get('car_description')

            saved_car = save_car(user_email, car_id, car_name, car_description)
            serializer = SavedCarSerializer(saved_car)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Car.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class CarsListAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            all_cars = get_all_cars()
            serializer = CarSerializer(all_cars, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
