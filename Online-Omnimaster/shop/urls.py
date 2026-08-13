from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.shop_main, name='shop_main'),
    path('/purchase', views.shop_purchase, name="shop_purchase")
]
if settings.DEBUG: # Copied from https://www.geeksforgeeks.org/python/python-uploading-images-in-django/, apparently it makes sure the media is there when I am developing
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)