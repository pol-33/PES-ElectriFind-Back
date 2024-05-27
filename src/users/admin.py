from django.contrib import admin

from src.users.models import UserData, RecuperationCode

# Register your models here.
admin.site.register(UserData)
admin.site.register(RecuperationCode)
