from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def function1(request):
    return render(request,'hihi.html')
def function2(request):
    return render(request,'index.html')
def  add_from(request):
    return render(request,'from.html')
