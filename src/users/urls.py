from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from src.users.views import RegisterUserAPIView, UserInfoAPIView, DeleteUserAPIView
from src.users.views import ChangePasswordAPIView, EditProfileAPIView, RegisterUserAPIView, UserInfoAPIView, ChangeProfilePhotoAPIView
from src.users.views import RegisterUserAPIView, UserInfoAPIView, DeleteUserAPIView, ChangePasswordAPIView, EditProfileAPIView, UpdatePointsUserAPIView, GenerateRecuperationCode, ChangeForgottenPassword
from src.charging_points.views import ChargingPointEvaluationAPIView

urlpatterns = [
    path('login/', TokenObtainPairView.as_view()),
    path('login/refresh/', TokenRefreshView.as_view()),
    path('register/', RegisterUserAPIView.as_view()),
    path('changePassword/', ChangePasswordAPIView.as_view()),
    path('editProfile/', EditProfileAPIView.as_view()),
    path('info/', UserInfoAPIView.as_view()),
    path('delete/', DeleteUserAPIView.as_view()),
    path('updatePoints/', UpdatePointsUserAPIView.as_view()),
    path('charging_points/<int:charging_point_id>/evaluation/', ChargingPointEvaluationAPIView.as_view(), name='charging_point_evaluation'),
    path('selecciona_foto/', ChangeProfilePhotoAPIView.as_view()),

    path('generateCode/', GenerateRecuperationCode.as_view()),
    path('forgotPassword/', ChangeForgottenPassword.as_view()),
]
