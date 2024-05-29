from django.urls import path
#from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.bike_stations.views import BikeStationEvaluationAPIView, BikeStationLocationsAPIView, BikeStationInfoAPIView, BikeStationReportRatingAPIView, CheckReportStatusAPIView, ReportStationAPIView, UserFavoriteBikeStationsAPIView, SaveFavoriteBikeStationAPIView, DeleteSavedFavoriteBikeStationAPIView, BikeStationEvaluationAIRecapAPIView 

urlpatterns = [
    path('info/<str:id>', BikeStationInfoAPIView.as_view()),
    path('all/', BikeStationLocationsAPIView.as_view()),
    path('fav_all/', UserFavoriteBikeStationsAPIView.as_view()),
    path('fav_save/', SaveFavoriteBikeStationAPIView.as_view()),
    path('fav_delete/', DeleteSavedFavoriteBikeStationAPIView.as_view()),
    path('report/<int:bike_station_id>/', ReportStationAPIView.as_view()),
    path('check_reported/<int:bike_station_id>/', CheckReportStatusAPIView.as_view()),
    path('evaluation/<int:bike_station_id>/', BikeStationEvaluationAPIView.as_view()),
    path('average_rating/<int:bike_station_id>/', BikeStationEvaluationAPIView.as_view()),
    path('evaluations/<int:bike_station_id>/', BikeStationEvaluationAPIView.as_view()),
    path('evaluation/delete/<int:bike_station_id>/<int:evaluation_id>', BikeStationEvaluationAPIView.as_view()),
    path('report_rating/<int:bike_station_id>/<int:evaluation_id>', BikeStationReportRatingAPIView.as_view()),
    path('evaluations_get_recap/<int:bike_station_id>/', BikeStationEvaluationAIRecapAPIView.as_view()),
]
