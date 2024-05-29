from django.conf import settings
from django.urls import path, register_converter
from .converters import FloatConverter
from django.conf.urls.static import static


register_converter(FloatConverter, 'float')
#from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.charging_points.views import ChargingPointEvaluationAPIView, ChargingPointInfoAPIView, ChargingPointReportRatingAPIView, ChargingPointsLocationsAPIView, CheckReportStatusAPIView, UserFavoriteChargingPointsAPIView, SaveFavoriteChargingPointAPIView, DeleteSavedFavoriteChargingPointAPIView, CharginPointsOfLocationAPIView, ChargingTypesAPIView, ChargingPointReportAPIView, ChargingPointEvaluationAIRecapAPIView

urlpatterns = [
    path('info/<str:id>', ChargingPointInfoAPIView.as_view()),
    path('all/', ChargingPointsLocationsAPIView.as_view()),
    path('all/<float:lat>/<float:long>/', CharginPointsOfLocationAPIView.as_view()),
    path('fav_all/', UserFavoriteChargingPointsAPIView.as_view()),
    path('fav_save/', SaveFavoriteChargingPointAPIView.as_view()),
    path('fav_delete/', DeleteSavedFavoriteChargingPointAPIView.as_view()),
    path('evaluation/<int:charging_point_id>/', ChargingPointEvaluationAPIView.as_view()),
    path('average_rating/<int:charging_point_id>/', ChargingPointEvaluationAPIView.as_view()),
    path('evaluations/<int:charging_point_id>/', ChargingPointEvaluationAPIView.as_view()),
    path('evaluation/delete/<int:charging_point_id>/<int:evaluation_id>', ChargingPointEvaluationAPIView.as_view()),
    path('types/', ChargingTypesAPIView.as_view()),
    path('report/<int:charging_point_id>', ChargingPointReportAPIView.as_view()),
    path('check_reported/<int:charging_point_id>/', CheckReportStatusAPIView.as_view()),
    path('report_rating/<int:charging_point_id>/<int:evaluation_id>', ChargingPointReportRatingAPIView.as_view()),
    path('evaluations_get_recap/<int:charging_point_id>/', ChargingPointEvaluationAIRecapAPIView.as_view()),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
