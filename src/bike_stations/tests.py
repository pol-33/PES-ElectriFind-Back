from django.db import IntegrityError
from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import UserData, FavoriteBikeStation, StationReport


class ModelsTestCase(TestCase):

    def setUp(self):
        self.user = UserData.objects.create_user(email='testuser@example.com', password='testpass123', name='Test User')
        self.bike_station_id = '1234'

    def test_favorite_bike_station_creation(self):
        favorite = FavoriteBikeStation.objects.create(user=self.user, bikeStation_id=self.bike_station_id)
        self.assertEqual(favorite.user, self.user)
        self.assertEqual(favorite.bikeStation_id, self.bike_station_id)
        self.assertEqual(favorite.getStationId(), self.bike_station_id)

    def test_favorite_bike_station_unique_constraint(self):
        FavoriteBikeStation.objects.create(user=self.user, bikeStation_id=self.bike_station_id)
        with self.assertRaises(IntegrityError):
            FavoriteBikeStation.objects.create(user=self.user, bikeStation_id=self.bike_station_id)

    def test_station_report_creation(self):
        report = StationReport.objects.create(
            bike_station_id=1,
            user=self.user,
            comment='Broken station'
        )
        self.assertEqual(report.bike_station_id, 1)
        self.assertEqual(report.user, self.user)
        self.assertEqual(report.comment, 'Broken station')
        self.assertIsNotNone(report.reported_at)