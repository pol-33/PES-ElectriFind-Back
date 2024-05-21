from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.cars.models import Car, SavedCar
from src.cars.serializers import SavedCarSerializer, CarSerializer
from src.cars.services import get_user_saved_cars, save_car, get_all_cars, delete_saved_car, get_all_brands, \
    get_brand_models, update_saved_car, delete_user_cars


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
            car_brand = request.data.get('car_brand')
            car_model = request.data.get('car_model')
            car_name = request.data.get('car_name')
            car_description = request.data.get('car_description')
            saved_car = save_car(user_email, car_brand, car_model, car_name, car_description)
            serializer = SavedCarSerializer(saved_car)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Car.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class DeleteSavedCarAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request, saved_car_id):
        try:
            delete_saved_car(saved_car_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except SavedCar.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteUserCarsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        try:
            user_email = request.query_params.get('email')
            delete_user_cars(user_email)
            return Response({"message": "All user's cars deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class UpdateSavedCarAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request, saved_car_id):
        try:
            new_name = request.data.get('new_name')
            new_description = request.data.get('new_description')
            updated_saved_car = update_saved_car(saved_car_id, new_name, new_description)
            serializer = SavedCarSerializer(updated_saved_car)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except SavedCar.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)



class CarListAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            cars = get_all_cars()
            serializer = CarSerializer(cars, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class BrandListAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            brands = get_all_brands()
            return Response(brands, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class BrandModelListAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, brand):
        try:
            brand_models = get_brand_models(brand)
            return Response(brand_models, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
