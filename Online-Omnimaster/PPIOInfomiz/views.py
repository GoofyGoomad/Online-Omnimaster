from django.shortcuts import render
from django.template import loader

def PPIOInfomiz(request): #Function that makes the pioinfomiz_home.html a render 
    return render(request, 'ppioinfomiz_home.html')

