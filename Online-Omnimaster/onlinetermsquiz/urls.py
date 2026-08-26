from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.otq_quiz, name = "otq_quiz"),
]