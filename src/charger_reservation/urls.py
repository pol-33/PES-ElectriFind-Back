from django.urls import path
#from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.charger_reservation.views import  GetReserves, DeleteReservation, PostReserva, EstaReservat, ReservaMeva

urlpatterns = [
    path('info/<int:charging_point_id>/<str:day>/', GetReserves.as_view()),  
    path('delete/<int:charging_point_id>/<str:day>/<str:horaIni>/<str:horaFi>/', DeleteReservation.as_view()),    
    path('new/', PostReserva.as_view()),
    path('reservat/<int:charging_point_id>/<str:day>/<str:horaIni>/<str:horaFi>/', EstaReservat.as_view()),
    path('reserva_meva/<int:charging_point_id>/<str:day>/<str:horaIni>/<str:horaFi>/', ReservaMeva.as_view()),
    
]
