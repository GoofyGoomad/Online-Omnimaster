from django.contrib.auth.models import User
from django.http import JsonResponse
from users.models import *
from django.shortcuts import render, redirect
from django.http import HttpResponse

"""
ONLY USED FOR GLOBAL VIEWS
"""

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
        
        return JsonResponse({'message': message})