from django.db import models
from src.users.models import UserData

class FavoriteBikeStation(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    id = models.CharField(max_length=250, primary_key=True)

    REQUIRED_FIELDS = ['user', 'id']

    def __str__(self):
        return self.id