
from django.urls import path
from .views import *

urlpatterns = [
    path('', lista_livru, name='lista_livru'),
    path('aumenta-livru/', aumenta_livru, name='aumenta_livru'),
    path('hadia/<int:id>/', hadia_livru, name='hadia_livru'),
    path('hamos/<int:id>/', hamos_livru, name='hamos_livru'),
]
