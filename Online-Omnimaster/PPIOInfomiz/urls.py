from django.urls import path
from . import views

urlpatterns = [
    path('', views.PPIOInfomiz_home),
    path('quiz', views.PPIOInfomiz_quiz, name='ppioinfomiz_quiz'),
]