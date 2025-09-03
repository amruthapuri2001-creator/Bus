from django.urls import path
from Conductor.views import *
app_name="pk"

urlpatterns=[
    path('Cond/',Cond,name='Cond'),
]