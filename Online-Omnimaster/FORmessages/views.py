from django.shortcuts import render
from FORmessages.models import *

# Information found from https://www.acma.gov.au/dealing-with-spam
# Some ideas for fake messages borrowed from https://www.pandasecurity.com/en/mediacenter/spam-text-message-examples/

class Q:
    def __init__(self, sender, message, answer, explanation):
        self.sender = sender
        self.message = message
        self.answer = answer
        self.explanation = explanation
    def add_question(self):
        model_message = Message(sender = self.sender, message = self.message, answer = self.answer, explanation = self.explanation)
        model_message.save()

def FORmessages_home(request):
    return render(request, "FORmessages_home.html")