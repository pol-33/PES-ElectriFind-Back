from django.urls import path

from src.routes.views import GetRouteAPIView
from src.routes.views import GetInfoAdressAPIView

urlpatterns = [
    path('get-route/', GetRouteAPIView.as_view()),
    path('get-info/', GetInfoAdressAPIView.as_view()),
]