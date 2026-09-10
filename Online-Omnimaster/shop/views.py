from django.shortcuts import render
from users.models import *
from shop.root import *
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from base.views import *

titles = []
themes = []
nicknames = []

# Checks if title is available or not
def tcavl(what_to_check, item):
    if what_to_check == True:
        titles.append("Unavailable")
    elif what_to_check == False:
        titles.append(item)
# Checks if theme is available or not
def thcavl(what_to_check, item):
    if what_to_check == True:
        themes.append("Unavailable")
    elif what_to_check == False:
        themes.append(item)
# Checks if nickname is available or not
def ncavl(what_to_check, item):
    if what_to_check == True:
        nicknames.append("Unavailable")
    elif what_to_check == False:
        nicknames.append(item)

@login_required
# View for main shop page
# Should refactor this A LOT
def shop_main(request):
    # Clear temp arrays to make it not messy
    titles.clear()
    themes.clear()
    nicknames.clear()
    
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    # Get user's bought items
    shop_items = ShopItemsForUsers.objects.get(username=username)
    prestige_medals = shop_items.prestige_medals
    # Check if the user has bought each title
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
    # Check if the user has bought each theme
    thcavl(shop_items.theme_id1, "Wheat")
    thcavl(shop_items.theme_id2, "Green")
    thcavl(shop_items.theme_id3, "Dark Blue")
    thcavl(shop_items.theme_id4, "Chocolate")
    thcavl(shop_items.theme_id5, "Hot Pink")
    thcavl(shop_items.theme_id6, "Gold")
    thcavl(shop_items.theme_id7, "Hacker")
    # Check if the user has bought each nickname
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
    
    index["prestige_medals"] = prestige_medals
    index["titles"] = titles
    index["themes"] = themes
    index["nicknames"] = nicknames
    
    return render(request, "shop_main.html", index)
# Function called by shop purchase function (for some reason) to edit the user's bought items in the database
def finalise_purchase(username_verification, category, theid):
    # Get user's bytecoin amount
    bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = bytecoinslist.bytecoins
    # Get user's purchased shop items
    shop_items = ShopItemsForUsers.objects.get(username=username_verification)
    # Check whether purchased item is a prestige medal or other shop item
    if category == "prestige_medals":
        # Add 1 to the prestige medals
        shop_items.prestige_medals += 1
        # Save to the database
        shop_items.save()
    else:
        # Find which item the user purchased that corresponds with the database
        place_in_model = category + "_id" + theid
        # Activate shop item the user purchased
        setattr(shop_items, place_in_model, True)
        # Save to the database
        shop_items.save() #Comment out this line to deactivate permanent purchases
# Function called by AJAX request to handle item pruchasing
def shop_purchase(request):
    if request.method == 'POST':
        # Assign readable variable as the current user's username trying to buy an item
        username_verification = request.user.username
        # Get user's bytecoins
        bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = bytecoinslist.bytecoins
        # Get item data from AJAX request
        category = request.POST.get('category')
        theid = str(request.POST.get('id'))
        name = request.POST.get('name')
        cost = int(request.POST.get('cost'))
        # Get the user's items purchased
        shop_items = ShopItemsForUsers.objects.get(username=username_verification)
        prestige_medals = shop_items.prestige_medals
        # Checks if user has enough bytecoins to make the purchase
        if bytecoins >= cost:
            # Subtracts the user's bytecoins by the amount
            bytecoinslist.bytecoins -= cost
            # Save new bytecoins to the database
            bytecoinslist.save()
            # Get user's new bytecoins to return to template
            bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = bytecoinslist.bytecoins
            # Give the user their purchased item in the database
            finalise_purchase(username_verification, category, theid)
            # Checks whether user is purchasing prestige medals or not
            # no_cat means no item category e.g. title, theme, nickname
            if category == "prestige_medals":
                no_cat = True
            else:
                no_cat = False
            # Message to display that user's purchase was successful
            message = "Purchase successful!"
        else:
            # Checks whether user is purchasing prestige medals or not
            # no_cat means no item category e.g. title, theme, nickname
            if category == "prestige_medals":
                no_cat = True
            else:
                no_cat = False
            # Message to display that the user did not have enough bytecoins to make the purchase
            message = "Sorry, not enough bytecoins."
        
        return JsonResponse({'bytecoins': bytecoins, 'no_cat': no_cat, 'prestige_medals': prestige_medals, 'id': theid, 'message': message})