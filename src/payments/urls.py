from django.urls import path

from src.payments.views import UploadUserPaymentDetailsAPIView, GetAllUserPaymentDetailsAPIView, \
    GetUserPaymentDetailsAPIView, StartChargingSessionAPIView, EndChargingSessionAPIView

urlpatterns = [
    path('payment-details/', GetAllUserPaymentDetailsAPIView.as_view()),
    path('payment-details/<int:payment_details_id>/', GetUserPaymentDetailsAPIView.as_view()),
    path('payment-details/upload/', UploadUserPaymentDetailsAPIView.as_view()),
    path('charging-sessions/<str:charging_point_id>/start/', StartChargingSessionAPIView.as_view()),
    path('charging-sessions/<str:charging_point_id>/end/', EndChargingSessionAPIView.as_view()),
]