
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import *
import users.forms as f

#Big thanks to GeeksForGeeks - https://www.geeksforgeeks.org/python/user-authentication-system-using-django/

#View for login page
def sign_in(request):
    if request.method == 'GET':
        form = f.LoginForm()
        return render(request, 'users_login.html', {'form': form})
    if request.method == "POST":
        
        username = request.POST.get('username')
        password = request.POST.get('password')
        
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
    
    return render(request, 'users_login.html')

# View for the registration page
def register(request):
    if request.method == 'GET':
        form = f.RegisterForm()
        return render(request, 'users_register.html', {'form': form})
    if request.method == 'POST':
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
    
    return render(request, 'users_register.html')