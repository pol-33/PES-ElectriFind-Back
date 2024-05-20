from rest_framework import serializers

from src.payments.models import UserPaymentDetails


class UserPaymentDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPaymentDetails
        fields = '__all__'