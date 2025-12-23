from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def choclate(request):
    return HttpResponse('<h1>Dairy Milk</h1>')

def second(request):
    return render(request,'second.html')