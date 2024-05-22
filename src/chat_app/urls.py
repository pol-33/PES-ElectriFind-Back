# urls.py
from django.urls import path
from .views import ChatCreateView, MessageCreateView, AllChatsView, ChatDeleteView

urlpatterns = [
    path('create_chat/', ChatCreateView.as_view(), name='create_chat'),
    path('<str:chat_id>/delete_chat/', ChatDeleteView.as_view(), name='delete_chat'),
    path('<str:chat_id>/create_message/', MessageCreateView.as_view(), name='create_message'),
    path('all_chats/', AllChatsView.as_view(), name='all_chats'),
]
