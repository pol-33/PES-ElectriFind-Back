from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from src.users.views import ChangePasswordAPIView, EditProfileAPIView, RegisterUserAPIView, UserInfoAPIView

urlpatterns = [
    path('login/', TokenObtainPairView.as_view()),
    path('login/refresh/', TokenRefreshView.as_view()),
    path('register/', RegisterUserAPIView.as_view()),
    path('changePassword/', ChangePasswordAPIView.as_view()),
    path('editProfile/', EditProfileAPIView.as_view()),
    path('info/', UserInfoAPIView.as_view()),
]
