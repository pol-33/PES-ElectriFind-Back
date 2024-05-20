from src.payments.models import UserPaymentDetails
from src.users.models import UserData


def save_user_payment_details(
        user_email: str,
        card_name: str,
        card_number: str,
        expiration_month: int,
        expiration_year: int
) -> UserPaymentDetails:
    user = UserData.objects.get(email=user_email)
    payment_details = UserPaymentDetails(
        user=user,
        card_name=card_name,
        card_number=card_number,
        expiration_month=expiration_month,
        expiration_year=expiration_year
    )
    return payment_details
