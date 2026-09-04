from . import views
from django.urls import path, include

urlpatterns = [
    path('', views.chat_view, name = "user_question")
]
