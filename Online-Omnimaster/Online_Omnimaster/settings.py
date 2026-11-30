"""
Django settings for the Online_Omnimaster project.

Based on by 'django-admin startproject' using Django 2.1.2.

For more information on this file, see
https://docs.djangoproject.com/en/2.1/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/2.1/ref/settings/
"""

import os
from dotenv import load_dotenv
import posixpath

load_dotenv()

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/2.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "insert-secret-key-here"

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = "False" == "True"

ALLOWED_HOSTS = ['*', '0.0.0.0', 'localhost', '127.0.0.1']

# Application references
# https://docs.djangoproject.com/en/2.1/ref/settings/#std:setting-INSTALLED_APPS
INSTALLED_APPS = [
    # Add your apps here to enable them
    'daphne',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Essential apps
    'base', # 'Global' stuff for most of the other apps
    'users', # Users app that creates accounts and lets the user login. It also manages profiles and the editing of profiles.
    'home', # App for homepage
    'shop', # Shop where users can buy items for bytecoins
    'quests', # Place where users can see completed quests
    
    # Games the user will play
    'passwordcracker', # Password cracker section
    'PPIOInfomiz', # Protecting personal information infomiz section
    'FORmessages', # Fake or real messages section
    'goodtools', # Perfect tools for privacy section
    'goorno', # Go or no messages section
    'digifootinfomiz', # Digital footprint and reputation infomiz section
    'aiinfo', # Threat of AI section
    'onlinetermsquiz', # Online terms quiz section
]

# Middleware framework
# https://docs.djangoproject.com/en/2.1/topics/http/middleware/
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    "whitenoise.middleware.WhiteNoiseMiddleware",
]

# Root url of django web app
ROOT_URLCONF = 'Online_Omnimaster.urls'

# Template configuration
# https://docs.djangoproject.com/en/2.1/topics/templates/
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS' : [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'Online_Omnimaster.wsgi.application'

# Set it is an asgi_application for Daphne
ASGI_APPLICATION = "Online_Omnimaster.asgi.application"

# Database
# https://docs.djangoproject.com/en/2.1/ref/settings/#databases
"""
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'Cheese',
        'USER': 'Cheese',
        'PASSWORD': 'Cheese',
        'HOST': 'localhost',
        'PORT': '1029',
    }
}
"""
DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
        }
	}

# Password validation
# https://docs.djangoproject.com/en/2.1/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
# https://docs.djangoproject.com/en/2.1/topics/i18n/
LANGUAGE_CODE = 'en-au'
TIME_ZONE = "Australia/Brisbane"
USE_I18N = True
USE_L10N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/2.1/howto/static-files/
"""
BIG NOTE: static files need to be in an app directory, /static is used for the collectstatic command
"""
STATIC_ROOT = os.path.join((BASE_DIR), 'static')
STATIC_URL = '/static/'

MEDIA_ROOT = os.path.join((BASE_DIR), 'media')
MEDIA_URL = '/media/'

# The login url is changed to mirror the actual login url
LOGIN_URL = "/login"

# Environment variables for integrating the external ollama AI app
OLLAMA_BASE_URL="http://0.0.0.0:11434/"
OLLAMA_DEFAULT_MODEL="llama3.2"
OLLAMA_TIMEOUT=120

NO_PROXY = "localhost", "127.0.0.1"
HTTP_PROXY = []

#Sources:
#Fixed DEBUG not being false with - https://stackoverflow.com/a/55364229
