from django.test import TestCase
from .models import Car, SavedCar
from ..users.models import UserData
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Car, SavedCar, UserData
from .views import (
    get_all_cars, get_user_saved_cars, save_car,
    delete_saved_car, update_saved_car, get_all_brands,
    get_brand_models, delete_user_cars
)
from django.core.exceptions import ObjectDoesNotExist

class CarModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        Car.objects.create(
            brand='Tesla',
            vehicle='Model S',
            battery_kwh=100.0,
            acc_sec=2.5,
            top_speed_km_h=250,
            range_km=500,
            efficiency_wh_km=200
        )

    def test_car_str_method(self):
        car = Car.objects.get(id=1)
        self.assertEqual(str(car), 'Tesla - Model S')

    def test_car_unique_together_constraint(self):
        with self.assertRaises(Exception):
            Car.objects.create(
                brand='Tesla',
                vehicle='Model S',
                battery_kwh=120.0,
                acc_sec=2.4,
                top_speed_km_h=260,
                range_km=520,
                efficiency_wh_km=210
            )

class SavedCarModelTest(TestCase):
    @classmethod
    def setUpTestData(self):
        user = UserData.objects.create_user(email='test@user', password='12345')
        car = Car.objects.create(
            brand='Tesla',
            vehicle='Model S',
            battery_kwh=100.0,
            acc_sec=2.5,
            top_speed_km_h=250,
            range_km=500,
            efficiency_wh_km=200
        )
        self.saved_car = SavedCar.objects.create(
            car=car,
            user=user,
            name='My Tesla',
            description='This is my Tesla Model S'
        )

    def test_saved_car_relationships(self):
        saved_car = SavedCar.objects.get(id=self.saved_car.id)
        self.assertEqual(saved_car.car.brand, 'Tesla')
        self.assertEqual(saved_car.user.email, 'test@user')


class CarServiceTestCase(TestCase):
    def setUp(self):
        self.user_data = UserData.objects.create(email='testuser@example.com', name='testuser')
        self.user_data.set_password('12345678')

        self.car1 = Car.objects.create(
            brand='Tesla',
            vehicle='Model S',
            battery_kwh=100,
            acc_sec=2.5,
            top_speed_km_h=250,
            range_km=500,
            efficiency_wh_km=200
        )

        self.car2 = Car.objects.create(
            brand='Tesla',
            vehicle='Model 3',
            battery_kwh=75,
            acc_sec=3.2,
            top_speed_km_h=240,
            range_km=420,
            efficiency_wh_km=180
        )

        self.saved_car = SavedCar.objects.create(
            car=self.car1,
            user=self.user_data,
            name='My Tesla',
            description='My favorite car'
        )

    def test_get_all_cars(self):
        cars = get_all_cars()
        self.assertEqual(cars.count(), 2)

    def test_get_user_saved_cars(self):
        saved_cars = get_user_saved_cars('testuser@example.com')
        self.assertEqual(len(saved_cars), 1)
        self.assertEqual(saved_cars[0].car, self.car1)

    def test_save_car(self):
        new_saved_car = save_car(
            user_email='testuser@example.com',
            car_brand='Tesla',
            car_model='Model 3',
            car_name='New Tesla',
            car_description='A new saved car'
        )
        self.assertIsNotNone(new_saved_car.id)
        self.assertEqual(new_saved_car.car, self.car2)
        self.assertEqual(new_saved_car.name, 'New Tesla')
        self.assertEqual(new_saved_car.description, 'A new saved car')

    def test_delete_saved_car(self):
        saved_car_id = self.saved_car.id
        delete_saved_car(saved_car_id)
        with self.assertRaises(SavedCar.DoesNotExist):
            SavedCar.objects.get(id=saved_car_id)

    def test_update_saved_car(self):
        updated_saved_car = update_saved_car(
            saved_car_id=self.saved_car.id,
            new_name='Updated Tesla',
            new_description='Updated description'
        )
        self.assertEqual(updated_saved_car.name, 'Updated Tesla')
        self.assertEqual(updated_saved_car.description, 'Updated description')

    def test_get_all_brands(self):
        brands = get_all_brands()
        self.assertIn('Tesla', brands)

    def test_get_brand_models(self):
        models = get_brand_models('Tesla')
        self.assertIn('Model S', models)
        self.assertIn('Model 3', models)

    def test_delete_user_cars(self):
        delete_user_cars('testuser@example.com')
        saved_cars = SavedCar.objects.filter(user=self.user_data)
        self.assertEqual(saved_cars.count(), 0)
