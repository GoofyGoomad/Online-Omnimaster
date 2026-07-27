
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import *
import users.forms as f
#from .forms import LoginForm, RegisterForm

#Big thanks to GeeksForGeeks - https://www.geeksforgeeks.org/python/user-authentication-system-using-django/
def sign_in(request):
    if request.method == 'GET':
        form = f.LoginForm()
        return render(request, 'login.html', {'form': form})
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
    
    return render(request, 'login.html')

# Define a view function for the registration page
def register(request):
    if request.method == 'GET':
        form = f.RegisterForm()
        return render(request, 'register.html', {'form': form})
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
        
        UsersBytecoins = BytecoinsUserList(username=username, bytecoins=0)
        UsersBytecoins.save()
        
        # Display an information message indicating successful account creation
        messages.info(request, "Account created Successfully!")
        return redirect('/')
    
    return render(request, 'register.html')

#Big thanks to https://www.pythontutorial.net/django-tutorial/django-login/
"""
def sign_in(request):
    if request.method == 'GET':
        form = LoginForm()
        return render(request, 'login.html', {'form': form})
    elif request.method== 'POST':
        form = LoginForm(request.POST)
        
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                messages.success(request,f'Hi {username.title()}, welcome back!')
                return redirect('homepage')
        messages.error(request,f'Invalid username or password')
        return render(request, 'login.html', {'form': form})

def register(request):
    if request.method == 'GET':
        form = RegisterForm()
        return render(request, 'register.html', {'form': form})
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            messages.success(request, 'You have registered successfully!')
            login(request, user)
            return redirect('posts')
        else:
            return render(request, 'register.html', {'form': form})
"""