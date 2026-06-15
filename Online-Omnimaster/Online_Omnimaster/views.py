from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def homepage(request): #Add homepage.html as a view for the web app
    template = loader.get_template('homepage.html')
    context = {
        "bytecoins": "0",
    }
    return HttpResponse(template.render(context, request))