from django.shortcuts import render, redirect, get_object_or_404
from .models import Livru
from .forms import LivruForm
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

@login_required
def lista_livru(request):
    query = request.GET.get('query')
    sort = request.GET.get('sort')
    if query:
        livru_sira = Livru.objects.filter(
            titulu__icontains=query
        )| Livru.objects.filter(
            autor__icontains=query
        )| Livru.objects.filter(
            tinan_publikasaun__icontains=query
        ) 
    else:
        livru_sira = Livru.objects.all()
    query = request.GET.get('query')
    sort = request.GET.get('sort')
    
    # sorting 
    if sort == 'tinan_publikasaun':
        livru_sira = livru_sira.order_by('tinan_publikasaun')
    elif sort == 'stock':
        livru_sira = livru_sira.order_by('stock')
    elif sort == 'titulu':
        livru_sira = livru_sira.order_by('titulu')

    # paginasaun 
    paginator = Paginator(livru_sira, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    kontestu = {
        'livru_sira': livru_sira,
        'page_obj': page_obj,
        'query': query,
        }
    
    return render(request, 'livru/lista_livru.html', kontestu)
    
@login_required
def aumenta_livru(request):
    if request.method == 'POST':
        form = LivruForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_livru')
    else: 
        form= LivruForm()
    return render(request, 'livru/aumenta_livru.html', {'form': form})
def hadia_livru(request, id):
    livru = get_object_or_404(Livru, id=id)
    if request.method == 'POST':
        form = LivruForm(request.POST, instance=livru)
        if form.is_valid():
            form.save()
            return redirect('lista_livru')

    else: 
        form = LivruForm(instance=livru)
    return render(request, 'livru/hadia_livru.html', {'form': form})

@login_required
def hamos_livru(request, id):
    livru = Livru.objects.get(id=id)
    if request.method == 'POST':
            form.delete()
            return redirect('lista_livru')
    else:
        form = LivruForm(instance=livru)
    return render(request, 'livru/hamos_livru.html', {'livru': livru})