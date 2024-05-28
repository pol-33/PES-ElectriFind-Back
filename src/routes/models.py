from django.db import models

from src.users.models import UserData


class Route(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    car_id = models.IntegerField(default=0)
    battery = models.IntegerField(default=0)
