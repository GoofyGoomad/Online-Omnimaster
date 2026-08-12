from django.shortcuts import render
from users.models import *
from shop.root import *

titles = []
themes = []
nicknames = []


def tcavl(what_to_check, item):
    if what_to_check == True:
        titles.append("Unavailable")
    elif what_to_check == False:
        titles.append(item)

def thcavl(what_to_check, item):
    if what_to_check == True:
        themes.append("Unavailable")
    elif what_to_check == False:
        themes.append(item)

def ncavl(what_to_check, item):
    if what_to_check == True:
        nicknames.append("Unavailable")
    elif what_to_check == False:
        nicknames.append(item)

def shop_main(request):
    if request.user.is_authenticated:
        titles.clear()
        themes.clear()
        
        bytecoins, username_verification, profile_picture = basic_view(request.user.username)
        
        shop_items = ShopItemsForUsers.objects.get(username=username_verification)
        prestige_medals = shop_items.prestige_medals
        
        tcavl(shop_items.title_id1, "I love Online Omnimaster!")
        tcavl(shop_items.title_id2, "I make sure I am safe online.")
        tcavl(shop_items.title_id3, "Why did the terminal popup?")
        tcavl(shop_items.title_id4, "Am I safe?")
        tcavl(shop_items.title_id5, "How do I make an email?")
        tcavl(shop_items.title_id6, "I use Arch btw.")
        tcavl(shop_items.title_id7, "I do Pro Gamer moves.")
        tcavl(shop_items.title_id8, "I don't get hacked, I am the hacker.")
        tcavl(shop_items.title_id9, "I earned this title. My 1000 used bytecoins says so.")
        tcavl(shop_items.title_id10, "Why did I waste my bytecoins on this title?")
        
        thcavl(shop_items.wheat_theme, "Wheat")
        thcavl(shop_items.green_theme, "Green")
        thcavl(shop_items.darkblue_theme, "Dark Blue")
        thcavl(shop_items.chocolate_theme, "Chocolate")
        thcavl(shop_items.hotpink_theme, "Hot Pink")
        thcavl(shop_items.gold_theme, "Gold")
        thcavl(shop_items.hacker_theme, "Hacker")
        
        ncavl(shop_items.nname_id1, )
        
        return render(request, "shop_main.html", {'bytecoins': bytecoins, 'username': username_verification, 'profile_picture': profile_picture, 'prestige_medals': prestige_medals, 'titles': titles, 'themes': themes, 'nicknames': nicknames })
    else:
        return redirect('/login')