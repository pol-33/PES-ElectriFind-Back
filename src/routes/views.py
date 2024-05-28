from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.routes.models import Route
from src.routes.serializers import SavedRouteSerializer
from src.routes.services import get_route, get_location_information, get_user_routes, save_route, delete_user_routes, delete_saved_route

class UserSavedRoutesCarAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            saved_routes = get_user_routes(user_email)
            saved_routes = saved_routes.filter(battery__gt=9)
            serializer = SavedRouteSerializer(saved_routes, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class UserSavedRoutesBikeAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            saved_routes = get_user_routes(user_email)
            saved_routes = saved_routes.filter(battery=0)
            serializer = SavedRouteSerializer(saved_routes, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class SaveRouteAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self,request):
        try:
            user_email = request.user
            origin = request.data.get('origin')
            destination = request.data.get('destination')
            created_at = request.data.get('created_at')
            car_id = request.data.get('car_id')
            battery = request.data.get('battery')
            saved_route = save_route(user_email, origin, destination, created_at, car_id, battery)
            serializer = SavedRouteSerializer(saved_route)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Route.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        

class DeleteSavedRouteAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request, saved_route_id):
        try:
            delete_saved_route(saved_route_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Route.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        

class DeleteUserRoutesAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        try:
            user_email = request.user
            delete_user_routes(user_email)
            return Response({"message": "All user's routes deleted successfully"},status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)



class GetRouteAPIView(APIView):
    def get(self, request):
        try:
            origin = request.GET.get('origin')
            destination = request.GET.get('destination')
            api_key = request.GET.get('apiKey')
            car_id = request.GET.get('carId')
            battery_percentage = int(request.GET.get('batteryPercentage'))
            route = get_route(origin, destination, car_id, battery_percentage, api_key)
            return Response(route, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class GetInfoAdressAPIView(APIView):
    def get(self, request):
        try:
            address = request.GET.get('address')
            api_key = request.GET.get('apiKey')
            location = get_location_information(address, api_key)
            return Response(location, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)