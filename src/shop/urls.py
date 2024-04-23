from django.urls import path

from src.shop import views

urlpatterns = [
    path('cars_shop/', views.get_cars_shop, name='get_cars_shop'),
]