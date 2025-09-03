from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Passenger(request):
    return HttpResponse('Passengers are Traveeled by Using Bus as Transport.')
