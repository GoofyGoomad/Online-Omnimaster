from django.shortcuts import render
from django.http import JsonResponse

def ask_ai(request):
    message = "message"
    return JsonResponse({"message": message})
