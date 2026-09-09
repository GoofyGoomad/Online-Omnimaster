from .models import ShopItemsForUsers
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from users.models import *
from users.forms import *
from json import dumps
from django.http import JsonResponse
from base.views import *

#Big thanks to GeeksForGeeks - https://www.geeksforgeeks.org/python/user-authentication-system-using-django/ for user login and registration

#View for login page
def sign_in(request):
    # When the user loads into the login page
    if request.method == 'GET':
        index, bytecoins, username, profile_picture = basic_view(request.user.username)
        
        form = LoginForm()
        index["form"] = form
        
        if request.user.is_authenticated:
            return render(request, 'users_login.html', index)
        else:
            return render(request, "alt_login.html", {'form': form})
    # When user submits the login form
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data(request.POST.get('username'))
            password = form.cleaned_data(request.POST.get('password'))
            
            print('this ran')
            # Check if a user with the provided username exists
            if not User.objects.filter(username=username).exists():
                # Display an error message if the username does not exist
                messages.error(request, 'Invalid Username')
                return redirect('/login/')
            
            user = authenticate(username=username, password=password)
            
            if user is None:
                # Display an error message if authentication fails (invalid password)
                messages.error(request, "Invalid Password")
                return redirect('/login')
            else:
                login(request, user)
                return redirect('/')
        else:
            messages.info(request, 'Please enter your details')
            return render(request, "users_login.html", {'form': form})

# View for the registration page
def register(request):
    # When user goes to register page
    if request.method == 'GET':
        print('this ran')
        
        index, bytecoins, username, profile_picture = basic_view(request.user.username)
        form = RegisterForm()
        index["form"] = form
        
        if request.user.is_authenticated:
            return render(request, 'users_register.html', index)
        else:
            return render(request, 'alt_register.html', {'form': form})
    # When user tries to register
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            messages.info(request, "Please create an account.")
            username = request.POST.get('username')
            password = request.POST.get('password')
            
            # Check if a user with the provided username already exists
            user = User.objects.filter(username=username)
            
            if user.exists():
                # Display an information message if the username is taken
                messages.info(request, "Username already taken!")
                return redirect('/register')
            
            # Create a new User object with the provided information
            user = User.objects.create_user(
                username=username
            )
            
            # Set the user's password and save the user object
            user.set_password(password)
            user.save()
            
            # Sets user's profile data for their profile page (This is separate to the module 'user')
            fake_UserProfile = UserProfile(username=username)
            fake_UserProfile.save()
            
            # For the bytecoins data stuff
            fake_UsersBytecoins = BytecoinsUserList(username=username)
            fake_UsersBytecoins.save()
            
            # Adds the user to the table of quests
            fake_QuestsCompleted = QuestsCompleted(username=username)
            fake_QuestsCompleted.save()
            
            # Adds user to the table of shop items
            fake_ShopItemsForUsers = ShopItemsForUsers(username=username)
            fake_ShopItemsForUsers.save()
            
            # Display an information message indicating successful account creation
            messages.info(request, "Account created Successfully!")
            return redirect('/login')
        else:
            form = RegisterForm()
            return render(request, 'users_register.html', {'form': form})
    
    return render(request, 'users_register.html')

purchased_titles = []
purchased_title_ids = []
purchased_themes = []
purchased_theme_ids = []
purchased_nicknames = []
purchased_nickname_ids = []

@login_required
# Displays user profile
def my_profile(request, username):
    titles = ["I love Online Omnimaster!", "I make sure I am safe online.", "Why did the terminal popup?", "Am I safe?", "How do I make an email?", "I use Arch btw.", "I do Pro Gamer moves.", "I do not get hacked, I am the hacker.", "I earned this title. My 1000 used bytecoins says so.", "Why did I waste my bytecoins on this title?"]
    themes = ["Wheat", "Green", "DarkBlue", "Chocolate", "Pink", "Gold", "DarkGreen"]
    nicknames = ["Supporter", "Noob", "Gamer", "Hacker", "Emperor", "Programmer", "Linux User", "The Greatest", "Unicorn", "The Admin"]
    
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    
    username_verification = request.user.username
    
    theuser = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = theuser.bytecoins
    
    shop_items = ShopItemsForUsers.objects.get(username=username_verification)
    
    user_profile = UserProfile.objects.get(username=username_verification)
    
    # Checks if the user actually has a equipped title, theme, or nickname
    prestige_medals = shop_items.prestige_medals
    if (int(user_profile.current_title)) == 123:
        current_title = ""
    else:
        current_title = titles[(user_profile.current_title)]
    
    if (int(user_profile.current_theme)) == 123:
        current_theme = ""
    else:
        current_theme = themes[user_profile.current_theme]
    
    if (int(user_profile.current_nickname)) == 123:
        current_nickname = ""
    else:
        current_nickname = nicknames[user_profile.current_nickname]
    
    return render(request, "my_profile.html", {'bytecoins': bytecoins, 'profile_picture': profile_picture, 'username': username_verification, 'bytecoins': bytecoins, 'prestige_medals': prestige_medals, 'current_title': current_title, 'current_theme': current_theme, 'current_nickname': current_nickname})

