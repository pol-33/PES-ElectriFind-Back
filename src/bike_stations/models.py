from django.db import models
from src.users.models import UserData

class FavoriteBikeStation(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    id = models.CharField(max_length=250, primary_key=True)

    REQUIRED_FIELDS = ['user', 'id']

    def __str__(self):
        return self.id
    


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