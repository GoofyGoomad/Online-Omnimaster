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
        "How hard is it to get rid of your digital footprint", 
        "Very hard", 
        "Easy",
        "",
        "",
        "",
        "",
        )
    x.add_question()
    
    return render(request, "digifootinfomiz_home.html")
