from django.shortcuts import render
from django.http import JsonResponse

def ask_ai(request):
    user_message = "message"
    return JsonResponse({"message": user_message})
