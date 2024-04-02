from django.contrib import admin

from src.cars.models import Car, SavedCar

# Register your models here.
admin.site.register(Car)
admin.site.register(SavedCar)
