from django.urls import path

from src.cars.views import UserSavedCarsAPIView, SaveCarAPIView, CarListAPIView, DeleteSavedCarAPIView, \
    BrandListAPIView, BrandModelListAPIView, UpdateSavedCarAPIView, DeleteUserCarsAPIView


urlpatterns = [
    path('all/', CarListAPIView.as_view()),
    path('saved-cars/', UserSavedCarsAPIView.as_view()),
    path('saved-cars/save/', SaveCarAPIView.as_view()),
    path('saved-cars/<int:saved_car_id>/delete/', DeleteSavedCarAPIView.as_view()),
    path('saved-cars/<int:saved_car_id>/update/', UpdateSavedCarAPIView.as_view()),
    path('brands/', BrandListAPIView.as_view()),
    path('brands/<str:brand>/models/', BrandModelListAPIView.as_view()),
    path('users/delete-cars/', DeleteUserCarsAPIView.as_view()),
]
