from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from users.models import BytecoinsUserList
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from root import *

def homepage(request): #Add homepage.html as a view for the web app
    if request.user.is_authenticated:  
        goodies = basic_view(request)
        
        #username_verification = request.user.username 
        #request.POST.get('username')
        """
        #Use this to reset bytecoins or if bytecoins breaks for whatever reason
        UsersBytecoins = BytecoinsUserList(username=username_verification, bytecoins=0)
        UsersBytecoins.save()
        """
        #user = BytecoinsUserList.objects.get(username=username_verification)
        #bytecoins = user.bytecoins
        return render(request, 'header.html', {'bytecoins': goodies.bytecoins, 'profile_picture': goodies.profile_picture})
    else:
        return redirect('/login')