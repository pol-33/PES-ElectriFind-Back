from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

#from src.charging_points.models import ChargingPointData
#from src.charging_points.serializers import ChargingPointSerializer

class ChargingPointInfoAPIView(APIView):
    def get(self, request):
        return Response("This is working!")
    
#class RegisterUserAPIView(APIView):
#    def post(self, request):
#        serializer = UserSerializer(data=request.data)
#        serializer.is_valid(raise_exception=True)
#        serializer.save()
#        return Response(
#            serializer.data,
#            status=status.HTTP_200_OK)
#
#
#class UserInfoAPIView(APIView):
#    authentication_classes = [JWTAuthentication]
#    permission_classes = [IsAuthenticated]
#
#    def get(self, request):
#        email = request.user
#        user = UserData.objects.get(email=email)
#        serializer = UserSerializer(user)
#        return Response(
#            serializer.data,
#            status=status.HTTP_200_OK)
