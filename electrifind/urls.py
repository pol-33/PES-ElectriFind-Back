from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('src.users.urls')),
    path('api/cars/', include('src.cars.urls')),
    path('api/charging_points/', include('src.charging_points.urls')),
]
