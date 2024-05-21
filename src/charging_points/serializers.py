from rest_framework import serializers

from src.charging_points.models import FavoriteChargingPointData, ChargingPointEvaluation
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

        
