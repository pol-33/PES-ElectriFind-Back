from django.urls import path
#from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.bike_stations.views import BikeStationLocationsAPIView, BikeStationInfoAPIView, CheckReportStatusAPIView, ReportStationAPIView, UserFavoriteBikeStationsAPIView, SaveFavoriteBikeStationAPIView, DeleteSavedFavoriteBikeStationAPIView

urlpatterns = [
    path('info/<str:id>', BikeStationInfoAPIView.as_view()),
    path('all/', BikeStationLocationsAPIView.as_view()),
    path('fav_all/', UserFavoriteBikeStationsAPIView.as_view()),
    path('fav_save/', SaveFavoriteBikeStationAPIView.as_view()),
    path('fav_delete/', DeleteSavedFavoriteBikeStationAPIView.as_view()),
    path('report/<int:bike_station_id>/', ReportStationAPIView.as_view()),
    path('check_reported/<int:bike_station_id>/', CheckReportStatusAPIView.as_view()),
    
]
