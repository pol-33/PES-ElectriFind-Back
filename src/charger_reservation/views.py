from email.utils import parsedate
import re
from django.http import JsonResponse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.charger_reservation.models import ChargingPointReservation
from src.users.models import UserData
from src.charger_reservation.serializers import ReservationSerializer


class GetReserves(APIView): 
    
    def get(self, request, charging_point_id, day):
        try:
            # Convertir la cadena 'day' a un objeto date
            date_regex = re.compile(r'^\d{4}-\d{2}-\d{2}$')
            data = bool(date_regex.match(day))
            
            if not data:
                return Response({"error": "Invalid date format. Use YYYY-MM-DD."}, status=400)

            # Filtrar las reservas por 'charging_point_id' y 'day'
            reservations = ChargingPointReservation.objects.filter(charging_point_id=charging_point_id, day=day)
            data = [
                {
                    'id': reservation.id,
                    'charging_point_id': reservation.charging_point_id,
                    'user': reservation.user.id if reservation.user else None,  # Si `user` es una relación, asegúrate de acceder correctamente
                    'day': reservation.day,
                    'horaIni': reservation.horaIni,
                    'horaFi': reservation.horaFi
                } for reservation in reservations
            ]
            return Response(data, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class EstaReservat(APIView): 
    
    def get(self, request, charging_point_id, day, horaIni, horaFi):
        try:
            reservations = ChargingPointReservation.objects.filter(
            charging_point_id=charging_point_id,
            day=day,
            horaIni=horaIni,
            horaFi=horaFi
        )
            if reservations.exists():
                return JsonResponse({'available': False})
            else:
                return JsonResponse({'available': True})
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class PostReserva(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            email = request.user
            user = UserData.objects.get(email=email)
            charging_point_id = int(request.data.get('charging_point_id'))
            day = request.data.get('day') 
            horaIni = request.data.get('horaIni') 
            horaFi = request.data.get('horaFi') 
            if not (charging_point_id and day and horaIni and horaFi):
                return Response({'message': 'Todos los campos son obligatorios'}, status=status.HTTP_400_BAD_REQUEST)
            reservation = ChargingPointReservation.objects.create(charging_point_id = charging_point_id, user=user, day=day, horaIni= horaIni, horaFi= horaFi)
            reservation.save()
            serializer = ReservationSerializer(reservation)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except UserData.DoesNotExist:
            return Response({'message': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteReservation(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request, charging_point_id, day, horaIni, horaFi):
        email = request.user.email  # Acceder al email del usuario autenticado

        # Validación del formato de la fecha y horas
        date_regex = re.compile(r'^\d{4}-\d{2}-\d{2}$')
        time_regex = re.compile(r'^\d{2}:\d{2}$')
        
        if not date_regex.match(day):
            return Response({"error": "Invalid date format. Use YYYY-MM-DD."}, status=status.HTTP_400_BAD_REQUEST)
        
        if not time_regex.match(horaIni) or not time_regex.match(horaFi):
            return Response({"error": "Invalid time format. Use HH:MM."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = UserData.objects.get(email=email)
        except UserData.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            reservation = ChargingPointReservation.objects.get(
                user=user,
                charging_point_id=charging_point_id,
                day=day,
                horaIni=horaIni,
                horaFi=horaFi
            )
        except ChargingPointReservation.DoesNotExist:
            return Response(
                {"error": "Reservation not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        
        reservation.delete()
        return Response(
            {"message": "Reservation deleted successfully"},
            status=status.HTTP_200_OK
        )
    
class ReservaMeva(APIView): 
    
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, charging_point_id, day, horaIni, horaFi):
        try:
            user = request.user
            reservations = ChargingPointReservation.objects.filter(
                charging_point_id=charging_point_id,
                day=day,
                horaIni=horaIni,
                horaFi=horaFi,
                user=user
            )
            if reservations.exists():
                return JsonResponse({'is_mine': True})
            else:
                return JsonResponse({'is_mine': False})
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)