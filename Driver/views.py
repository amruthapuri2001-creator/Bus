from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Driver(request):
    return HttpResponse('Driver is the Person Who Takes The Passengers from One Place to Destination.')
