from django.http import JsonResponse
from .chatbot import chatbot

def get_response(request):
    user_input = request.GET.get('message')
    response = str(chatbot.get_response(user_input)) if user_input else "Please type a message."
    return JsonResponse({'response': response})
