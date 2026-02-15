from django.shortcuts import render
from django.http import HttpResponse
#create yout views here.
def hello(request):
    return HttpResponse("Please be silent")