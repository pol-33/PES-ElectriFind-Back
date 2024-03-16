from django.urls import path

from src.cars.views import UserSavedCarsAPIView, SaveCarAPIView, CarsListAPIView, DeleteSavedCarAPIView

urlpatterns = [
    path('saved-cars/', UserSavedCarsAPIView.as_view()),
    path('save-car/', SaveCarAPIView.as_view()),
    path('all/', CarsListAPIView.as_view()),
    path('delete-saved-car/<int:saved_car_id>/', DeleteSavedCarAPIView.as_view()),
]
