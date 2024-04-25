from django.db import models
from src.users.models import UserData

# Create your models here.
class ShopCar(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    purchased_by = models.ManyToManyField(UserData, blank=True, related_name='purchased_cars')

    def __str__(self):
        return self.name