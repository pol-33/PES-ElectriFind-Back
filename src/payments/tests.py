
from django.test import TestCase
from datetime import datetime, date, time, timedelta
from django.db import IntegrityError
from rest_framework.exceptions import PermissionDenied

from .models import UserPaymentDetails, ChargingSession, Payment
from .services import add_spaces_every_four_chars, save_user_payment_details, delete_payment_details, \
    get_payment_details, get_user_payment_details, start_charging_session, end_charging_session, get_user_payments, \
    get_charger_current_session
from ..users.models import UserData

class UserPaymentDetailsTests(TestCase):
    def setUp(self):
        self.user = UserData.objects.create_user(email='testuser@example.com', name='Test User')
        self.user.set_password('testpass123')

    def test_create_user_payment_details(self):
        payment_details = UserPaymentDetails.objects.create(
            user=self.user,
            card_name='Test User',
            card_number='1234567890123456',
            expiration_month=12,
            expiration_year=25,
            cvc='123'
        )
        self.assertEqual(payment_details.user, self.user)
        self.assertEqual(payment_details.card_name, 'Test User')
        self.assertEqual(payment_details.card_number, '1234567890123456')
        self.assertEqual(payment_details.expiration_month, 12)
        self.assertEqual(payment_details.expiration_year, 25)
        self.assertEqual(payment_details.cvc, '123')

    def test_invalid_expiration_month(self):
        with self.assertRaises(IntegrityError):
            UserPaymentDetails.objects.create(
                user=self.user,
                card_name='Test User',
                card_number='1234567890123456',
                expiration_month=13,
                expiration_year=25,
                cvc='123'
            )

    def test_invalid_expiration_year(self):
        with self.assertRaises(IntegrityError):
            UserPaymentDetails.objects.create(
                user=self.user,
                card_name='Test User',
                card_number='1234567890123456',
                expiration_month=12,
                expiration_year=23,
                cvc='123'
            )

class ChargingSessionTests(TestCase):

    def setUp(self):
        self.user = UserData.objects.create_user(email='testuser@example.com', name='Test User')
        self.user.set_password('testpass123')

    def test_create_charging_session(self):
        session = ChargingSession.objects.create(
            user=self.user,
            charger_id='charger1',
            start_date=date(2024, 5, 25),
            start_time=time(10, 0, 0)
        )
        self.assertEqual(session.user, self.user)
        self.assertEqual(session.charger_id, 'charger1')
        self.assertEqual(session.start_date, date(2024, 5, 25))
        self.assertEqual(session.start_time, time(10, 0, 0))

    def test_get_duration(self):
        session = ChargingSession.objects.create(
            user=self.user,
            charger_id='charger1',
            start_date=date(2024, 5, 25),
            start_time=time(10, 0, 0),
            end_date=date(2024, 5, 25),
            end_time=time(12, 0, 0)
        )
        duration = session.get_duration(date(2024, 5, 25), time(12, 0, 0))
        self.assertEqual(duration, timedelta(hours=2))

class PaymentTests(TestCase):

    def setUp(self):
        self.user = UserData.objects.create_user(email='testuser@example.com', name='Test User')
        self.user.set_password('testpass123')
        self.payment_details = UserPaymentDetails.objects.create(
            user=self.user,
            card_name='Test User',
            card_number='1234567890123456',
            expiration_month=12,
            expiration_year=25,
            cvc='123'
        )
        self.session = ChargingSession.objects.create(
            user=self.user,
            charger_id='charger1',
            start_date=date(2024, 5, 25),
            start_time=time(10, 0, 0)
        )

    def test_create_payment(self):
        payment = Payment.objects.create(
            user=self.user,
            payment_details=self.payment_details,
            charger_id='charger1',
            charger_name='Charger One',
            session=self.session,
            duration=2.0,
            amount=20.0
        )
        self.assertEqual(payment.user, self.user)
        self.assertEqual(payment.payment_details, self.payment_details)
        self.assertEqual(payment.charger_id, 'charger1')
        self.assertEqual(payment.charger_name, 'Charger One')
        self.assertEqual(payment.session, self.session)
        self.assertEqual(payment.duration, 2.0)
        self.assertEqual(payment.amount, 20.0)
        self.assertEqual(payment.date, date.today())

    def test_invalid_amount(self):
        with self.assertRaises(IntegrityError):
            Payment.objects.create(
                user=self.user,
                payment_details=self.payment_details,
                charger_id='charger1',
                charger_name='Charger One',
                session=self.session,
                duration=2.0,
                amount=-5.0
            )


