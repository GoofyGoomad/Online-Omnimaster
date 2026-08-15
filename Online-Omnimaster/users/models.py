from django.db import models
from django.contrib.auth.models import User

# The components of the user's profile
class UserProfile(models.Model):
    username = models.CharField(max_length = 30, unique = True)
    profile_picture = models.ImageField(upload_to = '', default = "default_profile_picture.png")
    current_title = models.IntegerField(default = 0)
    current_theme = models.CharField(max_length = 20, default = "None")
    current_nname = models.IntegerField(default = 0)
    
    def __str__(self): #Don't really know what this does, but I read that it shows the object's place in memory
        return self.username

# For the user's bytecoins
class BytecoinsUserList(models.Model):
    username = models.CharField(max_length=30, unique=True)
    bytecoins = models.IntegerField(default = 0)

# For the quests that the user has completed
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

# Used for the bytecoin shop
class ShopItemsForUsers(models.Model):
    username = models.CharField(max_length=30, unique=True)
    prestige_medals = models.IntegerField(default = 0)
    
    """
    Title ID Guide
    1 - "I love Online Omnimaster!"
    2 - "I make sure I am safe online."
    3 - "Why did the terminal popup?"
    4 - "Am I safe?"
    5 - "How do I make an email?"
    6 - "I use Arch btw."
    7 - "I do Pro Gamer moves."
    8 - "I do not get hacked, I am the hacker."
    9 - "I earned this title. My 1000 used bytecoins says so."
    10 - "Why did I waste my bytecoins on this title?"
    """
    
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
    
    """
    Colour themes for the user's profile
    1 - wheat
    2 - green
    3 - darkblue
    4 - chocolate
    5 - pink
    6 - gold
    7 - hacker
    """
    
    darkblue_theme = models.BooleanField(default=False)
    gold_theme = models.BooleanField(default=False)
    green_theme = models.BooleanField(default=False)
    hotpink_theme = models.BooleanField(default=False)
    chocolate_theme = models.BooleanField(default=False)
    hacker_theme = models.BooleanField(default=False) #Actually DarkGreen theme
    wheat_theme = models.BooleanField(default=False)
    
    """
    Nickname ID Guide
    1 - "Supporter"
    2 - "Noob"
    3 - "Gamer"
    4 - "Hacker"
    5 - "Emperor"
    6 - "Programmer"
    7 - "Linux User"
    8 - "The Greatest"
    9 - "Unicorn"
    10 - "The Admin"
    """
    
    nname_id1 = models.BooleanField(default=False)
    nname_id2 = models.BooleanField(default=False)
    nname_id3 = models.BooleanField(default=False)
    nname_id4 = models.BooleanField(default=False)
    nname_id5 = models.BooleanField(default=False)
    nname_id6 = models.BooleanField(default=False)
    nname_id7 = models.BooleanField(default=False)
    nname_id8 = models.BooleanField(default=False)
    nname_id9 = models.BooleanField(default=False)
    nname_id10 = models.BooleanField(default=False)