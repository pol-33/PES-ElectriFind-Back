from django.urls import path

from src.prova import views

urlpatterns = [
    path('hello/', views.ProvaAPIView.as_view(), name='hello'),
]
