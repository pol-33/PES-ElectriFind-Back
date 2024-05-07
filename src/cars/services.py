from typing import List, Set
from django.core.exceptions import ObjectDoesNotExist

from src.cars.models import SavedCar, Car
from src.users.models import UserData


def get_all_cars():
    return Car.objects.all()


def get_user_saved_cars(email: str) -> List[SavedCar]:
    user = UserData.objects.get(email=email)
    return SavedCar.objects.filter(user=user)


def save_car(
        user_email: str,
        car_brand: str,
        car_model: str,
        car_name: str,
        car_description: str
) -> SavedCar:
    user = UserData.objects.get(email=user_email)
    car = Car.objects.get(brand=car_brand, vehicle=car_model)
    car_to_save = SavedCar(
        user=user,
        car=car,
        name=car_name,
        description=car_description)
    car_to_save.save()
    return car_to_save


def delete_saved_car(saved_car_id: int) -> None:
    saved_car = SavedCar.objects.get(id=saved_car_id)
    saved_car.delete()

def update_saved_car(
        saved_car_id: int,
        new_name: str,
        new_description: str
) -> SavedCar:
    saved_car = SavedCar.objects.get(id=saved_car_id)
    saved_car.name = new_name
    saved_car.description = new_description
    saved_car.save()
    return saved_car


def get_all_brands() -> Set[str]:
    cars = Car.objects.all()
    brands = set()
    for car in cars:
        brands.add(car.brand)
    return brands


def get_brand_models(brand: str) -> Set[str]:
    brand_cars = Car.objects.filter(brand=brand)
    models = set()
    for car in brand_cars:
        models.add(car.vehicle)
    return models

def delete_user_cars(email: str) -> None:
    try:
        user = UserData.objects.get(email=email)
        SavedCar.objects.filter(user=user).delete()
    except ObjectDoesNotExist:
        pass