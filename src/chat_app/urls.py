from django.urls import path
from .views import ChatListView, ChatDetailView, MessageCreateView

urlpatterns = [
    path('chats/', ChatListView.as_view()),
    path('chats/<uuid:pk>/', ChatDetailView.as_view()),
    path('chats/<uuid:pk>/messages/', MessageCreateView.as_view()),
]
