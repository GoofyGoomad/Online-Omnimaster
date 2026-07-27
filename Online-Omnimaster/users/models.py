from django.db import models
from django.contrib.auth.models import User

class BytecoinsUserList(models.Model):
    username = models.CharField(max_length=30)
    bytecoins = models.IntegerField(max_length=30)
