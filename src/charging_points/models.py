from django.db import models
from src.users.models import UserData

class FavoriteChargingPointData(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    id = models.CharField(max_length=250, primary_key=True)

    REQUIRED_FIELDS = ['user', 'id']

    def __str__(self):
        return self.id

#class FavoriteChargingPointData(models.Model):
#    id = models.CharField(max_length=100, unique=True)
#    speed = models.CharField(max_length=100)
#    connection = models.CharField(max_length=100)
#    latitud = models.DecimalField()
#    longitud = models.DecimalField()
#    adress = models.CharField(max_length=100)
#    kw = models.IntegerField()
#    provinence = models.CharField(max_length=100)
#    municipi = models.CharField(max_length=100)
#    muncode = models.CharField(max_length=100)
#    numplaces = models.CharField(max_length=100)
#
#    REQUIRED_FIELDS = ['id', 'latitud', 'longitud']
#    def __str__(self):
#        return self.id