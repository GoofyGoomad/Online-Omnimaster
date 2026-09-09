from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from base.views import *

@login_required
# View for AI Threat Info Homepage
def aiinfo_home(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    return render(request, "aiinfo_home.html", index)