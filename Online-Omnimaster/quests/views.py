from django.shortcuts import render
from users.models import *
from django.forms.models import model_to_dict

def quests_main(request):
    username_verification = request.user.username
    
    quests_completed = model_to_dict(QuestsCompleted.objects.get(username=username_verification))
    safe_quests_completed = {}
    safe_quests_completed.clear()
    
    for key, value in quests_completed.items():
        if str(value) == "True" or str(value) == "False":
            print(key, value)
            safe_quests_completed[key] = str(value)
    
    quests = [
        "Read the information in the Protecting Your Personal Information Online Infomiz",
        "Get over 80% in the Protecting Your Personal Information Online Infomiz",
        "Read the information in the Fake or Real Messages Game",
        "Get over 80% in the Fake or Real Messages Game",
        "Read the information in the Go or No Game",
        "Get over 80% in the Go or No Game",
        "Read the information in the Digital Footprint and Reputation Infomiz",
        "Get over 80% in the Digital Footprint and Reputation Infomiz",
        "Make a password that takes 20 or more seconds to crack",
        "Get over 80% in the Online Terms Quiz",
        "Read the Perfect Tools for Privacy",
        "Read the 'Threat of Artificial Intelligence' section",
    ]
    
    print(safe_quests_completed)
    return render(request, "quests_main.html", {"quests": quests, "quests_completed": safe_quests_completed})