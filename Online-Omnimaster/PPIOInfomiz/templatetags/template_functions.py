"""
Thanks to GeeksForGeeks again - https://www.geeksforgeeks.org/python/how-to-create-custom-template-tags-in-django/ 
"""
from django.db.models import F
from django import template

register = template.Library()

from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from users.models import BytecoinsUserList
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

@register.simple_tag
def earn_bytecoins(bytecoins_added, username_verification):
        user = BytecoinsUserList.objects.get(username="test")
        #fake_bytecoins = user.bytecoins
        
        #user.bytecoins = user.update(F('bytecoins'))
        #user.save(bytecoins=F(fake_bytecoins) + F(bytecoins_added))
        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        
        #request.POST.get('username')
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins

        
        fake_bytecoins = str(bytecoins)
        fake_bytecoins = int(fake_bytecoins)
        fake_bytecoins += 20
        fake_bytecoins = str(fake_bytecoins)
        bytecoinslist.bytecoins = fake_bytecoins
        bytecoinslist.save()
        return