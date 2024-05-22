# urls.py
from django.urls import path
from .views import ChatCreateView, MessageCreateView

urlpatterns = [
    path('create_chat/', ChatCreateView.as_view(), name='create_chat'),
    path('message/', MessageCreateView.as_view(), name='create_message'),
]
