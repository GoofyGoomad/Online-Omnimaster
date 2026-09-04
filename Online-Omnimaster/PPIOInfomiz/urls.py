from django.urls import path
from . import views

urlpatterns = [
    path('', views.PPIOInfomiz_home, name = "ppioinfomiz_home"),
    path('quiz/', views.PPIOInfomiz_quiz, name='ppioinfomiz_quiz'),
    path('check-answer/', views.check_answer, name="ppio_check_answer")
]