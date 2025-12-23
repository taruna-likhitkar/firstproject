from django.urls import path
from food.views import *
app_name = 'something'
urlpatterns = [path('dhokla/',dhokla,name='dhokla'),
               path('first/',first,name='first'),
               ]