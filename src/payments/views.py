from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.payments.serializers import UserPaymentDetailsSerializer
from src.payments.services import save_user_payment_details


class UploadUserPaymentDetailsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user
            card_name = request.data['card_name']
            card_number = request.data['card_number']
            expiration_month = request.data['expiration_month']
            expiration_year = request.data['expiration_year']
            payment_details = save_user_payment_details(
                user_email,
                card_name,
                card_number,
                expiration_month,
                expiration_year
            )
            serializer = UserPaymentDetailsSerializer(payment_details)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
