from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from users.models import BytecoinsUserList
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from base.views import *

from django.http import JsonResponse

# Default homepage of web app
def homepage(request):
    if request.user.is_authenticated:
        index, bytecoins, username, profile_picture = basic_view(request.user.username)
        
        """
        #Use this to reset bytecoins or if bytecoins breaks for whatever reason
        UsersBytecoins = BytecoinsUserList(username=username_verification, bytecoins=0)
        UsersBytecoins.save()
        """
        
        return render(request, 'homepage.html', index)
    else:
        return redirect("alt_homepage")

# Homepage for people not logged in
def alt_homepage(request):
    return render(request, "alt_homepage.html")

# Used to update bytecoins
def display_bytecoins(request):
        if request.method == 'POST':
            username_verification = request.user.username
            
            bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = bytecoinslist.bytecoins
            
            return JsonResponse({'bytecoins': bytecoins})