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

class ShopItemsForUsers(models.Model):
    username = models.CharField(max_length=30, unique=True)
    prestige_medals = models.IntegerField()
    
    """
    Title ID Guide
    1 - "I love Online Omnimaster!"
    2 - "I make sure I am safe online."
    3 - "I don't get hacked, I am the hacker."
    4 - "I do Pro Gamer moves."
    5 - "I use Arch btw."
    6 - "How do I make an email?"
    7 - "Am I safe?"
    8 - "Why did the terminal popup?"
    9 - "I earned this title. My 1000 used bytecoins says so."
    10 - "Why did I waste my bytecoins on this title?"
    """
    
    current_title = models.IntegerField()
    title_id1 = models.BooleanField(default=False)
    title_id2 = models.BooleanField(default=False)
    title_id3 = models.BooleanField(default=False)
    title_id4 = models.BooleanField(default=False)
    title_id5 = models.BooleanField(default=False)
    title_id6 = models.BooleanField(default=False)
    title_id7 = models.BooleanField(default=False)
    title_id8 = models.BooleanField(default=False)
    title_id9 = models.BooleanField(default=False)
    title_id10 = models.BooleanField(default=False)
    
    