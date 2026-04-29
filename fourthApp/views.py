from django.shortcuts import render

def home(request):
    return render(request, 'fourthApp/index.html')

def page(request, page):
    return render(request, f'fourthApp/{page}.html')
