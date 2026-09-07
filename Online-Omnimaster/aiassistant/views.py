import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from aiassistant.ollama_api import generate_response
from django.http import StreamingHttpResponse
import asyncio

@csrf_exempt
async def chat_view(request):
    if request.method == "GET":
        ppioinfomiz_blurb = "There is a quiz and information page on protecting personal information online called 'Protecting Your Personal Information Online Infomiz!'"
        fakeorreal_blurb = "There is a information page on common scams regarding SMS messages. There is a game where a user determines whether a text message sent is legitimate or not. It is called 'Fake or Real Messages?'"
        goorno_blurb = "There is a game where a user determines the real URL out of 4 URLs. It is called 'Websites! Go or No?'"
        digifootinfomiz_blurb = "There is a quiz and information page on digital footprint and digital reputation. It is called 'Digital Footprint and Reputation Infomiz!'"
        passwordcracker_blurb = "There is a game where a user enters any password and it will be 'cracked' to show how fast it is to brute force passwords. It is called 'Password Cracker!'"
        otqquiz_blurb = "There is a quiz on common online terms such as DNS and HTTPS. It is called 'Online Terms Quiz!'"
        goodtools_blurb = "There is a information page with links to good tools for privacy online. It is called 'Perfect Tools for Privacy!'"
        aithreat_blurb = "There is a information page on how AI will lead to cybersecurity threats. It is called 'The Threat of Artificial Intelligence...'"
        
        user_input = str(request.POST.get("question"))
        #prompt = f"User: (Note to you: If this question is not related to online safety do not answer it at all. {ppioinfomiz_blurb} {fakeorreal_blurb} {goorno_blurb} {digifootinfomiz_blurb} {passwordcracker_blurb} {otqquiz_blurb} {goodtools_blurb} {aithreat_blurb} {user_input} (If this question is not related to online safety do not answer it at all) \nAI:"
        prompt = f"User: {user_input}\nAI:"
        #response = generate_response(prompt)
        #print(response)
        
        response = StreamingHttpResponse(generate_response(prompt), content_type='text/plain')
        response['X-Accel-Buffering'] = 'no'
        return response