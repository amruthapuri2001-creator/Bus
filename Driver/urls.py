from django.urls import path
from Driver.views import *
app_name='p'

urlpatterns=[
    path('Driver/',Driver,name='Driver'),
]