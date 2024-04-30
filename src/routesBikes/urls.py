from django.urls import path

from src.routesBikes.views import GetRouteBikeAPIView

urlpatterns = [
    path('get_route_bikes/', GetRouteBikeAPIView.as_view())
]