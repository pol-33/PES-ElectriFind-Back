from rest_framework import serializers

from src.bike_stations.models import BikeStationEvaluation, EvaluationStationReport, FavoriteBikeStation, StationReport

class BikeStationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteBikeStation
        fields = '__all__'

class BikeStationEvaluationSerializer(serializers.ModelSerializer):
    picture = serializers.ImageField(required=False)
    
    class Meta:
        model = BikeStationEvaluation
        fields = ['id', 'bike_station_id', 'rating', 'comment', 'picture', 'created_at', 'username', 'user']
        
class ReportSerializer(serializers.ModelSerializer):
    reported = serializers.SerializerMethodField()
    
    class Meta:
        model = StationReport
        fields = '__all__'
        
    def get_reported(self, obj):
        return True
    
class EvaluationStationReportSerializer(serializers.ModelSerializer):
    reported = serializers.SerializerMethodField()
    
    class Meta:
        model = EvaluationStationReport
        fields = '__all__'
        
    def get_reported(self, obj):
        return True