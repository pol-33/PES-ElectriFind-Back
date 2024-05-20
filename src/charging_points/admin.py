from django.contrib import admin

from src.charging_points.models import FavoriteChargingPointData, ChargingPointEvaluation, ChargingPointReport

admin.site.register(FavoriteChargingPointData)
admin.site.register(ChargingPointEvaluation)


class ReportAdmin(admin.ModelAdmin):
    list_display = ('charging_point_id', 'comment', 'reported_at')
    actions = ['block_charger']
    
    def block_charger(self, request, queryset):
        for report in queryset:
            charger = report.charger
            charger.status = 'blocked'
            charger.save()
        self.message_user(request, "Selected chargers have been blocked.")
        
        
admin.site.register(ChargingPointReport, ReportAdmin)