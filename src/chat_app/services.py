# services.py
from .models import Chat, Message
from src.users.models import UserData

def create_chat(user_email):
    user = UserData.objects.get(email=user_email)
    chat = Chat.objects.create(user=user)
    print("holaaa" + user.email)
    return chat

def create_message(chat_id, user_id, author_type, text):
    chat = Chat.objects.get(id=chat_id)
    user = UserData.objects.get(id=user_id)
    message = Message.objects.create(chat=chat, user=user, author_type=author_type, text=text)
    return message
