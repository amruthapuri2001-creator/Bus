from django.urls import path
from Passengers.views import *
app_name='apk'
urlpatterns=[
    path('Passenger/',Passenger,name='Passenger'),
]