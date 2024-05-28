from rest_framework import serializers

from src.routes.models import Route

class SavedRouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = '__all__'