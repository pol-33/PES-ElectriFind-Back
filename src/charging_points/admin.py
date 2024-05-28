from django.contrib import admin

from src.charging_points.models import FavoriteChargingPointData, ChargingPointEvaluation, ChargingPointReport, EvaluationReport

admin.site.register(FavoriteChargingPointData)
admin.site.register(ChargingPointEvaluation)


class ReportAdmin(admin.ModelAdmin):
    list_display = ('charging_point_id', 'comment', 'reported_at')
    actions = ['block_charger', 'unblock_charger']
    
    def block_charger(self, request, queryset):
        for report in queryset:
            charger = report.charger
            charger.status = 'blocked'
            charger.save()
        self.message_user(request, "Selected chargers have been blocked.")
    
    def unblock_charger(self, request, queryset):
        for report in queryset:
            charging_point_id = report.charging_point_id
            ChargingPointReport.objects.filter(charging_point_id=charging_point_id).delete()
        self.message_user(request, "All reports for selected chargers have been deleted, unblocking them.")
            
            
class EvaluationReportAdmin(admin.ModelAdmin):
    list_display = ('evaluation', 'user', 'comment', 'reported_at')
    actions = ['delete_evaluation']
    
    def delete_evaluation(self, request, queryset):
        for report in queryset:
            evaluation = report.evaluation
            evaluation.delete()
        self.message_user(request, f"Successfully deleted {queryset.count()} evaluations.")
        
        
admin.site.register(ChargingPointReport, ReportAdmin)
admin.site.register(EvaluationReport, EvaluationReportAdmin)