from django.urls import path
from src.shop.views import GetCarsShopAPIView, GetMyFotosAPIView, PurchaseCarAPIView, GetMyCarsAPIView, GetFotosShopAPIView, PurchaseFotoAPIView

urlpatterns = [
    path('cars_shop/', GetCarsShopAPIView.as_view()),
    path('purchase_car/', PurchaseCarAPIView.as_view()),
    path('my_cars/', GetMyCarsAPIView.as_view()),
    
    path('fotos_shop/', GetFotosShopAPIView.as_view()),  
    path('purchase_foto/', PurchaseFotoAPIView.as_view()), 
    path('my_fotos/', GetMyFotosAPIView.as_view()), 
]
