from django.urls import path

from src.shop.views import GetCarsShopAPIView

urlpatterns = [
    path('cars_shop/', GetCarsShopAPIView.as_view()),
]