from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def homepage(request): #Add homepage.html as a view for the web app
    bytecoins = "0"
    return render(request, 'homepage.html', {'bytecoins': bytecoins})