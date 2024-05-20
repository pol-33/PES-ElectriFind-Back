from django.db import models
from django.db.models import Q

from src.users.models import UserData


class UserPaymentDetails(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE, null=False)
    card_name = models.CharField(max_length=50, blank=False, null=False)
    card_number = models.CharField(max_length=16, blank=False, null=False)
    expiration_month = models.IntegerField(null=False)
    expiration_year = models.IntegerField(null=False)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(expiration_month__gte=1) & Q(expiration_month__lte=12), name='Valid month'),
            models.CheckConstraint(check=Q(expiration_year__gte=24) & Q(expiration_year__lte=99), name='Valid year'),
            models.CheckConstraint(check=Q(card_number__length=100), name='Valid card number'),
        ]


class Payment(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE, null=False)
    card = models.ForeignKey(UserPaymentDetails, on_delete=models.SET_NULL, null=False)
    charger_id = models.CharField(null=False)
    amount = models.DecimalField(null=False, decimal_places=2)
    date = models.DateField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(amount__gte=0), name='Valid amount')
        ]


class ChargingSession(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE, null=False)
    charger_id = models.CharField(null=False)
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(null=True)