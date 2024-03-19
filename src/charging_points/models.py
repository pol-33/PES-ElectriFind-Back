from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models


#class ChargingPointManager(BaseUserManager):
#
#    use_in_migrations = True
#
#    def create_user(self, email, password=None, **extra_fields):
#        if not email:
#            raise ValueError('Email is required')
#        user = self.model(email=self.normalize_email(email), **extra_fields)
#        user.set_password(password)
#        user.save(using=self._db)
#        return user
#
#    def create_superuser(self, email, password, **extra_fields):
#        extra_fields.setdefault('is_staff', True)
#        extra_fields.setdefault('is_superuser', True)
#        extra_fields.setdefault('is_active', True)
#
#        if extra_fields.get('is_staff') is not True:
#            raise ValueError('Super user must have is_staff=True.')
#        if extra_fields.get('is_superuser') is not True:
#            raise ValueError('Superuser must have is_superuser=True.')
#
#        return self.create_user(email, password, **extra_fields)
#
#
#class ChargingPointData(AbstractUser):
#    id = None
#    speed = models.CharField(max_length=100, unique=True)
#    connection = models.CharField(max_length=100, unique=True)
#    latitud = models.DateTimeField(auto_now_add=True)
#    longitud = models.BooleanField(default=False)
#    adress = models.BooleanField(default=True)
#    kw = models.BooleanField(default=False)
#    provinence = models.BooleanField(default=False)
#    municipi = models.BooleanField(default=False)
#    muncode = models.BooleanField(default=False)
#    numplaces = models.BooleanField(default=False)
#
#    objects = ChargingPointManager()
#
#    #USERNAME_FIELD = 'email'
#    #REQUIRED_FIELDS = ['name']
#
#    def __str__(self):
#        return self.id
#