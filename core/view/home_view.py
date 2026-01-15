from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Welcome to Home API",
        "status": "OK"
    })