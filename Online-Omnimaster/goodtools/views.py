from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from base.views import *

@login_required
def goodtools_home(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    return render (request, "goodtools_home.html", index)
