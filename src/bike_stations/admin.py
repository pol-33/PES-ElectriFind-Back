from django.contrib import admin

from src.bike_stations.models import BikeStationEvaluation, EvaluationStationReport, FavoriteBikeStation, StationReport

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


class EvaluationStationReportAdmin(admin.ModelAdmin):
    list_display = ('evaluation', 'user', 'comment', 'reported_at')
    actions = ['delete_evaluation']
    
    def delete_evaluation(self, request, queryset):
        for report in queryset:
            evaluation = report.evaluation
            evaluation.delete()
        self.message_user(request, f"Successfully deleted {queryset.count()} evaluations.")
        
        
admin.site.register(EvaluationStationReport, EvaluationStationReportAdmin)
admin.site.register(StationReport, ReportAdmin)