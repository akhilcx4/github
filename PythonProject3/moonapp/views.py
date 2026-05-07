from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def function1(request):
    return HttpResponse("hello world")