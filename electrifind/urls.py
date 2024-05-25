

from django.contrib import admin
from src.routes import views
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/routes/', include('src.routes.urls')),
    path('api/users/', include('src.users.urls')),
    path('api/charger_reservation/', include('src.charger_reservation.urls')),
    path('api/cars/', include('src.cars.urls')),
    path('api/charging_points/', include('src.charging_points.urls')),
    path('api/bike_stations/', include('src.bike_stations.urls')),
    path('api/shop/', include('src.shop.urls')),
    path('api/routesBikes/', include('src.routesBikes.urls')),
]

