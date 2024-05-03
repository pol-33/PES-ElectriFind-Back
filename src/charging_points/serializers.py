from rest_framework import serializers

from src.charging_points.models import FavoriteChargingPointData, ChargingPointEvaluation
from src.users.serializers import UserSerializer

class ChargingPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteChargingPointData
        fields = '__all__'
        

class ChargingPointEvaluationSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)  # Include user information in the response

    class Meta:
        model = ChargingPointEvaluation
        fields = ['id', 'charging_point_id', 'user', 'rating', 'comment']  # Include any fields you want to include in the response