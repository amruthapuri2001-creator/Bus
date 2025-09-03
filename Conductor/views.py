from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Cond(request):
    return HttpResponse('Conductor is the Person Who Give Tickets to Passengers.')
