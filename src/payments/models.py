from datetime import datetime

from django.db import models
from django.db.models import Q

from src.users.models import UserData


class UserPaymentDetails(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE, null=False)
    card_name = models.CharField(max_length=50, blank=False, null=False)
    card_number = models.CharField(max_length=20, blank=False, null=False)
    expiration_month = models.IntegerField(null=False)
    expiration_year = models.IntegerField(null=False)
    cvc = models.CharField(null=False, max_length=3)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(expiration_month__gte=1) & Q(expiration_month__lte=12), name='Valid month'),
            models.CheckConstraint(check=Q(expiration_year__gte=24) & Q(expiration_year__lte=99), name='Valid year'),
        ]


class ChargingSession(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE, null=False)
    charger_id = models.CharField(null=False)
    start_date = models.DateField()
    start_time = models.TimeField()
    end_date = models.DateField(null=True)
    end_time = models.TimeField(null=True)

    def get_duration(self, end_date, end_time):
        datetime_ini = datetime.combine(self.start_date, self.start_time)
        datetime_end = datetime.combine(end_date, end_time)
        return datetime_end - datetime_ini

    class Meta:
        indexes = [
            models.Index(fields=['charger_id', 'end_time'])
        ]


class Payment(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE, null=False)
    payment_details = models.ForeignKey(UserPaymentDetails, on_delete=models.SET_NULL, null=True)
    charger_id = models.CharField(null=False)
    charger_name = models.CharField(null=False)
    session = models.ForeignKey(ChargingSession, on_delete=models.CASCADE, null=False)
    duration = models.DecimalField(null=False, decimal_places=2, max_digits=10)
    amount = models.DecimalField(null=False, decimal_places=2, max_digits=10)
    date = models.DateField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(amount__gte=0), name='Valid amount')
        ]
