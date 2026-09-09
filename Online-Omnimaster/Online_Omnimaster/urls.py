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
import base

urlpatterns = [
    path('admin/', admin.site.urls), # Admin url
    
    # Essential urls for global web app logic
    path('', include('home.urls')),
    path('', include('users.urls')),
    path('bytecoin-shop/', include('shop.urls')),
    path('quests/', include("quests.urls")),
    path('ai-assistant', include('aiassistant.urls')),
    
    path('claim-bytecoins', base.views.claim_bytecoins, name = "claim_bytecoins"),
    path('earn-bytecoins', base.views.earn_bytecoins, name = "earn_bytecoins"),
    path('check-achievement-status', base.views.check_achievement_status, name = "check_achievement_status"),
    
    # Game urls
    path('protecting-personal-information-online-infomiz/', include('PPIOInfomiz.urls')),
    path('password-cracker/', include('passwordcracker.urls')),
    path('fake-or-real-messages/', include("FORmessages.urls")),
    path("recommended-tools/", include("goodtools.urls")),
    path("go-or-no-websites/", include("goorno.urls")),
    path('digital-footprint-and-reputation-infomiz/', include("digifootinfomiz.urls")),
    path('ai-threat-information/', include("aiinfo.urls")),
    path("online-terms-quiz/", include("onlinetermsquiz.urls")),
]