class PaymentServiceTests(TestCase):
    def setUp(self):
        self.user = UserData.objects.create_user(email='testuser@example.com', name='Test User')
        self.user.set_password('testpass123')
        self.other_user = UserData.objects.create_user(email='otheruser@example.com', name='Other User')
        self.other_user.set_password('testpass123')
        self.payment_details = UserPaymentDetails.objects.create(
            user=self.user,
            card_name='Test User',
            card_number='1234567890123456',
            expiration_month=12,
            expiration_year=25,
            cvc='123'
        )
        self.charging_session = ChargingSession.objects.create(
            user=self.user,
            charger_id='44185953',
            start_date=datetime.now().date(),
            start_time=datetime.now().time()
        )

    def test_add_spaces_every_four_chars(self):
        formatted_number = add_spaces_every_four_chars('1234567890123456')
        self.assertEqual(formatted_number, '1234 5678 9012 3456 ')

    def test_save_user_payment_details(self):
        payment_details = save_user_payment_details(
            user_email='testuser@example.com',
            card_name='Test User',
            card_number='1234567890123456',
            expiration_month=12,
            expiration_year=25,
            cvc='123'
        )
        self.assertEqual(payment_details.user, self.user)
        self.assertEqual(payment_details.card_name, 'Test User')
        self.assertEqual(payment_details.card_number, '1234 5678 9012 3456 ')
        self.assertEqual(payment_details.expiration_month, 12)
        self.assertEqual(payment_details.expiration_year, 25)
        self.assertEqual(payment_details.cvc, '123')

    def test_delete_payment_details_success(self):
        delete_payment_details('testuser@example.com', self.payment_details.id)
        with self.assertRaises(UserPaymentDetails.DoesNotExist):
            UserPaymentDetails.objects.get(id=self.payment_details.id)

    def test_delete_payment_details_permission_denied(self):
        with self.assertRaises(PermissionDenied):
            delete_payment_details('otheruser@example.com', self.payment_details.id)

    def test_get_payment_details_success(self):
        payment_details = get_payment_details('testuser@example.com', self.payment_details.id)
        self.assertEqual(payment_details, self.payment_details)

    def test_get_payment_details_permission_denied(self):
        with self.assertRaises(PermissionDenied):
            get_payment_details('otheruser@example.com', self.payment_details.id)

    def test_get_user_payment_details(self):
        payment_details_list = get_user_payment_details('testuser@example.com')
        self.assertIn(self.payment_details, payment_details_list)

    def test_start_charging_session_success(self):
        session = start_charging_session('testuser@example.com', '5678')
        self.assertEqual(session.user, self.user)
        self.assertEqual(session.charger_id, '5678')
        self.assertIsNotNone(session.start_date)
        self.assertIsNotNone(session.start_time)

    def test_start_charging_session_charger_in_use(self):
        with self.assertRaises(Exception):
            start_charging_session('testuser@example.com', '44185953')


    def test_end_charging_session_success(self):
        payment = end_charging_session('testuser@example.com', '44185953', self.payment_details.id)
        self.assertEqual(payment.user, self.user)
        self.assertEqual(payment.payment_details, self.payment_details)
        self.assertEqual(payment.charger_id, 44185953)
        self.assertEqual(payment.charger_name, 'EdR La Creueta')
        self.assertEqual(payment.session, self.charging_session)
        self.assertGreater(payment.duration, 0)
        self.assertGreater(payment.amount, 0)


    def test_end_charging_session_charger_not_found(self):
        with self.assertRaises(Exception):
            end_charging_session('testuser@example.com', '234', self.payment_details.id)

    def test_get_user_payments(self):
        payment = Payment.objects.create(
            user=self.user,
            payment_details=self.payment_details,
            charger_id='44185953',
            charger_name='Test Charger',
            session=self.charging_session,
            duration=60,
            amount=30
        )
        payments = get_user_payments('testuser@example.com')
        self.assertIn(payment, payments)


    def test_get_charger_current_session(self):
        current_session_info = get_charger_current_session('44185953')
        self.assertEqual(current_session_info['id'], self.charging_session.id)
        self.assertGreaterEqual(current_session_info['duration'], 0)
        self.assertGreaterEqual(current_session_info['amount'], 0)
