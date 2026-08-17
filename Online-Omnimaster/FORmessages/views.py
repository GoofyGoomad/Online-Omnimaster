from django.shortcuts import render
from FORmessages.models import *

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
    
    
    
    "Government" "Please stay inside your house as a flood is in your area.",
    "The Big Bank" "Please verify your credit card by entering the pin.",
"""

def FORmessages_home(request):
    x = Q("Fatner", "Hey, this is your Father, I am going to buy the milk. Can you give me $5.00, I'll pay you back.", False, "It is spelled Fatner instead of Father, so it is not the real person.")
    x.add_question()
    
    x = Q("Mother", "This is your mum, can you go to 120 Apple Street to be picked up?", True, "The name is correct, so it is the real person.")
    x.add_question()
    
    x = Q("Mothar", "This is your mum, can you go to 120 Apple Street to be picked up?", False, )
    
    return render(request, "FORmessages_home.html")