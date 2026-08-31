from django.shortcuts import render
from digifootinfomiz.models import *
from random import shuffle
from django.http import JsonResponse
from users.models import *
from django.contrib.auth.decorators import login_required

options = []

@login_required
def digifootinfomiz_home(request):
    return render(request, "digifootinfomiz_home.html")

def do_scramble(thing):
    thing = list(thing)
    shuffle(thing)
    return thing

@login_required
def digifootinfomiz_infomiz(request):
    options = []
    options.clear()
    
    ids = Question.objects.values_list("id", flat=True)
    ids = do_scramble(ids)
    theid = ids[0]
    
    current_question = (list(Question.objects.filter(id=theid).values_list("question", flat=True)))[0]
    option1 = options.append((list(Question.objects.filter(id=theid).values_list("option1", flat=True)))[0])
    option2 = options.append((list(Question.objects.filter(id=theid).values_list("option2", flat=True)))[0])
    option3 = options.append((list(Question.objects.filter(id=theid).values_list("option3", flat=True)))[0])
    option4 = options.append((list(Question.objects.filter(id=theid).values_list("option4", flat=True)))[0])
    options = do_scramble(options)
    answer = (list(Question.objects.filter(id=theid).values_list("answer", flat=True)))[0]
    explanation = (list(Question.objects.filter(id=theid).values_list("explanation", flat=True)))[0]
    
    return render(
        request, 
        "digifootinfomiz_infomiz.html",
        {
            'id': theid,
            'current_question': current_question,
            'options': options,
            'answer': answer,
            'explanation': explanation,
        }
    )

def check_answer(request):
    if request.method == 'POST':
        option_chosen = str(request.POST.get('option_chosen'))
        answer = str(request.POST.get('answer'))
        
        username_verification = request.user.username
        
        if option_chosen == answer:
            
            add_bytecoins = int(request.POST.get('added_bytecoins'))
            
            
            
            user = BytecoinsUserList.objects.get(username=username_verification)

            bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
            user = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = user.bytecoins

            
            fake_bytecoins = str(bytecoins)
            fake_bytecoins = int(fake_bytecoins)
            fake_bytecoins += add_bytecoins
            fake_bytecoins = str(fake_bytecoins)
            bytecoinslist.bytecoins = fake_bytecoins
            bytecoinslist.save()
            
            user = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = user.bytecoins
            
            explanation = "Correct! - " + str(request.POST.get('explanation'))
            
            
        else:
            explanation = "Incorrect - " + str(request.POST.get('explanation'))
        
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins
        
        options = []
        options.clear()
        
        ids = Question.objects.values_list("id", flat=True)
        ids = do_scramble(ids)
        new_theid = ids[0]
        
        new_question = (list(Question.objects.filter(id=new_theid).values_list("question", flat=True)))[0]
        new_option1 = options.append(str((list(Question.objects.filter(id=new_theid).values_list("option1", flat=True)))[0]))
        new_option2 = options.append(str((list(Question.objects.filter(id=new_theid).values_list("option2", flat=True)))[0]))
        new_option3 = options.append(str((list(Question.objects.filter(id=new_theid).values_list("option3", flat=True)))[0]))
        new_option4 = options.append(str((list(Question.objects.filter(id=new_theid).values_list("option4", flat=True)))[0]))
        new_options = do_scramble(options)
        new_answer = (list(Question.objects.filter(id=new_theid).values_list("answer", flat=True)))[0]
        new_explanation = (list(Question.objects.filter(id=new_theid).values_list("explanation", flat=True)))[0]
        
    return JsonResponse(
        {
            'explanation': explanation,
            'bytecoins': bytecoins,
            'new_question': new_question,
            'new_options': new_options,
            'new_answer': new_answer,
            'new_explanation': new_explanation,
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