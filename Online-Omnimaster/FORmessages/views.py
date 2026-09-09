from FORmessages.models import *
from base.views import *
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Information found from https://www.acma.gov.au/dealing-with-spam
# Some ideas for fake messages borrowed from https://www.pandasecurity.com/en/mediacenter/spam-text-message-examples/

# Make arrays to store data in
# Use values_list if this ever gets looked at again
senders = []
messages = []
answers = []
explanations = []

# Archival inheritance modular function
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

@login_required
# View for FOR home
def FORmessages_home(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    return render(request, "FORmessages_home.html", index)

@login_required
# View for fake or real messages game webpage
# Change this to use ajax and ids to check answer when there is time
def FORmesages_game(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    
    # Make sure game content is clean
    senders.clear()
    messages.clear()
    answers.clear()
    explanations.clear()
    
    # Get ids of messages from models
    ids = Message.objects.values_list("id", flat=True)
    ids = do_scramble(ids)
    
    # Iterates through each ID to find the corresponding attributes; sender, message, answer, and explanation
    for item in ids:
        sender = list(Message.objects.filter(id=item).values_list("sender", flat=True))
        senders.append(sender[0])
    
    for item in ids:
        message = list(Message.objects.filter(id=item).values_list("message", flat=True))
        messages.append(message[0])
    
    for item in ids:
        answer = list(Message.objects.filter(id=item).values_list("answer", flat=True))
        answers.append(str(answer[0]))
    
    for item in ids:
        explanation = list(Message.objects.filter(id=item).values_list("explanation", flat=True))
        explanations.append(explanation[0])
    
    index["senders"] = senders
    index["messages"] = messages
    index["answers"] = answers
    index["explanations"] = explanations
    
    return render(request, "FORmessages_game.html", index)

# Putting Django model data into arrays learnt from - https://www.geeksforgeeks.org/python/django-values-list-vs-values-1/#3-flat-values_list