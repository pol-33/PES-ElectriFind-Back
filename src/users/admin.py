from django.contrib import admin

from src.users.models import UserData , RecuperationCode

admin.site.register(UserData)
admin.site.register(RecuperationCode)
