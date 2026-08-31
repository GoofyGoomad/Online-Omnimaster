from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def goodtools_home(request):
    return render (request, "goodtools_home.html")
