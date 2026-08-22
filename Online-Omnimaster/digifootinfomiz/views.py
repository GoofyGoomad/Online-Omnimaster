from django.shortcuts import render
from digifootinfomiz.models import *
from random import shuffle

questions = []
option1s = []
option2s = []
option3s = []
option4s = []
answers = []
explanations = []

def digifootinfomiz_home(request):
    
    return render(request, "digifootinfomiz_home.html")

def do_scramble(thing):
    thing = list(thing)
    shuffle(thing)
    return thing

def digifootinfomiz_infomiz(request):
    questions.clear()
    option1s.clear()
    option2s.clear()
    option3s.clear()
    option4s.clear()
    answers.clear()
    explanations.clear()
    
    ids = Question.objects.values_list("id", flat=True)
    ids = do_scramble(ids)
    theid = ids[0]
    
    current_question = (list(Question.objects.filter(id=theid).values_list("question", flat=True)))[0]
    option1 = (list(Question.objects.filter(id=theid).values_list("option1", flat=True)))[0]
    option2 = (list(Question.objects.filter(id=theid).values_list("option2", flat=True)))[0]
    option3 = (list(Question.objects.filter(id=theid).values_list("option3", flat=True)))[0]
    option4 = (list(Question.objects.filter(id=theid).values_list("option4", flat=True)))[0]
    answer = (list(Question.objects.filter(id=theid).values_list("answer", flat=True)))[0]
    explanation = (list(Question.objects.filter(id=theid).values_list("explanation", flat=True)))[0]
    
    return render(
        request, 
        "digifootinfomiz_infomiz.html",
        {
            'id': theid,
            'current_question': current_question,
        }
    )

"""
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
"""