from django.contrib import admin

from src.charging_points.models import FavoriteChargingPointData, ChargingPointEvaluation

admin.site.register(FavoriteChargingPointData)
admin.site.register(ChargingPointEvaluation)