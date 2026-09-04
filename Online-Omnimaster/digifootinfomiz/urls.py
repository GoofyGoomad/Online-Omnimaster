from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.digifootinfomiz_home, name = "digifootinfomiz_home"),
    path('infomiz/', views.digifootinfomiz_infomiz, name = "digifootinfomiz_infomiz"),
    path('check-ans/', views.check_answer, name = "digifoot_check_answer")
]