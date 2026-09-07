from django.shortcuts import render
from users.models import BytecoinsUserList
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from base.views import *

@login_required
def passwordcracker_home(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    return render(request, 'passwordcracker_home.html', index)
