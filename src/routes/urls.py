from django.urls import path

from src.routes.views import GetRouteAPIView, GetInfoAdressAPIView, UserSavedRoutesCarAPIView, UserSavedRoutesBikeAPIView, SaveRouteAPIView, \
DeleteSavedRouteAPIView, DeleteUserRoutesAPIView

urlpatterns = [
    path('get-route/', GetRouteAPIView.as_view()),
    path('get-info/', GetInfoAdressAPIView.as_view()),
    path('saved-routes/car', UserSavedRoutesCarAPIView.as_view()),
    path('saved-routes/bike', UserSavedRoutesBikeAPIView.as_view()),
    path('saved-routes/save/', SaveRouteAPIView.as_view()),
    path('saved-routes/<int:saved_route_id>/delete/', DeleteSavedRouteAPIView.as_view()),
    path('users/delete-routes/', DeleteUserRoutesAPIView.as_view()),

]