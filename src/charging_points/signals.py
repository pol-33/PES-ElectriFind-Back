# charging_points/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import ChargingPointReport

@receiver(post_save, sender=ChargingPointReport)
def notify_admin(sender, instance, created, **kwargs):
    if created:
        admin_email = 'admin@example.com'
        send_mail(
            'New Charger Report',
            f'A new report has been submitted:\n\n{instance.comment}',
            'no-reply@example.com',
            [admin_email],
            fail_silently=False,
        )

SIGNALS_IMPORTED = True