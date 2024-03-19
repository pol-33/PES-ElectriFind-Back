from rest_framework import serializers

#from src.charging_points.models import ChargingPointData


#class ChargingPointSerializer(serializers.ModelSerializer):
#    class Meta:
#        model = ChargingPointData
#        fields = ['id', 'email', 'name', 'password']
#
#    def create(self, validated_data):
#        user = UserData.objects.create(email=validated_data['email'], name=validated_data['name'])
#        user.set_password(validated_data['password'])
#        user.save()
#        return user
