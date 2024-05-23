from django.apps import AppConfig

class ChargingPointConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'src.bike_stations'
    
    def ready(self):
        from src.bike_stations import signals
        _ = signals.SIGNALS_IMPORTED