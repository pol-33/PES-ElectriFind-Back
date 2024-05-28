# views.py
from django.http import JsonResponse
import requests
from rest_framework.views import APIView
from .services import create_chat, create_message
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.core.exceptions import PermissionDenied
import json

from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import Chat, Message

def serialize_message(message):
    return {
        'id': message.id,
        'chat_id': message.chat.id,
        'user_id': message.user.id,
        'author_type': message.author_type,
        'text': message.text,
        'created_at': message.created_at.isoformat(),
    }

def serialize_chat(chat):
    return {
        'id': chat.id,
        'name': chat.name,
        'user_email': chat.user.email,
        'created_at': chat.created_at.isoformat(),
        'messages': [serialize_message(message) for message in chat.messages.all()]
    }

class ChatCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user_email = request.user.email
            name = request.data.get('name')

            chat = create_chat(user_email, name)
            return JsonResponse(serialize_chat(chat), status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
        
class ChatUpdateNameView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request, chat_id):
        try:
            user = request.user
            data = json.loads(request.body)
            name = data.get('name')
            if not name or name == '':
                return JsonResponse({'error': 'Name field is required'}, status=400)
            
            chat = Chat.objects.get(id=chat_id)
            if chat.user != user:
                raise PermissionDenied("You are not allowed to update this chat")
            chat.name = name
            chat.save()
            return JsonResponse(serialize_chat(chat), status=200)
        except PermissionDenied as e:
            return JsonResponse({'error': str(e)}, status=403)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

class ChatDeleteView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request, chat_id):
        try:
            user = request.user
            chat = Chat.objects.get(id=chat_id)
            if chat.user != user:
                raise PermissionDenied("You are not allowed to delete this chat")
            chat.delete()
            return JsonResponse({'message': 'Chat deleted successfully'}, status=204)
        except PermissionDenied as e:
            return JsonResponse({'error': str(e)}, status=403)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
        
class MessageCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request, chat_id):
        try:
            user = request.user
            data = json.loads(request.body)
            author_type = data.get('author_type')
            text = data.get('text')
            if not (chat_id and author_type and text):
                return JsonResponse({'error': 'All fields are required'}, status=400)
            
            # Fetch the chat instance
            chat = Chat.objects.get(id=chat_id)

            # Check if the message sender is the chat user
            if chat.user != user:
                raise PermissionDenied("You are not allowed to send messages in this chat")
            print(chat_id)
            message = create_message(chat_id, user.email, author_type, text)
            return JsonResponse(serialize_message(message), status=201)
        except PermissionDenied as e:
            return JsonResponse({'error': str(e)}, status=403)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

class AllChatsView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user = request.user
            chats = Chat.objects.filter(user=user)
            return JsonResponse({'chats': [serialize_chat(chat) for chat in chats]}, status=200)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
        
class GetLLMResponseView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        try:
            data = json.loads(request.body)
            text = data.get('text')
            chat_id = data.get('chat_id')

            if not text or text == '':
                return JsonResponse({'error': 'Text field is required'}, status=400)
            
            if not chat_id or chat_id == '':
                return JsonResponse({'error': 'Chat ID field is required'}, status=400)

            if chat_id != '-1':
                # Retrieve the chat instance by chat_id
                chat = Chat.objects.get(id=chat_id)
                previous_context = chat.context
            else:
                # Retrieve the previous context from the session
                previous_context = request.session.get('chat_context', [])

            url = 'http://ollama:11434/api/generate/'  # Adjust the URL
            headers = {'Content-Type': 'application/json'}
            data = {
                'model': 'electrifind-trini-phi3',
                'prompt': text,
                'context': previous_context,
                'stream': False,
            }

            response = requests.post(url, headers=headers, data=json.dumps(data))
            print(response.json())
            if response.status_code == 200:
                ollama_response = response.json()
                generated_response = ollama_response.get('response')
                new_context = ollama_response.get('context')

                if chat_id != '-1':
                    # Update the chat instance with the new context
                    chat.context = new_context
                    chat.save()
                else:
                    # Update the session with the new context
                    request.session['chat_context'] = new_context

                return JsonResponse({'response': generated_response}, status=200)
            else:
                return JsonResponse({'error': 'Error communicating with Ollama Docker container'}, status=response.status_code)

        except requests.RequestException as e:
            return JsonResponse({'error': str(e)}, status=500)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
