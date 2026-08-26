from django.urls import path
from . import views

urlpatterns = [
    path('', views.passwordcracker_home, name = "passwordcracker_home"),
]