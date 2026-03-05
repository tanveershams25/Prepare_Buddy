from django.http import HttpResponse

def friend_home(request):
    return HttpResponse("Welcome to Feeling Friend!")
