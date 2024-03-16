from rest_framework import serializers

from src.cars.models import Car, SavedCar


class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'


class SavedCarSerializer(serializers.ModelSerializer):
    car = CarSerializer()

    class Meta:
        model = SavedCar
        fields = ['id', 'car', 'name', 'description']
