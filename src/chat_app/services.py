from .models import Chat, Message
from django.contrib.auth.models import User

def create_chat():
    chat = Chat.objects.create()
    return chat

def get_chat(chat_id):
    return Chat.objects.get(id=chat_id)

def send_message(chat, author, text):
    message = Message.objects.create(chat=chat, author=author, text=text)
    return message
