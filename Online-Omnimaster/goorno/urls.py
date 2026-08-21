from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.goorno_home, name = "goorno_home"),
    path('game/', views.goorno_game, name = "goorno_game"),
    path('game/redirect/', views.RedirectionChecker, name = "redirection_checker"),
    path("game/correct/", views.game_correct, name = "goorno_correct"),
    path("game/wrong/", views.game_wrong, name = "goorno_wrong"),
]