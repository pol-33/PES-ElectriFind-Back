from django.http import JsonResponse
from .models import ShopCar

def get_cars_shop(request):
    cars = ShopCar.objects.all()
    data = [{'name': car.name, 'price': car.price} for car in cars]
    return JsonResponse(data, safe=False)
