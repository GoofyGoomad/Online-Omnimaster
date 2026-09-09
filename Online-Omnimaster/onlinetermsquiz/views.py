from django.shortcuts import render
from onlinetermsquiz.models import *
from random import shuffle
from django.http import JsonResponse
from users.models import *
from django.contrib.auth.decorators import login_required
from base.views import *

@login_required
def otq_home(request):
    return render(request, "otq_home.html")

def do_scramble(thing):
    thing = list(thing)
    shuffle(thing)
    return thing

@login_required
def otq_quiz(request):
    # Clean options for the view
    options = []
    options.clear()
    
    # Get question and the stuff that comes with it
    ids = do_scramble(QuizQuestion.objects.values_list("id", flat=True))
    theid = ids[0]
    
    current_question = (list(QuizQuestion.objects.filter(id=theid).values_list("question", flat=True)))[0]
    option1 = options.append((list(QuizQuestion.objects.filter(id=theid).values_list("option1", flat=True)))[0])
    option2 = options.append((list(QuizQuestion.objects.filter(id=theid).values_list("option2", flat=True)))[0])
    option3 = options.append((list(QuizQuestion.objects.filter(id=theid).values_list("option3", flat=True)))[0])
    option4 = options.append((list(QuizQuestion.objects.filter(id=theid).values_list("option4", flat=True)))[0])
    options = do_scramble(options)
    answer = (list(QuizQuestion.objects.filter(id=theid).values_list("answer", flat=True)))[0]
    
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    index["current_question"] = current_question
    index["options"] = options
    
    return render(
        request,
        "otq_quiz.html",
        index,
    )

# Check answer from otq ajax request
def check_otq_answer(request):
        if request.method == 'POST':
            score = int(request.POST.get("score"))
            question = str(request.POST.get("question"))
            option_chosen = str(request.POST.get('option_chosen'))
            
            answer = ((list(QuizQuestion.objects.filter(question=question).values_list("answer", flat=True)))[0])
            
            username_verification = request.user.username
            
            if option_chosen == answer:
                score += 1
                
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
                
                explanation = "Correct!"
                
                
            else:
                explanation = "Incorrect"
            
            user = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = user.bytecoins
            
            options = []
            options.clear()
            
            ids = QuizQuestion.objects.values_list("id", flat=True)
            ids = do_scramble(ids)
            new_theid = ids[0]
            
            new_question = (list(QuizQuestion.objects.filter(id=new_theid).values_list("question", flat=True)))[0]
            new_option1 = options.append(str((list(QuizQuestion.objects.filter(id=new_theid).values_list("option1", flat=True)))[0]))
            new_option2 = options.append(str((list(QuizQuestion.objects.filter(id=new_theid).values_list("option2", flat=True)))[0]))
            new_option3 = options.append(str((list(QuizQuestion.objects.filter(id=new_theid).values_list("option3", flat=True)))[0]))
            new_option4 = options.append(str((list(QuizQuestion.objects.filter(id=new_theid).values_list("option4", flat=True)))[0]))
            new_options = do_scramble(options)
            
            return JsonResponse(
                {
                    'explanation': explanation,
                    'bytecoins': bytecoins,
                    'new_question': new_question,
                    'new_options': new_options,
                    'score': score,
                }
            )

"""
class Q:
        def __init__(self, question, option1, option2, option3, option4, answer):
            self.question = question
            self.option1 = option1
            self.option2 = option2
            self.option3 = option3
            self.option4 = option4
            self.answer = answer
        def add_question(self):
            model_question = QuizQuestion(
                question = self.question,
                option1 = self.option1,
                option2 = self.option2,
                option3 = self.option3,
                option4 = self.option4,
                answer = self.answer,
                )
            model_question.save()
"""