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
    
    print(safe_quests_completed)
    return render(request, "quests_main.html", {"quests_completed": safe_quests_completed})