from django.urls import path

from src.cars.views import UserSavedCarsAPIView, SaveCarAPIView, CarListAPIView, DeleteSavedCarAPIView, \
    BrandListAPIView, BrandModelListAPIView


class ModelListAPIView:
    pass


urlpatterns = [
    path('saved-cars/', UserSavedCarsAPIView.as_view()),
    path('save-car/', SaveCarAPIView.as_view()),
    path('all/', CarListAPIView.as_view()),
    path('delete-saved-car/<int:saved_car_id>/', DeleteSavedCarAPIView.as_view()),
    path('brands/', BrandListAPIView.as_view()),
    path('brands/<str:brand>/models/', BrandModelListAPIView.as_view()),
]
