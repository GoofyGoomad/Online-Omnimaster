"""
Online_Omnimaster URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.1/topics/http/urls/

Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls), # Admin url
    
    path('', include('home.urls')),
    path('ppioinfomiz/', include('PPIOInfomiz.urls')),
    path('', include('users.urls')),
    path('passwordcracker/', include('passwordcracker.urls')),
    path('shop/', include('shop.urls')),
    path('fakeorrealmessages/', include("FORmessages.urls")),
    path("goodtools/", include("goodtools.urls")),
    path("goorno/", include("goorno.urls")),
    path('digifootinfomiz/', include("digifootinfomiz.urls")),
    path('ai-threat-information/', include("aiinfo.urls")),
]
