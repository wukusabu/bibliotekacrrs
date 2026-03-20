
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

from .forms import CustomUserCreationForm, CustomAuthenticationForm

def registu(request):
    if request.method == 'POST': 
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'registu ho susesu')
            return redirect('login')
        else: 
            messages.error(request, 'falla atu registu')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/registu.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

        # validasaun atu field username ka password labele mamuk 
        #if not username or not password:
         #   messages.error(request, 'labele husik mamuk field')
          #  return render(request, 'accounts/login.html')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'bemvindu {user.username}!')
            return redirect('lista_livru')
        else:
            messages.error(request, 'username ka password sei sala')
    else:
        form = CustomAuthenticationForm()
   
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'logout ho susesu')
        return redirect('login')

    return render(request, 'accounts/logout.html')

#def logout_view(request):
#   if request.method == 'POST':
#        logout(request)
#        messages.success(request, 'logout ho susesu')
#        return redirect('login')  # atau redirect('home')
#    return redirect('home')  # atau render halaman konfirmasi dengan form POST