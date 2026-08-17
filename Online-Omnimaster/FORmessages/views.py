from django.shortcuts import render
from FORmessages.models import *

class Q:
    def __init__(self, sender, message, answer, explanation):
        self.sender = sender
        self.message = message
        self.answer = answer
        self.explanation = explanation
    def add_question():
        pass
    """
    "Father" "I am going to buy the milk. Can you give me $5.00, I'll pay you back.",
    "Fatner" "I am going to buy the milk. Can you give me $5.00, I'll pay you back.",
    "Mother" "I am going to pick you up, can go to 120 Apple Street?",
    "Moth3r" "I am going to pick you up, can go to 120 Apple Street?",
    "Government" "Please stay inside your house as a flood is in your area.",
    "The Big Bank" "Please verify your credit card by entering the pin.",
    """

def FORmessages_home(request):
    pass
