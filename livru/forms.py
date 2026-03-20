from django import forms 
from .models import Livru

class LivruForm(forms.ModelForm):
    class Meta: 
        model = Livru
        fields = ['titulu', 'autor', 'tinan_publikasaun', 'stock']
