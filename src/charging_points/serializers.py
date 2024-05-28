from rest_framework import serializers

from src.charging_points.models import EvaluationReport, FavoriteChargingPointData, ChargingPointEvaluation, ChargingPointReport
from src.users.serializers import UserSerializer

class ChargingPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteChargingPointData
        fields = '__all__'
        
class ChargingPointEvaluationSerializer(serializers.ModelSerializer):
    picture = serializers.ImageField(required=False)
    
    class Meta:
        model = ChargingPointEvaluation
        fields = ['id', 'charging_point_id', 'rating', 'comment', 'picture', 'created_at', 'username', 'user']

        
class ReportSerializer(serializers.ModelSerializer):
    reported = serializers.SerializerMethodField()
    
    class Meta:
        model = ChargingPointReport
        fields = '__all__'
        
    def get_reported(self, obj):
        return True
    
class EvaluationReportSerializer(serializers.ModelSerializer):
    reported = serializers.SerializerMethodField()
    
    class Meta:
        model = EvaluationReport
        fields = '__all__'
        
    def get_reported(self, obj):
        return True