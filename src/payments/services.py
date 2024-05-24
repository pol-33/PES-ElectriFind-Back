
import re
from django.utils import timezone
from rest_framework.exceptions import PermissionDenied

from src.charging_points.services import getChargingPointInfo
from src.payments.models import UserPaymentDetails, ChargingSession, Payment
from src.users.models import UserData


def add_spaces_every_four_chars(s):
    return re.sub(r'(.{4})', r'\1 ', s)


def save_user_payment_details(
        user_email: str,
        card_name: str,
        card_number: str,
        expiration_month: int,
        expiration_year: int,
        cvc: str
) -> UserPaymentDetails:
    user = UserData.objects.get(email=user_email)
    payment_details = UserPaymentDetails(
        user=user,
        card_name=card_name,
        card_number=add_spaces_every_four_chars(card_number),
        expiration_month=expiration_month,
        expiration_year=expiration_year,
        cvc=cvc
    )
    payment_details.save()
    return payment_details


def delete_payment_details(email: str, payment_details_id: int) -> None:
    user = UserData.objects.get(email=email)
    payment_details = UserPaymentDetails.objects.get(id=payment_details_id)
    if payment_details.user != user:
        raise PermissionDenied('You do not have permission to delete this payment details')
    payment_details.delete()


def get_payment_details(user_email: str, payment_details_id: str) -> UserPaymentDetails:
    user = UserData.objects.get(email=user_email)
    payment_details = UserPaymentDetails.objects.get(id=payment_details_id)
    if not payment_details.user == user:
        raise PermissionDenied('You do not have permission to view this payment details')
    return payment_details


def get_user_payment_details(email: str) -> UserPaymentDetails:
    user = UserData.objects.get(email=email)
    payments_details = UserPaymentDetails.objects.filter(user=user)
    return payments_details


def start_charging_session(user_email: str, charging_point_id: str) -> ChargingSession:
    user = UserData.objects.get(email=user_email)

    current_charger_sessions = ChargingSession.objects.filter(charger_id=charging_point_id, end_time=None)
    if current_charger_sessions.count() > 0:
        raise Exception('This charger is already being used')

    charging_session = ChargingSession(
        user=user,
        charger_id=charging_point_id,
        start_time=timezone.now().time(),
        start_date=timezone.now().date()
    )
    charging_session.save()
    return charging_session


def end_charging_session(user_email: str, charging_point_id: str, payment_details_id: str) -> Payment:
    user = UserData.objects.get(email=user_email)

    current_charger_session = ChargingSession.objects.get(charger_id=charging_point_id, end_time=None)
    if current_charger_session.user != user:
        raise PermissionDenied('You do not have permission to end this session')

    payment_details = UserPaymentDetails.objects.get(id=payment_details_id)
    if payment_details.user != user:
        raise Exception('These payments details do not correspond to you')

    charging_point = getChargingPointInfo(charging_point_id)
    if charging_point == "not found":
        raise Exception('Charger not found')

    session_duration = current_charger_session.get_duration(timezone.now().date(), timezone.now().time()).total_seconds()
    amount = (session_duration/60) * charging_point['preu']

    payment = Payment(
        user=user,
        payment_details=payment_details,
        charger_id=charging_point['charging_point_id'],
        charger_name=charging_point['adreca'],
        session=current_charger_session,
        duration=session_duration,
        amount=amount
    )
    payment.save()

    current_charger_session.end_date = timezone.now().date()
    current_charger_session.end_time = timezone.now().time()
    current_charger_session.save()
    
    return payment


def get_user_payments(user_email: str):
    user = UserData.objects.get(email=user_email)
    payments = Payment.objects.filter(user=user)
    return payments


def get_charger_current_session(charger_id: str):
    current_session = ChargingSession.objects.get(charger_id=charger_id, end_time=None)

    charging_point = getChargingPointInfo(charger_id)
    if charging_point == "not found":
        raise Exception('Charger not found')

    session_duration = current_session.get_duration(timezone.now().date(), timezone.now().time()).total_seconds()
    amount = (session_duration/60) * charging_point['preu']
    response = {
        'id': current_session.id,
        'duration': session_duration//60,
        'amount': amount,
    }
    return response