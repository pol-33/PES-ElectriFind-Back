from rest_framework import serializers

from src.charger_reservation.models import ChargingPointReservation
from src.users.serializers import UserSerializer

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChargingPointReservation
        fields = '__all__'
        
