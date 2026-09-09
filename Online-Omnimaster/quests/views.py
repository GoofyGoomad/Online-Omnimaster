from django.shortcuts import render
from users.models import *
from django.forms.models import model_to_dict
from base.views import *

def quests_main(request):
    quests_completed = model_to_dict(QuestsCompleted.objects.get(username=request.user.username))
    # Clear array
    safe_quests_completed = {}
    safe_quests_completed.clear()
    
    # Gets status of each quest
    for key, value in quests_completed.items():
        # Safe because it holds strings in the array
        safe_quests_completed[key] = str(value)
    
    # Quests blurb index to display in template
    quests = [
        "Read the information in the Protecting Your Personal Information Online Infomiz",
        "Get 75% or more correct in the Protecting Your Personal Information Online Infomiz",
        "Read the information in the Fake or Real Messages Game",
        "Get over 80% correct in the Fake or Real Messages Game",
        "Read the information in the Go or No Game",
        "Go to the correct website once in the Go or No Game",
        "Read the information in the Digital Footprint and Reputation Infomiz",
        "Get 75% or more correct in the Digital Footprint and Reputation Infomiz",
        "Make a password that takes 20 or more seconds to crack",
        "Get over 80% in the Online Terms Quiz",
        "Read the Perfect Tools for Privacy",
        "Read the 'Threat of Artificial Intelligence' section",
    ]
    
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    index["quests"] = quests
    index["quests_completed"] = safe_quests_completed
    
    return render(request, "quests_main.html", index)