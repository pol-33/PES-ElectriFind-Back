from django.test import TestCase
from django.core.exceptions import ValidationError, ObjectDoesNotExist
from django.db.utils import IntegrityError
from .models import UserData, FavoriteChargingPointData, ChargingPointEvaluation, ChargingPointReport
from .services import saveFavoriteChargingPoints, deleteSavedFavoriteChargingPoints


class ModelsTestCase(TestCase):
    def setUp(self):
        self.user = UserData.objects.create_user(email='testuser@example.com', name='Test User')
        self.user.set_password('testpass123')
        self.charging_point_id = '44185953'

    def test_favorite_charging_point_creation(self):
        favorite = FavoriteChargingPointData.objects.create(user=self.user, charging_point_id=self.charging_point_id)
        self.assertEqual(favorite.user, self.user)
        self.assertEqual(favorite.charging_point_id, self.charging_point_id)
        self.assertEqual(favorite.getChrgId(), self.charging_point_id)

    def test_favorite_charging_point_unique_constraint(self):
        FavoriteChargingPointData.objects.create(user=self.user, charging_point_id=self.charging_point_id)
        with self.assertRaises(IntegrityError):
            FavoriteChargingPointData.objects.create(user=self.user, charging_point_id=self.charging_point_id)

    def test_charging_point_evaluation_creation(self):
        evaluation = ChargingPointEvaluation.objects.create(
            charging_point_id=1,
            user=self.user,
            rating=4,
            comment='Great spot!',
            username='testuser'
        )
        self.assertEqual(evaluation.charging_point_id, 1)
        self.assertEqual(evaluation.user, self.user)
        self.assertEqual(evaluation.rating, 4)
        self.assertEqual(evaluation.comment, 'Great spot!')
        self.assertEqual(evaluation.getRating(), 4)

    def test_charging_point_evaluation_unique_constraint(self):
        ChargingPointEvaluation.objects.create(
            charging_point_id=1,
            user=self.user,
            rating=4,
            comment='Great spot!',
            username='testuser'
        )
        with self.assertRaises(IntegrityError):
            ChargingPointEvaluation.objects.create(
                charging_point_id=1,
                user=self.user,
                rating=3,
                comment='Not bad',
                username='testuser'
            )

    def test_charging_point_report_creation(self):
        report = ChargingPointReport.objects.create(
            charging_point_id=1,
            user=self.user,
            comment='Broken charger'
        )
        self.assertEqual(report.charging_point_id, 1)
        self.assertEqual(report.user, self.user)
        self.assertEqual(report.comment, 'Broken charger')
        self.assertIsNotNone(report.reported_at)

    def test_charging_point_report_multiple_reports(self):
        report1 = ChargingPointReport.objects.create(
            charging_point_id=1,
            user=self.user,
            comment='Broken charger'
        )
        other_user = UserData.objects.create_user(email='otheruser@example.com', password='testpass123',
                                                  name='Other User')
        report2 = ChargingPointReport.objects.create(
            charging_point_id=1,
            user=other_user,
            comment='Still broken'
        )
        self.assertNotEqual(report1, report2)


class FavFunctionsTestCase(TestCase):

    def setUp(self):
        self.user_email = 'testuser@example.com'
        self.fav_id = '1234'
        self.user = UserData.objects.create_user(email=self.user_email, password='testpass123', name='Test User')
        self.favorite = FavoriteChargingPointData.objects.create(user=self.user, charging_point_id=self.fav_id)

    def test_save_favorite_charging_points(self):
        saveFavoriteChargingPoints(self.user_email, '5678')
        new_favorite = FavoriteChargingPointData.objects.get(charging_point_id='5678', user=self.user)
        self.assertEqual(new_favorite.user, self.user)
        self.assertEqual(new_favorite.charging_point_id, '5678')

    def test_delete_saved_favorite_charging_points(self):
        deleteSavedFavoriteChargingPoints(self.fav_id, self.user_email)
        with self.assertRaises(ObjectDoesNotExist):
            FavoriteChargingPointData.objects.get(charging_point_id=self.fav_id, user=self.user)