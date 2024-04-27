from django.urls import path
from src.shop.views import GetCarsShopAPIView, PurchaseCarAPIView

urlpatterns = [
    path('cars_shop/', GetCarsShopAPIView.as_view()),
    path('purchase_car/', PurchaseCarAPIView.as_view()),
]
