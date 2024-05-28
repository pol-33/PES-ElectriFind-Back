from turtle import goto
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from src.users.models import UserData
from src.shop.models import Fotos
from src.users.serializers import UserSerializer
from src.users.services import change_password, edit_profile, delete_user, generate_recuperate_code, forgot_password
from src.config.points_config import POINTS_CONFIG

class RegisterUserAPIView(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_200_OK)

class UserInfoAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        email = request.user
        user = UserData.objects.get(email=email)
        serializer = UserSerializer(user)
        return Response(
            serializer.data,
            status=status.HTTP_200_OK)

class DeleteUserAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        email = request.user
        try:
            delete_user(email)
            return Response(
                {"message": "User deleted successfully"},
                status=status.HTTP_200_OK
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

class ChangePasswordAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        email = request.user
        try:
            a = change_password(email, request.data.get('password'), request.data.get('newPassword'))
            if a:
                return Response(status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({'Contrassenya incorrecta'}, status=status.HTTP_400_BAD_REQUEST)
                            
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class ChangeProfilePhotoAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        try:
            # Suponiendo que foto_id es el ID de la nueva foto en la base de datos
            # Si foto_id es un identificador directo (por ejemplo, nombre de archivo), puedes ajustarlo en consecuencia.
            foto_id = int(request.data.get('foto_id'))
            new_photo = get_object_or_404(Fotos, id=foto_id)
            user.foto = new_photo.name
            user.save()

            return Response({'message': 'Foto de perfil actualizada con éxito'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class EditProfileAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        email = request.user
        print
        try:
            
            nom = request.data.get('name')
            print("hola")
            print(nom)
            if nom:  # Verifica si nom no está vacío
                if edit_profile(email, nom):
                    #return True
                    return Response(status=status.HTTP_204_NO_CONTENT)
                else:
                
                    return Response({'Camp de nom buit': 'Error en la edición del perfil'}, status=status.HTTP_400_BAD_REQUEST)
            else:
                
                return Response({'error': 'El campo de nombre está vacío'}, status=status.HTTP_400_BAD_REQUEST)
                                      
        except Exception as e:
            
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class UpdatePointsUserAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request):

        email = request.data.get('email')
        action = request.data.get('action')

        if action not in POINTS_CONFIG:
            return Response({'message': 'Acción no válida'}, status=status.HTTP_400_BAD_REQUEST)

        points_winned = POINTS_CONFIG[action]

        try:
            user = UserData.objects.get(email=email)
            user.update_points(user.punts + points_winned)
            return Response({'message': 'User points updated'}, status=status.HTTP_200_OK)

        except UserData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class GenerateRecuperationCode(APIView):
    def post(self, request):
        try:
            email = request.data.get('email')
            user = UserData.objects.get(email=email)
            generate_recuperate_code(user)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except UserData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class UpdatePointsUserAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request):

        email = request.data.get('email')
        action = request.data.get('action')

        if action not in POINTS_CONFIG:
            return Response({'message': 'Acción no válida'}, status=status.HTTP_400_BAD_REQUEST)

        points_winned = POINTS_CONFIG[action]

        try:
            user = UserData.objects.get(email=email)
            user.update_points(user.punts + points_winned)
            return Response({'message': 'User points updated'}, status=status.HTTP_200_OK)

        except UserData.DoesNotExist as e:
            return Response({'message': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class ChangeForgottenPassword(APIView):
    def post(self, request):
        try:
            a = forgot_password(request.data.get('email'), request.data.get('code'), request.data.get('new'))
            if a:
                return Response(status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({'Incorrect Code'}, status=status.HTTP_400_BAD_REQUEST)
                            
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)