from django.urls import path

from api.prova import views

urlpatterns = [
    path('hello/', views.ProvaAPIView.as_view(), name='hello'),
]
