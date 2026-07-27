from django import forms
#from .views import username, password
from django.contrib.auth.forms import UserCreationForm

class LoginForm(forms.Form): #Only used to display in html
    username = forms.CharField(max_length=30)
    password = forms.CharField(max_length=30, widget=forms.PasswordInput)

class RegisterForm(forms.Form): #Only used to display in html
    username = forms.CharField(max_length=30)                   
    password = forms.CharField(max_length=30, widget=forms.PasswordInput)
    confirm_password = password = forms.CharField(max_length=30, widget=forms.PasswordInput)