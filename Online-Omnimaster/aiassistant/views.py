from django.shortcuts import render
from django.http import StreamingHttpResponse
from .ollama_api import generate_response
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def chat_view(request):
    if request.method == "POST":
        # Blurbs of all the games to let the AI know about them
        ppioinfomiz_blurb = "There is a quiz and information page on protecting personal information online called 'Protecting Your Personal Information Online Infomiz!'"
        fakeorreal_blurb = "There is a information page on common scams regarding SMS messages. There is a game where a user determines whether a text message sent is legitimate or not. It is called 'Fake or Real Messages?'"
        goorno_blurb = "There is a game where a user determines the real URL out of 4 URLs. It is called 'Websites! Go or No?'"
        digifootinfomiz_blurb = "There is a quiz and information page on digital footprint and digital reputation. It is called 'Digital Footprint and Reputation Infomiz!'"
        passwordcracker_blurb = "There is a game where a user enters any password and it will be 'cracked' to show how fast it is to brute force passwords. It is called 'Password Cracker!'"
        otqquiz_blurb = "There is a quiz on common online terms such as DNS and HTTPS. It is called 'Online Terms Quiz!'"
        goodtools_blurb = "There is a information page with links to good tools for privacy online. It is called 'Perfect Tools for Privacy!'"
        aithreat_blurb = "There is a information page on how AI will lead to cybersecurity threats. It is called 'The Threat of Artificial Intelligence...'"
        
        # Get user input from the javascript input
        user_input = str(request.POST.get("question"))
        # Make prompt for AI
        prompt = f"User: (Note to you: If this question is not related to online safety do not answer it at all. {ppioinfomiz_blurb} {fakeorreal_blurb} {goorno_blurb} {digifootinfomiz_blurb} {passwordcracker_blurb} {otqquiz_blurb} {goodtools_blurb} {aithreat_blurb} {user_input} (If this question is not related to online safety do not answer it at all) \nAI:"
        # Generate AI response
        response = generate_response(prompt)
        
        return StreamingHttpResponse(response, content_type='text/plain')