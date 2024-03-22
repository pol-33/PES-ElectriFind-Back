from rest_framework import serializers

from src.charging_points.models import FavoriteChargingPointData


class ChargingPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteChargingPointData
        fields = '__all__'
