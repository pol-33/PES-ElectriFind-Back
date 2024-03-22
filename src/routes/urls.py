from django.urls import path

from src.routes.views import GetRouteAPIView

urlpatterns = [
    path('get-route/', GetRouteAPIView.as_view())
]