from django.db import models

class Conversation(models.Model):
    question = models.TextField()
    answer = models.TextField()