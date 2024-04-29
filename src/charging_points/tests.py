from django.test import TestCase

from src.charging_points.models import FavoriteChargingPointData as Fav
from src.users.models import UserData, UserManager

# Create your tests here.
def testUser():
    u = UserManager.create_user("email@email.com", "password")
    Fav (u, "0")