@login_required
# Yeah editing profiles work
def edit_profile(request):
    purchased_titles.clear()
    purchased_title_ids.clear()
    purchased_themes.clear()
    purchased_theme_ids.clear()
    purchased_nicknames.clear()
    purchased_nickname_ids.clear()
    
    username_verification = request.user.username
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    
    titles = ["I love Online Omnimaster!", "I make sure I am safe online.", "Why did the terminal popup?", "Am I safe?", "How do I make an email?", "I use Arch btw.", "I do Pro Gamer moves.", "I do not get hacked, I am the hacker.", "I earned this title. My 1000 used bytecoins says so.", "Why did I waste my bytecoins on this title?"]
    themes = ["Wheat", "Green", "DarkBlue", "Chocolate", "Pink", "Gold", "DarkGreen"]
    nicknames: list[str] = ["Supporter", "Noob", "Gamer", "Hacker", "Emperor", "Programmer", "Linux User", "The Greatest", "Unicorn", "The Admin"]
    
    shop_items = ShopItemsForUsers.objects.get(username=username_verification)
    
    for i in range(10):
        place_in_model = str("title_id" + str(i + 1))
        if getattr(shop_items, place_in_model) == True:
            purchased_titles.append(titles[i])
            purchased_title_ids.append(i + 1)
        else:
            purchased_titles.append("NotBought")
        
        
    for i in range(7):
        place_in_model = str("theme_id" + str(i + 1))
        if getattr(shop_items, place_in_model) == True:
            purchased_themes.append(themes[i])
            purchased_theme_ids.append(i + 1)
        else:
            purchased_themes.append("NotBought")

    for i in range(10):
        place_in_model = str("nickname_id" + str(i + 1))
        if getattr(shop_items, place_in_model) == True:
            purchased_nicknames.append(nicknames[i])
            purchased_nickname_ids.append(i + 1)
        else:
            purchased_nicknames.append("NotBought")
    
    user_profile = UserProfile.objects.get(username=username_verification)
    
    current_title_id = int(user_profile.current_title)
    current_title = titles[user_profile.current_title]
    current_theme_id = int(user_profile.current_theme)
    current_theme = themes[user_profile.current_theme]
    current_nickname_id = int(user_profile.current_nickname)
    current_nickname = nicknames[user_profile.current_nickname]
    
    
    return render(request, "edit_profile.html", {'profile_picture': profile_picture, 'bytecoins': bytecoins, 'username': username, 'current_title': current_title, 'current_title_id': current_title_id, 'current_theme': current_theme, 'current_theme_id': current_theme_id, 'current_nickname': current_nickname, 'current_nickname_id': current_nickname_id, 'titles': titles, 'purchased_titles': purchased_titles, 'purchased_title_ids': purchased_title_ids, 'purchased_themes': purchased_themes, 'purchased_nicknames': purchased_nicknames})

def equip_item(request):
    if request.method == "POST":
        category = request.POST.get('category')
        theid = int(request.POST.get('id'))
        theid -= 1
        name = request.POST.get('name')
        
        username_verification = request.user.username
        
        theuser = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = theuser.bytecoins
    
        shop_items = ShopItemsForUsers.objects.get(username=username_verification)
        user_profile = UserProfile.objects.get(username=username_verification)
        
        place_in_model = "current_" + str(category)

        print(theid)
        setattr(user_profile, place_in_model, theid)
        user_profile.save()
        
        message = f'{name} equipped!'
        
        return JsonResponse({'category': category, 'id': theid, 'name': name, 'message': message})

"""
Form validation learnt from - https://www.geeksforgeeks.org/python/python-form-validation-using-django/
"""