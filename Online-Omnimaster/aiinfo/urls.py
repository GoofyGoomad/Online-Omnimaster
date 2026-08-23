from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.aiinfo_home, name = "aiinfo_home"),
]