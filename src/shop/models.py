from django.db import models

from src.users.models import UserData


class ShopCar(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()

    def __str__(self):
        return self.name


class Purchase(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    car = models.ForeignKey(ShopCar, on_delete=models.CASCADE)
    purchase_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.car.name} - {self.purchase_date}"
