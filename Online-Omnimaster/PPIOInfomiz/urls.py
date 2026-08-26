from django.urls import path
from . import views

urlpatterns = [
    path('', views.PPIOInfomiz_home, name = "ppioinfomiz_home"),
    path('quiz/', views.PPIOInfomiz_quiz, name='ppioinfomiz_quiz'),
    path('earn_bytecoins/', views.earn_bytecoins, name="earn_bytecoins")
]