# urls.py
from django.urls import path
from .views import ChatCreateView, MessageCreateView, AllChatsView, ChatDeleteView, GetLLMResponseView, ChatUpdateNameView

urlpatterns = [
    path('create_chat/', ChatCreateView.as_view(), name='create_chat'),
    path('<str:chat_id>/update_chat_name/', ChatUpdateNameView.as_view(), name='update_chat_name'),
    path('<str:chat_id>/delete_chat/', ChatDeleteView.as_view(), name='delete_chat'),
    path('<str:chat_id>/create_message/', MessageCreateView.as_view(), name='create_message'),
    path('all_chats/', AllChatsView.as_view(), name='all_chats'),
    path('get_llm_response/', GetLLMResponseView.as_view(), name='get_llm_response'),
]
