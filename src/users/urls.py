from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.users.views import RegisterUserAPIView, UserInfoAPIView, DeleteUserAPIView

urlpatterns = [
    path('login/', TokenObtainPairView.as_view()),
    path('login/refresh/', TokenRefreshView.as_view()),
    path('register/', RegisterUserAPIView.as_view()),
    path('info/', UserInfoAPIView.as_view()),
    path('delete/', DeleteUserAPIView.as_view(),)
]
