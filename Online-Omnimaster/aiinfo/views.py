from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def aiinfo_home(request):
    return render(request, "aiinfo_home.html")
