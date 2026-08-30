from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.otq_home, name = "otq_home"),
    path('quiz/', views.otq_quiz, name = "otq_quiz"),
    path('check-otq-answer/', views.check_otq_answer, name = "check_otq_answer"),
]