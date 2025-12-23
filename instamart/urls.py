from django.urls import path
from instamart.views import *
app_name = 'anything'
urlpatterns = [path('choclate/',choclate,name='choclate'),
               path('second/',second,name='second'),
               ]