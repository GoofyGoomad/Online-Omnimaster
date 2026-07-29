from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from users.models import BytecoinsUserList
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

def PPIOInfomiz(request): #Function that makes the pioinfomiz_home.html a render 
    username_verification = request.user.username 
    #request.POST.get('username')
    user = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = user.bytecoins
    
    if request.method == 'POST':
        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        
        fake_bytecoins = str(bytecoins)
        fake_bytecoins = int(fake_bytecoins)
        fake_bytecoins += 20
        fake_bytecoins = str(fake_bytecoins)
        bytecoinslist.bytecoins = fake_bytecoins
        bytecoinslist.save()
    return render(request, 'ppioinfomiz_home.html', {'bytecoins': bytecoins})

