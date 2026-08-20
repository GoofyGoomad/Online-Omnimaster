from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.goorno_home, name = "goorno_home"),
]