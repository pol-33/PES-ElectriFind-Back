from rest_framework import serializers

from src.bike_stations.models import FavoriteBikeStation, StationReport

class BikeStationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteBikeStation
        fields = '__all__'
        
class ReportSerializer(serializers.ModelSerializer):
    reported = serializers.SerializerMethodField()
    
    class Meta:
        model = StationReport
        fields = '__all__'
        
    def get_reported(self, obj):
        return True