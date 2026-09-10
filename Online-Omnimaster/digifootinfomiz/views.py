from django.shortcuts import render
from digifootinfomiz.models import *
from random import shuffle
from django.http import JsonResponse
from users.models import *
from django.contrib.auth.decorators import login_required
from base.views import *

options = []

@login_required
# View for Digifoot homepage
def digifootinfomiz_home(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    return render(request, "digifootinfomiz_home.html", index)

@login_required
# View for Digifoot infomiz
def digifootinfomiz_infomiz(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    
    # Make options array to use for question options
    options = []
    options.clear()
    
    # Assign questions array to scrambled questions from database
    questions = do_scramble(list(Question.objects.values_list("question", flat=True)))
    
    # Make new question
    question = questions[0]
    # Get options from database and add it to options arrray
    option1 = options.append((list(Question.objects.filter(question=question).values_list("option1", flat=True)))[0])
    option2 = options.append((list(Question.objects.filter(question=question).values_list("option2", flat=True)))[0])
    option3 = options.append((list(Question.objects.filter(question=question).values_list("option3", flat=True)))[0])
    option4 = options.append((list(Question.objects.filter(question=question).values_list("option4", flat=True)))[0])
    # Scramble the options since the answer is always option 1
    options = do_scramble(options)
    
    # Add view specific properties for the template
    index["question"] = question
    index ["options"] = options
    index["questions"] = questions
    
    return render(
        request,
        "digifootinfomiz_infomiz.html",
        index,
    )

# Ajax request to check if user got answer correct or not and return the answer and explanation back
def check_answer(request):
    if request.method == 'POST':
        # Get values from ajax request
        option_chosen = str(request.POST.get('option_chosen'))
        question = str(request.POST.get("question"))
        answer = (list(Question.objects.filter(question=question).values_list("answer", flat=True)))[0]
        explanation = str((list(Question.objects.filter(question=question).values_list("explanation", flat=True)))[0])
        added_bytecoins = int(request.POST.get('added_bytecoins'))
        # Get current user's username
        username_verification = request.user.username
        
        # Check whether user answered correctly
        if option_chosen == answer:
            # Get user's bytecoin amount
            bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = bytecoinslist.bytecoins
            # Give some bytecoins to user
            fake_bytecoins = str(bytecoins)
            fake_bytecoins = int(fake_bytecoins)
            fake_bytecoins += added_bytecoins
            fake_bytecoins = str(fake_bytecoins)
            bytecoinslist.bytecoins = fake_bytecoins
            # Save to database
            bytecoinslist.save()
            # Get new bytecoins
            bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
            bytecoins = bytecoinslist.bytecoins
            
            result = "Correct"
        else:
            result = "Incorrect"
        
        # Check if questions answered is greater than the max amount in the database
        if int(request.POST.get("questions_answered")) >= 8:
            return JsonResponse({
                'explanation': explanation,
                'result': result,
            })
        else:
            # Clear options again for new options
            options = []
            options.clear()
            # Get new question and its content
            new_question = ((request.POST.getlist("questions[]")))[int(request.POST.get("questions_answered"))]
            new_option1 = options.append((list(Question.objects.filter(question=new_question).values_list("option1", flat=True)))[0])
            new_option2 = options.append((list(Question.objects.filter(question=new_question).values_list("option2", flat=True)))[0])
            new_option3 = options.append((list(Question.objects.filter(question=new_question).values_list("option3", flat=True)))[0])
            new_option4 = options.append((list(Question.objects.filter(question=new_question).values_list("option4", flat=True)))[0])
            new_options = do_scramble(options)
            new_answer = (list(Question.objects.filter(question=new_question).values_list("answer", flat=True)))[0]
            new_explanation = (list(Question.objects.filter(question=new_question).values_list("explanation", flat=True)))[0]
            
            return JsonResponse(
                {
                    'explanation': explanation,
                    'bytecoins': bytecoins,
                    'new_question': new_question,
                    'new_options': new_options,
                    'new_answer': new_answer,
                    'new_explanation': new_explanation,
                    'result': result,
                }
            )

# Archival question to make a question with options, answer, and explanation
# Add data to model function included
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