from django.urls import path
#from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.charging_points.views import ChargingPointEvaluationAPIView, ChargingPointInfoAPIView, ChargingPointsLocationsAPIView, UserFavoriteChargingPointsAPIView, SaveFavoriteChargingPointAPIView, DeleteSavedFavoriteChargingPointAPIView

urlpatterns = [
    path('info/<str:id>', ChargingPointInfoAPIView.as_view()),
    path('all/', ChargingPointsLocationsAPIView.as_view()),
    path('fav_all/', UserFavoriteChargingPointsAPIView.as_view()),
    path('fav_save/', SaveFavoriteChargingPointAPIView.as_view()),
    path('fav_delete/', DeleteSavedFavoriteChargingPointAPIView.as_view()),
    path('evaluation/<int:charging_point_id>/', ChargingPointEvaluationAPIView.as_view()),
    path('average_rating/<int:charging_point_id>/', ChargingPointEvaluationAPIView.as_view()),  # Add this line
    path('evaluations/<int:charging_point_id>/', ChargingPointEvaluationAPIView.as_view()),  # Add this line
    
]

