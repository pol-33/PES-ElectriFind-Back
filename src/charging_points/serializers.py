from rest_framework import serializers

from src.charging_points.models import FavoriteChargingPointData, ChargingPointEvaluation

class ChargingPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteChargingPointData
        fields = '__all__'
        
        
class ChargingPointEvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChargingPointEvaluation
        fields = '__all__'