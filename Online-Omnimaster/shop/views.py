from django.shortcuts import render
from users.models import *
from shop.root import *

def shop_main(request):
    bytecoins, username_verification, profile_picture = basic_view(request.user.username)
    
    shop_items = ShopItemsForUsers.objects.get(username=username_verification)
    prestige_medals = shop_items.prestige_medals
    
    low_titles = ["I love Online Omnimaster!", "I make sure I am safe online.", "Why did the terminal popup?", "Am I safe?", "How do I make an email?", "I use Arch btw.", "I do Pro Gamer moves.", "I don't get hacked, I am the hacker.", "I earned this title. My 1000 used bytecoins says so.", "Why did I waste my bytecoins on this title?"]
    mid_titles = []
    high_titles = []
    
    themes = [1, 2, 3, 4, 5, 6, 7]
    nicknames = ["Hacker", "The Admin", "Gamer", "Supporter", "Emperor", "Programmer", "Linux User", "Noob", "Unicorn", "The Greatest"]

    return render(request, "shop_main.html", {'bytecoins': bytecoins, 'username': username_verification, 'profile_picture': profile_picture, 'prestige_medals': prestige_medals, 'titles': low_titles, 'themes': themes, 'nicknames': nicknames })