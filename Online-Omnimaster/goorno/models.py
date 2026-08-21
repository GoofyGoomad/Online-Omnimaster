from django.db import models

class WebsitesForGame(models.Model): # These attributes will be used to form data for the Go Or No Game
    #The 'group' name that lets it be with other urls in the fake search result (this is to make it harder by making the user have to choose which one to go to).
    group = models.CharField(max_length=30)
    # The text search that will be in the fake search bar
    search = models.CharField(max_length=100)
    # Its URL
    url = models.CharField(max_length=40) 
    # Filler text that websites usually have in the search result to make the user look harder at where they're going to
    filler_text = models.CharField(max_length = 100)
    # Whether the user should have gone or they shouldn't have
    answer = models.BooleanField()

class Temp(models.Model):
    username = models.CharField(max_length=30)
    url = models.CharField(max_length=100)