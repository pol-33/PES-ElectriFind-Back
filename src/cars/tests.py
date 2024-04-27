from django.test import TestCase
from .models import Car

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