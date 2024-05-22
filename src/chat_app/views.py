# views.py
from django.http import JsonResponse
from django.views import View
from .services import create_chat, create_message
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json

@method_decorator(csrf_exempt, name='dispatch')
class ChatCreateView(View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            user_id = data.get('user_id')
            if not user_id:
                return JsonResponse({'error': 'User ID is required'}, status=400)
            chat = create_chat(user_id)
            return JsonResponse({'id': chat.id, 'user_id': chat.user.id, 'created_at': chat.created_at}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class MessageCreateView(View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            chat_id = data.get('chat_id')
            user_id = data.get('user_id')
            author_type = data.get('author_type')
            text = data.get('text')
            if not (chat_id and user_id and author_type and text):
                return JsonResponse({'error': 'All fields are required'}, status=400)
            message = create_message(chat_id, user_id, author_type, text)
            return JsonResponse({
                'id': message.id,
                'chat_id': message.chat.id,
                'user_id': message.user.id,
                'author_type': message.author_type,
                'text': message.text,
                'created_at': message.created_at
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
