#Courtesy of https://www.pythontutorial.net/django-tutorial
from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.sign_in, name='login'),
    path('register/', views.register, name='register')
]