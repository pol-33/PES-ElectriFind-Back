from django.test import TestCase
from django.contrib.auth import get_user_model

from src.users.models import UserData
from src.users.services import delete_user, change_password, edit_profile

class UserManagerTests(TestCase):
    def test_create_user(self):
        user = UserData.objects.create_user(email='testuser@example.com', name='Test User')
        user.set_password('testpass123')
        self.assertEqual(user.email, 'testuser@example.com')
        self.assertTrue(user.check_password('testpass123'))
        self.assertEqual(user.name, 'Test User')
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertTrue(user.is_active)
        self.assertEqual(user.punts, 50)

    def test_create_user_without_email(self):
        with self.assertRaises(ValueError):
            UserData.objects.create_user(email='', name='Test User')

    def test_create_superuser(self):
        superuser = UserData.objects.create_superuser(email='superuser@example.com', name='Super User', password='superpass123')
        self.assertEqual(superuser.email, 'superuser@example.com')
        self.assertTrue(superuser.check_password('superpass123'))
        self.assertEqual(superuser.name, 'Super User')
        self.assertTrue(superuser.is_staff)
        self.assertTrue(superuser.is_superuser)
        self.assertTrue(superuser.is_active)

    def test_create_superuser_with_incorrect_is_staff(self):
        with self.assertRaises(ValueError):
            UserData.objects.create_superuser(email='superuser@example.com', name='Super User', password='superpass123',is_staff=False)

    def test_create_superuser_with_incorrect_is_superuser(self):
        with self.assertRaises(ValueError):
            UserData.objects.create_superuser(email='superuser@example.com', name='Super User', password='superpass123', is_superuser=False)


class UserServicesTests(TestCase):
    def setUp(self):
        self.user = UserData.objects.create_user(email='testuser@example.com', name='Test User')
        self.user.set_password('testpass123')

    def test_delete_user_success(self):
        delete_user('testuser@example.com')
        with self.assertRaises(UserData.DoesNotExist):
            UserData.objects.get(email='testuser@example.com')

    def test_delete_user_nonexistent(self):
        with self.assertRaises(ValueError) as context:
            delete_user('nonexistent@example.com')
        self.assertEqual(str(context.exception), "User does not exist")

    def test_change_password_wrong_old_password(self):
        change_password('testuser@example.com', 'wrongoldpass', 'newpass456')
        self.assertTrue(self.user.check_password('testpass123'))

    def test_edit_profile_success(self):
        edit_profile('testuser@example.com', 'New Name')
        self.user.refresh_from_db()
        self.assertEqual(self.user.name, 'New Name')

    def test_edit_profile_no_name(self):
        edit_profile('testuser@example.com', None)
        self.user.refresh_from_db()
        self.assertEqual(self.user.name, 'Test User')

