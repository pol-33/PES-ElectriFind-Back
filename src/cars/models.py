from django.db import models

from src.users.models import UserData


class Car(models.Model):
    brand = models.CharField(max_length=100)
    vehicle = models.CharField(max_length=100)
    battery_kwh = models.FloatField()
    acc_sec = models.FloatField()
    top_speed_km_h = models.IntegerField()
    range_km = models.IntegerField()
    efficiency_wh_km = models.IntegerField()

    class Meta:
        unique_together = ('brand', 'vehicle')

    def __str__(self):
        return f"{self.brand} - {self.vehicle}"


class SavedCar(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
