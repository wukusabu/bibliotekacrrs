from django import forms 
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User 
from django.core.exceptions import ValidationError
from django.forms import widgets

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget = forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@domain.com',
        })
    )
    naran_primeiru = forms.CharField(
        max_length=255,
        required=True,
        widget = forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'naran primeiru',
        })
    )
    naran_apelidu = forms.CharField(
        max_length=255,
        required=True,
        widget =forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'naran apelidu'
        })
    )

    class Meta:
        model = User 
        fields = ('username', 'naran_primeiru', 'naran_apelidu', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TelInput(attrs={'class': 'form-control', 'placeholder': 'username'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # aumenta placeholder ba iha password 
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Password',
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'konfirmasaun password',
        })

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('email ida nee iha ona')
        return email

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class':'form-control',
            'placeholder': 'username',
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'password',
        })