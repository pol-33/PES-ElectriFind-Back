from django.contrib import admin
from src.routes import views
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('obtener-ruta/', views.obtener_ruta, name='obtener-ruta'),
    path('cancelar_ruta/', views.cancelar_ruta, name='cancelar-ruta'),
    path('api/users/', include('src.users.urls')),
    path('api/cars/', include('src.cars.urls')),
    path('api/charging_points/', include('src.charging_points.urls')),
]
