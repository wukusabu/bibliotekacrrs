from django.urls import path 
from . views import *

urlpatterns = [
    path('registu/', registu, name='registu'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]