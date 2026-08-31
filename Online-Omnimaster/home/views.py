from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from users.models import BytecoinsUserList
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from home.root import *
from django.http import JsonResponse

def homepage(request): #Add homepage.html as a view for the web app
    if request.user.is_authenticated:
        userusername = request.user.username
        bytecoins, username, profile_picture = basic_view(userusername)
        
        profile_picture = "/media/default_profile_picture.png"
        #username_verification = request.user.username 
        #request.POST.get('username')
        """
        #Use this to reset bytecoins or if bytecoins breaks for whatever reason
        UsersBytecoins = BytecoinsUserList(username=username_verification, bytecoins=0)
        UsersBytecoins.save()
        """
        #user = BytecoinsUserList.objects.get(username=username_verification)
        #bytecoins = user.bytecoins
        return render(request, 'homepage.html', {'bytecoins': bytecoins, 'profile_picture': profile_picture})
    else:
        return redirect("alt_homepage", permanent=True)

def alt_homepage(request):
    return render(request, "alt_homepage.html")

def display_bytecoins(request):
        if request.method == 'POST':
            username_verification = request.user.username
            
            user = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = user.bytecoins
            print(bytecoins)
            
            return JsonResponse({'bytecoins': bytecoins})