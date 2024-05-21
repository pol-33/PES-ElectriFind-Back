from requests import Response
from rest_framework import generics
from .models import Chat, Message
from .serializers import ChatSerializer, MessageSerializer
from .services import create_chat, send_message

class ChatListView(generics.ListCreateAPIView):
    queryset = Chat.objects.all()
    serializer_class = ChatSerializer

    def perform_create(self, serializer):
        chat = create_chat()
        serializer = ChatSerializer(chat)
        return Response(serializer.data)

class ChatDetailView(generics.RetrieveAPIView):
    queryset = Chat.objects.all()
    serializer_class = ChatSerializer

class MessageCreateView(generics.CreateAPIView):
    serializer_class = MessageSerializer

    def perform_create(self, serializer):
        chat = Chat.objects.get(id=self.kwargs['pk'])
        author = self.request.user
        text = serializer.validated_data['text']
        send_message(chat, author, text)
