from django.contrib.auth.models import User
from users.models import *
from django.http import JsonResponse

"""
ONLY USED FOR GLOBAL VIEWS
"""

# Grabs basic information used to correctly render most of the webpages
def basic_view(username_verification):
    # Grab data from database
    try:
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
    except:
        print("The admin has arrived...")
        index = {}
        bytecoins = 9999
        username = "admin"
        profile_picture = "/static/default_profile_picture.png"
        
        return index, bytecoins, username, profile_picture

def earn_bytecoins(request):
    if request.method == 'POST':
        add_bytecoins = int(request.POST.get('added_bytecoins'))
        
        username_verification = request.user.username
        
        user = BytecoinsUserList.objects.get(username=username_verification)

        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins

        
        fake_bytecoins = str(bytecoins)
        fake_bytecoins = int(fake_bytecoins)
        fake_bytecoins += add_bytecoins
        fake_bytecoins = str(fake_bytecoins)
        bytecoinslist.bytecoins = fake_bytecoins
        bytecoinslist.save()
        
        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins
        
        return JsonResponse({'bytecoins': bytecoins})

def claim_bytecoins(request):
    if request.method == 'POST':
        username_verification = request.user.username
        model_id = str(request.POST.get('model_id'))
        print(model_id)
        
        achievements = QuestsCompleted.objects.get(username=username_verification)
        print(str(achievements))
        
        setattr(achievements, model_id, True)
        achievements.save()
        
        message = f"{model_id} Completed!"
        if str(getattr(achievements, model_id)) == "True":
            already_achieved = "yes"
        else:
            already_achieved = "no"
        
        return JsonResponse({'message': message, 'already_achieved': already_achieved})

def check_achievement_status(request):
    if request.method == 'POST':
        achievement = str(request.POST.get('achievement'))
        quests_completed = QuestsCompleted.objects.get(username=request.user.username)
        status = str(getattr(quests_completed, achievement))
        print(achievement)
        print(status)
        return JsonResponse({'status': status})