from django.db import models
from django.contrib.auth.models import User

class BytecoinsUserList(models.Model):
    username = models.CharField(max_length=30, unique=True)
    bytecoins = models.IntegerField()
