from rest_framework import serializers

from src.bike_stations.models import FavoriteBikeStation

class BikeStationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteBikeStation
        fields = '__all__'