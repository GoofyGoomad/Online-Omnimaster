from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.digifootinfomiz_home, name = "digifootinfomiz_home")
]