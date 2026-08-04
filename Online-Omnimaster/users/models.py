from django.db import models
from django.contrib.auth.models import User

class BytecoinsUserList(models.Model):
    username = models.CharField(max_length=30, unique=True)
    bytecoins = models.IntegerField()

class QuestsCompleted(models.Model):
    username = models.CharField(max_length=30, unique=True)
    """
    Completed activities
    """
    ppioinfomiz_read = models.BooleanField(default=False)
    ppioinfomiz = models.BooleanField(default=False)
    fake_or_real = models.BooleanField(default=False)
    password_cracker = models.BooleanField(default=False)
    cyber_stats_read = models.BooleanField(default=False)
    recommended_tools_read = models.BooleanField(default=False)
    click_or_trick = models.BooleanField(default=False)
    go_or_no = models.BooleanField(default=False)