from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from users.models import *

def basic_view(username_verification):
    username_verification = username_verification
    user = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = user.bytecoins
    username = user.username
    
    user_profile = UserProfile.objects.get(username=username_verification)
    profile_picture = user_profile.profile_picture
    
    return bytecoins, username, profile_picture