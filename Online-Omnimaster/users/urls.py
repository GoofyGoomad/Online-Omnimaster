#Courtesy of https://www.pythontutorial.net/django-tutorial
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.sign_in, name='login'),
    path('profile/<str:username>/', views.my_profile, name = 'my_profile'),
    path('profile/edit/', views.edit_profile, name = 'edit_profile'),
    path('profile/change/', views.equip_item, name = "equip_item")
]


if settings.DEBUG: # Copied from https://www.geeksforgeeks.org/python/python-uploading-images-in-django/, apparently it makes sure the media is there when I am developing
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)