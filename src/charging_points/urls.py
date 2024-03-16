from django.urls import path
#from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.charging_points.views import ChargingPointInfoAPIView

urlpatterns = [
    path('info/', ChargingPointInfoAPIView.as_view()),
]
