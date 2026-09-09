from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from users.models import BytecoinsUserList
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from PPIOInfomiz.models import *
from random import shuffle
from base.views import *

@login_required
def PPIOInfomiz_home(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    return render(request, 'ppioinfomiz_home.html', index)

@login_required
def PPIOInfomiz_quiz(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    
    options = []
    options.clear()
    
    ids = Question.objects.values_list("id", flat=True)
    ids = do_scramble(ids)
    theid = ids[0]
    
    questions = do_scramble(list(Question.objects.values_list("question", flat=True)))
    print(questions)
    
    question = questions[0]
    option1 = options.append((list(Question.objects.filter(question=question).values_list("option1", flat=True)))[0])
    option2 = options.append((list(Question.objects.filter(question=question).values_list("option2", flat=True)))[0])
    option3 = options.append((list(Question.objects.filter(question=question).values_list("option3", flat=True)))[0])
    option4 = options.append((list(Question.objects.filter(question=question).values_list("option4", flat=True)))[0])
    options = do_scramble(options)
    answer = (list(Question.objects.filter(question=question).values_list("answer", flat=True)))[0]
    explanation = (list(Question.objects.filter(question=question).values_list("explanation", flat=True)))[0]
    
    index["id"] = theid
    index["question"] = question
    index["options"] = options
    index["questions"] = questions
    return render(
        request, 
        "ppioinfomiz_quiz.html",
        index,
    )

def do_scramble(thing):
    thing = list(thing)
    shuffle(thing)
    return thing

# Ajax request to check if user got answer correct or not and return the answer and explanation back
def check_answer(request):
    if request.method == 'POST':
        option_chosen = str(request.POST.get('option_chosen'))
        question = str(request.POST.get("question"))
        answer = (list(Question.objects.filter(question=question).values_list("answer", flat=True)))[0]
        explanation = str((list(Question.objects.filter(question=question).values_list("explanation", flat=True)))[0])
        
        username_verification = request.user.username
        print(option_chosen)
        print(answer)
        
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
            
            result = "Correct"
            
            
        else:
            result = "Incorrect"
        
        user = BytecoinsUserList.objects.get(username=username_verification)
        bytecoins = user.bytecoins
        
        options = []
        options.clear()
        
        print(request.POST.get("questions_answered"))
        print(request.POST.getlist("questions[]"))
        
        if int(request.POST.get("questions_answered")) >= 8:
            return JsonResponse({
                'explanation': explanation,
                'result': result,
            })
        else:
            new_question = ((request.POST.getlist("questions[]")))[int(request.POST.get("questions_answered"))]
            print(new_question)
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

"""
    PersonalInfoQ = TempQ("What is NOT an example of personal information", "Your full name", " Your phone number", "Your public username", "Your reposted meme", "Your reposted meme", "A meme that has been reposted several times is not specific to you, so it is not personal information.")
    PersonalInfoQ.add_question()
    HowToSecureQ = TempQ("What is 1 way to keep your personal information secure", "Only give it out to trusted services", "Share it to my friends and family", "Put it in a text file on a computer", "Go to random websites and put it there", "Only give it out to trusted services", "Trusted services like the Government keep your personal info secure, whilst sharing it to insecure places will risk your data being leaked.")
    HowToSecureQ.add_question()
    WhoSharePasswordQ = TempQ("Who should you share your passwords to (besides yourself)", "Friends", "Family", "Random strangers online", "Nobody", "Nobody", "You should only keep your passwords to yourself and secure services to avoid them being leaked and your accounts being stolen.")
    WhoSharePasswordQ.add_question()
    WhatToolQ = TempQ("What is 1 tool you can use to store your passwords (personal information)", "Password manager", "Social media account", "Physical notebook", "A trustworthy friend", "Password manager", "A password manager like Bitwarden can store passwords securely, while storing passwords on a physical notebook could easily be seen or stolen (and it's less convenient).")
    WhatToolQ.add_question()
    WhatIsMultiFactQ = TempQ("What is multi factor authentication", "When you email the government to sign in for you", "When the service sends a code to your phone for you to enter", "When you enter your password again", "When you get another person to sign in for you.", "When the service sends a code to your phone for you to enter", "It is usually when the service sends a code, although it might use an authenticator app for some services.")
    WhatIsMultiFactQ.add_question()
    WhatDoesMultiFactDoQ = TempQ("What is the purpose of multi-factor authentication", "Increases your layers of security", "Encrypts your data", "Makes your passwords more secure", "You need to make two passwords", "Increases your layers of security", "Multi factor authentication adds another layer of security by making the person trying to login have to enter a code.")
    WhatDoesMultiFactDoQ.add_question()
    HowOftenUpdateQ = TempQ("How often should you check for device updates", "Once a week", "Once a month", "Once a fortnite", "Never", "Once a week", "This allows to keep your device up to date for security patches whilst not making it a hassle.")
    HowOftenUpdateQ.add_question()
    WhenUnsafeQ = TempQ("When should you only connect to an unsafe network (NOT RECOMMENDED)", "With a VPN", "With a HTTPS", "With a HTTP", "With a PHP", "With a VPN", "A VPN can encrypt your internet traffic, keeping your data secure (although I recommend not using unsafe networks even with a VPN).")
    WhenUnsafeQ.add_question()
"""

"""
Grabbing array from AJAX request fixed from - https://stackoverflow.com/a/61481487
"""