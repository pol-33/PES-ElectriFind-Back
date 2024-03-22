from django.contrib import admin
from src.routes import views
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/obtener_ruta/', views.obtener_ruta),
    path('api/users/', include('src.users.urls')),
    path('api/cars/', include('src.cars.urls')),
    path('api/charging_points/', include('src.charging_points.urls')),
]
