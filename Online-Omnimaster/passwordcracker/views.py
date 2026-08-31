from django.shortcuts import render
from users.models import BytecoinsUserList
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

@login_required
def passwordcracker_home(request):
    username_verification = request.user.username 
    user = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = user.bytecoins
    username = user.username
    return render(request, 'passwordcracker_home.html', {'bytecoins': bytecoins, 'username': username})
