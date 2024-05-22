# services.py
from .models import Chat, Message
from src.users.models import UserData

def create_chat(user_email, name):
    user = UserData.objects.get(email=user_email)
    chat = Chat.objects.create(user=user, name=name)
    return chat

def delete_chat(chat_id):
    chat = Chat.objects.get(id=chat_id)
    chat.delete()
    return

def create_message(chat_id, user_email, author_type, text):
    chat = Chat.objects.get(id=chat_id)
    user = UserData.objects.get(email=user_email)
    message = Message.objects.create(chat=chat, user=user, author_type=author_type, text=text)
    return message
