from django.shortcuts import render
from django.template import loader

def PIOInfomiz(request): #Default homepage for PIOInfomiz app
    return render(request, 'default.html')

