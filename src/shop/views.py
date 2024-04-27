from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.shop.models import ShopCar, Purchase
from datetime import datetime

from src.users.models import UserData


class GetCarsShopAPIView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            cars = ShopCar.objects.all()
            data = [{'id': car.id, 'name': car.name, 'price': car.price} for car in cars]
            return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class PurchaseCarAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            email = request.user
            user = UserData.objects.get(email=email)
            car_id = request.data.get('car_id')  # Obtener el ID del coche desde el frontend
            car = ShopCar.objects.get(id=car_id)
            purchase = Purchase.objects.create(user=user, car=car, purchase_date=datetime.now())
            purchase.save()
            return Response({'message': 'Compra realizada exitosamente'}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
