from django.shortcuts import render
from digifootinfomiz.models import *

class Q:
        def __init__(self, question, option1, option2, option3, option4, answer, explanation):
            self.question = question
            self.option1 = option1
            self.option2 = option2
            self.option3 = option3
            self.option4 = option4
            self.answer = answer
            self.explanation = explanation
        def add_question(self):
            model_question = Question(
                question = self.question,
                option1 = self.option1,
                option2 = self.option2,
                option3 = self.option3,
                option4 = self.option4,
                answer = self.answer,
                explanation = self.explanation,
                )
            model_question.save()

def digifootinfomiz_home(request):
    x = Q(
        "What is one factor that does NOT contribute to your digital footprint?", 
        "Talking to people in real life", 
        "Posting a funny meme online",
        "Sending a message in a group chat",
        "Asking a question on an online forum",
        "Talking to people in real life",
        "Talking to someone in real life is not digital, so it does contribute to your digital footprint"
        )
    x.add_question()
    
    return render(request, "digifootinfomiz_home.html")
