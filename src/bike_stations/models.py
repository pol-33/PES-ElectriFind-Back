from django.db import models
from src.users.models import UserData

class FavoriteBikeStation(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    bikeStation_id = models.CharField(max_length=250)

    REQUIRED_FIELDS = ['user', 'bikeStation_id']

    def getStationId(self):
        return self.bikeStation_id
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'bikeStation_id'], name='unique_user_bikeStation'
            )
        ]

class BikeStationEvaluation(models.Model):
    bike_station_id = models.IntegerField() 
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)
    comment = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='charging_point_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    username = models.CharField(max_length=200)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['bike_station_id', 'user'], name='unique_user_station')
        ]
    
    def getRating(self):
        return self.rating

class StationReport(models.Model):
    bike_station_id = models.IntegerField()
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    comment = models.TextField()
    reported_at = models.DateTimeField(auto_now_add=True)
    
    
class EvaluationStationReport(models.Model):
    evaluation = models.ForeignKey(BikeStationEvaluation, on_delete=models.CASCADE)
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    comment = models.TextField()
    reported_at = models.DateTimeField(auto_now_add=True)
