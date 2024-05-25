

from django.db import models
from src.users.models import UserData

class ChargingPointReservation(models.Model):
    charging_point_id = models.IntegerField() 
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    day = models.CharField(max_length=10)
    horaIni = models.CharField(max_length=5)
    horaFi = models.CharField(max_length=5)
    
    def __str__(self):
        return f'Reservation {self.id} by User {self.user.username} at Charging Point {self.charging_point_id}'

