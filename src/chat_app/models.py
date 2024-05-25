from django.db import models
from src.users.models import UserData

class Chat(models.Model):
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    name = models.CharField(max_length=255, blank=True)
    context = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    REQUIRED_FIELDS = ['user', 'name']

    def __str__(self):
        return str(self.id)

class Message(models.Model):
    USER_TYPE_CHOICES = [
        ('user', 'user'),
        ('bot', 'bot'),
    ]

    chat = models.ForeignKey(Chat, related_name='messages', on_delete=models.CASCADE)
    user = models.ForeignKey(UserData, on_delete=models.CASCADE)
    author_type = models.CharField(max_length=4, choices=USER_TYPE_CHOICES)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    REQUIRED_FIELDS = ['chat', 'user', 'author_type', 'text'] 

    def __str__(self):
        return self.text[:50]