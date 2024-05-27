from django.contrib import admin

from src.bike_stations.models import BikeStationEvaluation, FavoriteBikeStation, StationReport

admin.site.register(FavoriteBikeStation)
admin.site.register(BikeStationEvaluation)

class ReportAdmin(admin.ModelAdmin):
    list_display = ('bike_station_id', 'comment', 'reported_at')
    actions = ['block_station', 'unblock_station']
    
    def block_station(self, request, queryset):
        for report in queryset:
            station = report.station
            station.status = 'blocked'
            station.save()
        self.message_user(request, "Selected stations have been blocked.")
    
    def unblock_station(self, request, queryset):
        for report in queryset:
            bike_station_id = report.bike_station_id
            StationReport.objects.filter(bike_station_id=bike_station_id).delete()
        self.message_user(request, "All reports for selected stations have been deleted, unblocking them.")
        
admin.site.register(StationReport, ReportAdmin)