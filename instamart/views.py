from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def milk(request):
    return HttpResponse('drinking milk is good of health')
def fivestar(request):
    return HttpResponse('eat fivestar do nothing')
