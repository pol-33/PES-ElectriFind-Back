# urls.py
from django.urls import path
from .views import ChatCreateView, MessageCreateView

urlpatterns = [
    path('create_chat/', ChatCreateView.as_view()),
    path('create_message/', MessageCreateView.as_view()),
]
