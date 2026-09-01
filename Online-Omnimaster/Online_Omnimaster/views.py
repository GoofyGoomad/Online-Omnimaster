from django.contrib.auth.models import User
from django.http import JsonResponse
from users.models import *
from django.shortcuts import render, redirect
from django.http import HttpResponse

"""
ONLY USED FOR GLOBAL VIEWS
"""

def claim_bytecoins(request):
    print("this ran")
    
    if request.method == 'POST':
        add_bytecoins = int(request.POST.get('added_bytecoins'))
        
        username_verification = request.user.username
        model_id = str(request.POST.get('model_id'))
        print(model_id)
        
        achievements = QuestsCompleted.objects.get(username=username_verification)
        print(str(achievements))
        
        setattr(achievements, model_id, True)
        achievements.save()
        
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