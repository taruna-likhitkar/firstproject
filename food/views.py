from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def dhokla(request):
    return HttpResponse('<h1>Gujrati Dhokla </h1>')

def first(request):
    return render(request,'first.html')