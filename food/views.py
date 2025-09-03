from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def biriyani(request):
    return HttpResponse('i love biriyani')

def chicken(request):
    return HttpResponse('good combination with biriyani')

