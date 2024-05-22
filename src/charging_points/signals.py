# charging_points/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.admin.models import LogEntry, ADDITION
from django.contrib.contenttypes.models import ContentType
from .models import ChargingPointReport

@receiver(post_save, sender=ChargingPointReport)
def log_new_report(sender, instance, created, **kwargs):
    if created:
        # Get the content type of the instance (ChargingPointReport)
        content_type = ContentType.objects.get_for_model(instance)
        
        # Log the creation action using LogEntry
        LogEntry.objects.log_action(
            user_id=instance.user_id,  # Accessing the user's ID through ForeignKey
            content_type_id=content_type.pk,
            object_id=instance.pk,
            object_repr=str(instance),
            action_flag=ADDITION,  # ADDITION signifies a new report entry
            change_message=f'Report created: {instance.comment}',
        )

SIGNALS_IMPORTED = True