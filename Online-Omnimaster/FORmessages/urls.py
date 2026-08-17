from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.FORmessages_home, name = "FORmessages_home")
]