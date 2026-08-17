from django.db import models

class Message(models.Model):
    sender = models.CharField(max_length = 100)
    message = models.CharField(max_length = 100)
    answer = models.BooleanField()
    explanation = models.CharField(max_length = 100)
