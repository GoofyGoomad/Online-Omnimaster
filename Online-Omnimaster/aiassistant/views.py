import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from aiassistant.ollama_api import generate_response
from django.http import StreamingHttpResponse

@csrf_exempt
def chat_view(request):
    if request.method == "POST":
        user_input = str(request.POST.get("question"))
        prompt = f"User: {user_input}\nAI:"
        response = generate_response(prompt)
        # print(response['message']['content'])
        print(response)
        return StreamingHttpResponse(response, content_type='text/plain')
        #return JsonResponse({"ai_response": response})