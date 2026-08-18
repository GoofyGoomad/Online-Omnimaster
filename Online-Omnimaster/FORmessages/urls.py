from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.FORmessages_home, name = "FORmessages_home"),
    path('game/', views.FORmesages_game, name = "FORmessages_game"),
]