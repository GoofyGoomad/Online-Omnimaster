from django.contrib.auth.models import User
from users.models import *
from django.http import JsonResponse

# Grabs basic information used to correctly render most of the webpages
def basic_view(username_verification):
    # Grab data from database
    username_verification = username_verification
    user = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = user.bytecoins
    username = user.username
    user_profile = UserProfile.objects.get(username=username_verification)
    
    # Change this when profile changing is implemented
    profile_picture = user_profile.profile_picture
    profile_picture = "/static/default_profile_picture.png"
    
    index = {'bytecoins': bytecoins, 'username':username, 'profile_picture': profile_picture}
    
    return index, bytecoins, username, profile_picture
def earn_bytecoins(request):
    if request.method == 'POST':
        add_bytecoins = int(request.POST.get('added_bytecoins'))
        
        username_verification = request.user.username
        
        user = BytecoinsUserList.objects.get(username=username_verification)

        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins

        
        fake_bytecoins = str(bytecoins)
        fake_bytecoins = int(fake_bytecoins)
        fake_bytecoins += add_bytecoins
        fake_bytecoins = str(fake_bytecoins)
        bytecoinslist.bytecoins = fake_bytecoins
        bytecoinslist.save()
        
        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins
        
        return JsonResponse({'bytecoins': bytecoins})