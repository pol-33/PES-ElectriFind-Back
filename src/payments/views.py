from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from src.payments.models import UserPaymentDetails, ChargingSession
from src.payments.serializers import UserPaymentDetailsSerializer, ChargingSessionSerializer, PaymentSerializer
from src.payments.services import save_user_payment_details, get_user_payment_details, get_payment_details, \
    start_charging_session, end_charging_session, get_user_payments, delete_payment_details, get_charger_current_session


class GetAllUserPaymentDetailsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            all_payment_details = get_user_payment_details(user_email)
            serializer = UserPaymentDetailsSerializer(all_payment_details, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class GetUserPaymentDetailsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, payment_details_id):
        try:
            user_email = request.user
            payment_details = get_payment_details(user_email, payment_details_id)
            serializer = UserPaymentDetailsSerializer(payment_details, many=False)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except PermissionDenied as e:
            return Response({'message': str(e)}, status=status.HTTP_403_FORBIDDEN)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class DeleteUserPaymentDetailsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request, payment_details_id):
        try:
            user_email = request.user
            delete_payment_details(user_email, payment_details_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except PermissionDenied as e:
            return Response({'message': str(e)}, status=status.HTTP_403_FORBIDDEN)
        except UserPaymentDetails.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class UploadUserPaymentDetailsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user
            card_name = request.data.get('card_name')
            card_number = request.data.get('card_number')
            expiration_month = request.data.get('expiration_month')
            expiration_year = request.data.get('expiration_year')
            cvc = request.data.get('cvc')
            payment_details = save_user_payment_details(
                user_email,
                card_name,
                card_number,
                expiration_month,
                expiration_year,
                cvc
            )
            serializer = UserPaymentDetailsSerializer(payment_details)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class StartChargingSessionAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request, charging_point_id):
        try:
            user_email = request.user
            charging_session = start_charging_session(user_email, charging_point_id)
            serializer = ChargingSessionSerializer(charging_session)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class EndChargingSessionAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request, charging_point_id):
        try:
            user_email = request.user
            payment_details_id = request.data.get('payment_details_id')
            charging_session = end_charging_session(user_email, charging_point_id, payment_details_id)
            serializer = PaymentSerializer(charging_session)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except UserPaymentDetails.DoesNotExist:
            return Response({'message': 'User payment details not found'}, status=status.HTTP_404_NOT_FOUND)
        except ChargingSession.DoesNotExist:
            return Response({'message': 'Charging session does not exist'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class UserPaymentsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_email = request.user
            payments = get_user_payments(user_email)
            serializer = PaymentSerializer(payments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)



class GetChargerCurrentSessionAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, charging_point_id):
        try:
            response = get_charger_current_session(charging_point_id)
            return Response(response, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
