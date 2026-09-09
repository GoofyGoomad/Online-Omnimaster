from django.contrib.auth.models import User
from users.models import *
from django.http import JsonResponse
from random import shuffle

"""
Global views for most of the python apps
"""

# Grabs basic information used to correctly render most of the webpages
def basic_view(username_verification):
    # Try to get external data of user e.g. items they have, how many bytecoins they have, etc
    try:
        # Grab data from database
        username_verification = username_verification
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins
        username = user.username
        user_profile = UserProfile.objects.get(username=username_verification)
        
        # Change this when profile changing is implemented
        profile_picture = user_profile.profile_picture
        profile_picture = "/static/default_profile_picture.png"
    
        index = {'bytecoins': bytecoins, 'username':username, 'profile_picture': profile_picture}
        
        return index, bytecoins, username, profile_picture
    # If they don't have any external data they are obviously the admin since they must be logged in
    except:
        print("The admin has arrived...")
        index = {}
        bytecoins = 9999
        username = "admin"
        profile_picture = "/static/default_profile_picture.png"
        
        return index, bytecoins, username, profile_picture

# Function to reward user with bytecoins
def earn_bytecoins(request):
    if request.method == 'POST':
        # Get how many bytecoins will be added from javascript ajax request
        add_bytecoins = int(request.POST.get('added_bytecoins'))
        
        # Get current user's username
        username_verification = request.user.username
        
        # Get user's bytecoin amount
        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = bytecoinslist.bytecoins
        
        # Add bytecoins that will be earned
        fake_bytecoins = str(bytecoins)
        fake_bytecoins = int(fake_bytecoins)
        fake_bytecoins += add_bytecoins
        fake_bytecoins = str(fake_bytecoins)
        bytecoinslist.bytecoins = fake_bytecoins
        bytecoinslist.save()
        
        # Get user's new bytecoin amount
        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = bytecoinslist.bytecoins
        
        return JsonResponse({'bytecoins': bytecoins})

# Function mainly used to reward user for achievements
def claim_bytecoins(request):
    if request.method == 'POST':
        # Get user's username
        username_verification = request.user.username
        # Get the achievement that will be completed
        achievement = str(request.POST.get('achievement'))
        # Get user's achievements
        achievements = QuestsCompleted.objects.get(username=username_verification)
        # Since achievements is an object, setattr can set the property of an attribute
        # Complete achievement
        if str(getattr(achievements, achievement)) == "False":
            setattr(achievements, achievement, True)
            # Make the change to the model
            achievements.save()
            message = f"{achievement} Completed!"
        message = "Ignore; You already completed this achievement"
        
        return JsonResponse({'message': message})

# Checks whether achievement is  already completed
def check_achievement_status(request):
    if request.method == 'POST':
        # Get achievement that will be checked from ajax request
        achievement = str(request.POST.get('achievement'))
        # Get user's quests
        quests = QuestsCompleted.objects.get(username=request.user.username)
        # Get the status of the achievement
        status = str(getattr(quests, achievement))
        
        return JsonResponse({'status': status})

# Array scrambler function
def do_scramble(thing):
    # Make sure it is a list
    thing = list(thing)
    # Use shuffle method from random library
    shuffle(thing)
    # Return it back for assignment
    return thing