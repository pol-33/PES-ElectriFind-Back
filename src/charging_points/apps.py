from django.apps import AppConfig

class ChargingPointConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'src.charging_points'
    
    def ready(self):
        from src.charging_points import signals
        _ = signals.SIGNALS_IMPORTED
        
        
        
