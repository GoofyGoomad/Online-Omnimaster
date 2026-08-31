from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from users.models import BytecoinsUserList
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

@login_required
def PPIOInfomiz_home(request):
    username_verification = request.user.username 
    #request.POST.get('username')
    user = BytecoinsUserList.objects.get(username=username_verification)
    username = user.username
    bytecoins = user.bytecoins
    return render(request, 'ppioinfomiz_home.html', {'bytecoins': bytecoins, 'username': username})

@login_required
def PPIOInfomiz_quiz(request):
    username_verification = request.user.username 
    #request.POST.get('username')
    user = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = user.bytecoins
    username = user.username
    return render(request, 'ppioinfomiz_quiz.html', {'bytecoins': bytecoins, 'username': username})

def earn_bytecoins(request):
    if request.method == 'POST':
        add_bytecoins = int(request.POST.get('added_bytecoins'))
        
        username_verification = request.user.username
        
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