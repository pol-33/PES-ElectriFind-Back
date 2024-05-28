from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.shop.models import FotoPurchase, Fotos, ShopCar, Purchase
from datetime import datetime

from src.users.models import UserData
from src.cars.models import Car

class GetMyCarsAPIView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            email = request.user
            user = UserData.objects.get(email=email)  # obtener el usuario
            cars_bought_ids = Purchase.objects.filter(user=user).values_list('car_id', flat=True)  # obtener los IDs de los coches comprados

            # obtener los objetos de coche correspondientes a los IDs
            cars = ShopCar.objects.filter(id__in=cars_bought_ids)

            # crear la lista de datos
            data = [{'id': car.id, 'name': car.name, 'price': car.price} for car in cars]
            
            print(data)
            return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        


class GetCarsShopAPIView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            email = request.user
            user = UserData.objects.get(email=email)

            cars_bought_ids = Purchase.objects.filter(user=user).values_list('car_id', flat=True)   # todos los coches comprados por el usuario

            if not cars_bought_ids:             # si el usuario no compra nada, se devuelve todo
                cars = ShopCar.objects.all()

            else:   # sino, filtramos
                cars = ShopCar.objects.exclude(id__in=cars_bought_ids)

            data = [{'id': car.id, 'name': car.name, 'price': car.price} for car in cars]
            return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        

class GetFotosShopAPIView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            email = request.user
            user = UserData.objects.get(email=email)

            fotos_bought_ids = FotoPurchase.objects.filter(user=user).values_list('foto_id', flat=True)   # todos los coches comprados por el usuario

            if not fotos_bought_ids:             # si el usuario no compra nada, se devuelve todo
                fotos = Fotos.objects.all()

            else:   # sino, filtramos
                fotos = Fotos.objects.exclude(id__in=fotos_bought_ids)

            data = [{'id': foto.id, 'name': foto.name, 'price': foto.price} for foto in fotos]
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

            user.punts -= car.price
            user.save()

            purchase = Purchase.objects.create(user=user, car=car, purchase_date=datetime.now())
            purchase.save()
            return Response({'message': 'Compra realizada exitosamente', 'remaining_points': user.punts}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class PurchaseFotoAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            email = request.user
            user = UserData.objects.get(email=email)
            foto_id = int(request.data.get('foto_id'))  # Obtener el ID del coche desde el frontend
            foto = Fotos.objects.get(id=foto_id)

            user.punts -= foto.price
            user.save()

            purchase = FotoPurchase.objects.create(user=user, foto=foto, purchase_date=datetime.now())
            purchase.save()
            return Response({'message': 'Compra realizada exitosamente', 'remaining_points': user.punts}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class GetMyFotosAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            email = request.user.email  # Asumiendo que el email se encuentra en el objeto user
            user = UserData.objects.get(email=email)
            fotos_bought_ids = FotoPurchase.objects.filter(user=user).values_list('foto_id', flat=True)
            
            fotos = Fotos.objects.filter(id__in=fotos_bought_ids)

            data = [{'foto_id': foto.id, 'price': foto.price,  'name': foto.name} for foto in fotos]

            print("Usuario:", user)
            print("IDs de fotos compradas:", list(fotos_bought_ids))
            print("Datos de las fotos:", data)

            return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
            print("Error:", str(e))
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)