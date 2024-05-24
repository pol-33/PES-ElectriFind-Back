from django.urls import path

from src.payments.views import UploadUserPaymentDetailsAPIView, GetAllUserPaymentDetailsAPIView, \
    GetUserPaymentDetailsAPIView, StartChargingSessionAPIView, EndChargingSessionAPIView, UserPaymentsAPIView, DeleteUserPaymentDetailsAPIView, GetChargerCurrentSessionAPIView

urlpatterns = [
    path('all/', UserPaymentsAPIView.as_view()),
    path('payment-details/', GetAllUserPaymentDetailsAPIView.as_view()),
    path('payment-details/<int:payment_details_id>/', GetUserPaymentDetailsAPIView.as_view()),
    path('payment-details/upload/', UploadUserPaymentDetailsAPIView.as_view()),
    path('payment-details/<int:payment_details_id>/delete/', DeleteUserPaymentDetailsAPIView.as_view()),
    path('charging-sessions/<str:charging_point_id>/start/', StartChargingSessionAPIView.as_view()),
    path('charging-sessions/<str:charging_point_id>/end/', EndChargingSessionAPIView.as_view()),
    path('charging-sessions/<str:charging_point_id>pay/', GetChargerCurrentSessionAPIView.as_view()),
]