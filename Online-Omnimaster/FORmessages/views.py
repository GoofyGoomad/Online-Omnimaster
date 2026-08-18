from django.shortcuts import render
from FORmessages.models import *
from random import shuffle

# Information found from https://www.acma.gov.au/dealing-with-spam
# Some ideas for fake messages borrowed from https://www.pandasecurity.com/en/mediacenter/spam-text-message-examples/

"""
class Q:
    def __init__(self, sender, message, answer, explanation):
        self.sender = sender
        self.message = message
        self.answer = answer
        self.explanation = explanation
    def add_question(self):
        model_message = Message(sender = self.sender, message = self.message, answer = self.answer, explanation = self.explanation)
        model_message.save()
"""

# Putting Django model data into arrays learnt from - https://www.geeksforgeeks.org/python/django-values-list-vs-values-1/#3-flat-values_list

def FORmessages_home(request):
    return render(request, "FORmessages_home.html")

def do_scramble(thing):
    thing = list(thing)
    shuffle(thing)
    return thing

def FORmesages_game(request):
    messages = []
    
    senders = Message.objects.values_list("sender", flat=True)
    
    #senders = 
    #senders = senders[: ]
    senders = do_scramble(senders)
    
    for item in senders:
        messages.append(Message.objects.filter(sender=item).values("message"))
    answers = Message.objects.values_list("answer", flat=True)
    explanations = Message.objects.values_list("explanation", flat=True)
    
    return render(request, "FORmessages_game.html", {'senders': senders, 'messages': messages, 'answers': answers, 'explanations': explanations})