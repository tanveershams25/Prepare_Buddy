from django.shortcuts import render

def show_result(request):
    return render(request, 'interview/show_result.html')
