from rest_framework import serializers

from src.payments.models import UserPaymentDetails, ChargingSession, Payment


class UserPaymentDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPaymentDetails
        fields = '__all__'


class ChargingSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChargingSession
        fields = '__all__'


class PaymentSerializer(serializers.ModelSerializer):
    payment_details = UserPaymentDetailsSerializer()
    session = ChargingSessionSerializer()
    class Meta:
        model = Payment
        fields = '__all__'