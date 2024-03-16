from src.cars.models import SavedCar, Car
from src.users.models import UserData


def get_all_cars():
    return Car.objects.all()


def get_user_saved_cars(email: str):
    user = UserData.objects.get(email=email)
    return SavedCar.objects.filter(user=user)


def save_car(
        user_email: str,
        car_id: int,
        car_name: str,
        car_description: str
):
    user = UserData.objects.get(email=user_email)
    car = Car.objects.get(id=car_id)
    car_to_save = SavedCar(
        user=user,
        car=car,
        name=car_name,
        description=car_description)
    car_to_save.save()
    return car_to_save
