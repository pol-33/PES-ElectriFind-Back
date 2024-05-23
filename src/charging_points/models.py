

from django.db import models
from src.users.models import UserData

class FavoriteChargingPointData(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    charging_point_id = models.CharField(max_length=250)

    REQUIRED_FIELDS = ['user', 'charging_point_id']

    def getChrgId(self):
        return self.charging_point_id
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'charging_point_id'], name='unique_user_chargingpoint'
            )
        ]


class ChargingPointEvaluation(models.Model):
    charging_point_id = models.IntegerField() 
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)
    comment = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='charging_point_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    username = models.CharField(max_length=200)
    
    def getRating(self):
        return self.rating
    
class ChargingPointReport(models.Model):
    charging_point_id = models.IntegerField()
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    comment = models.TextField()
    reported_at = models.DateTimeField(auto_now_add=True)
    
class EvaluationReport(models.Model):
    charging_point_evaluation_id = models.IntegerField()
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    reported_at = models.DateTimeField(auto_now_add=True)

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