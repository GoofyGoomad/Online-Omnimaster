from django.shortcuts import render
from users.models import *
from shop.root import *
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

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

@login_required
def shop_main(request):
    if request.user.is_authenticated:
        titles.clear()
        themes.clear()
        nicknames.clear()
        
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
        tcavl(shop_items.title_id8, "I do not get hacked, I am the hacker.")
        tcavl(shop_items.title_id9, "I earned this title. My 1000 used bytecoins says so.")
        tcavl(shop_items.title_id10, "Why did I waste my bytecoins on this title?")
        
        thcavl(shop_items.theme_id1, "Wheat")
        thcavl(shop_items.theme_id2, "Green")
        thcavl(shop_items.theme_id3, "Dark Blue")
        thcavl(shop_items.theme_id4, "Chocolate")
        thcavl(shop_items.theme_id5, "Hot Pink")
        thcavl(shop_items.theme_id6, "Gold")
        thcavl(shop_items.theme_id7, "Hacker")
        
        ncavl(shop_items.nickname_id1, "Supporter")
        ncavl(shop_items.nickname_id2, "Noob")
        ncavl(shop_items.nickname_id3, "Gamer")
        ncavl(shop_items.nickname_id4, "Hacker")
        ncavl(shop_items.nickname_id5, "Emperor")
        ncavl(shop_items.nickname_id6, "Programmer")
        ncavl(shop_items.nickname_id7, "Linux User")
        ncavl(shop_items.nickname_id8, "The Greatest")
        ncavl(shop_items.nickname_id9, "Unicorn")
        ncavl(shop_items.nickname_id10, "The Admin")
        
        return render(request, "shop_main.html", {'bytecoins': bytecoins, 'username': username_verification, 'profile_picture': profile_picture, 'prestige_medals': prestige_medals, 'titles': titles, 'themes': themes, 'nicknames': nicknames })
    else:
        return redirect('/login')

def finalise_purchase(username_verification, category, theid):
    theuser = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = theuser.bytecoins
    
    shop_items = ShopItemsForUsers.objects.get(username=username_verification)
    
    if category == "prestige_medals":
        shop_items.prestige_medals += 1
        shop_items.save()
    else:
        place_in_model = category + "_id" + theid

        setattr(shop_items, place_in_model, True)
        shop_items.save() #Comment out this line to deactivate permanent purchases

def shop_purchase(request):
    if request.method == 'POST':
        username_verification = request.user.username
        
        theuser = BytecoinsUserList.objects.get(username=username_verification)
        
        category = request.POST.get('category')
        theid = str(request.POST.get('id'))
        name = request.POST.get('name')
        cost = int(request.POST.get('cost'))
        
        print(theid)
        
        bytecoins = theuser.bytecoins
        
        shop_items = ShopItemsForUsers.objects.get(username=username_verification)
            
        prestige_medals = shop_items.prestige_medals
        
        if bytecoins >= cost:
            bytecoins -= cost
            theuser.bytecoins = bytecoins
            theuser.save()
            message = "Purchase successful!"
            
            theuser = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = theuser.bytecoins
            
            finalise_purchase(username_verification, category, theid)
            
            
            
            if category == "prestige_medals":
                no_cat = True
            else:
                no_cat = False
        else:
            message = "Sorry, not enough bytecoins."
            
            if category == "prestige_medals":
                no_cat = True
            else:
                no_cat = False
        
        return JsonResponse({'bytecoins': bytecoins, 'no_cat': no_cat, 'prestige_medals': prestige_medals, 'id': theid, 'message': message})