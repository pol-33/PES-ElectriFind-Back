from rest_framework import serializers

from src.charging_points.models import FavoriteChargingPointData, ChargingPointEvaluation, ChargingPointReport
from src.users.serializers import UserSerializer

class ChargingPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteChargingPointData
        fields = '__all__'
        
class ChargingPointEvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChargingPointEvaluation
        fields = '__all__'
        
class ReportSerializer(serializers.ModelSerializer):
    reported = serializers.SerializerMethodField()
    
    class Meta:
        model = ChargingPointReport
        fields = '__all__'
        
    def get_reported(self, obj):
        return True