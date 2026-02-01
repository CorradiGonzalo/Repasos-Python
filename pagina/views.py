from django.shortcuts import render, redirect
from .models import Tema

def home_page_view(request):
    if request.method == "POST":
        nombre = request.POST.get('titulo_nuevo')
        if nombre:
            Tema.objects.create(titulo=nombre)
            return redirect('home')
    
    
    temas_db = Tema.objects.all()
    
    contexto = {
        'nombre_usuario': 'Programador Gonzalo',
        'temas_aprendidos': ['Instalacion', 'MVT', 'Templates', 'Herencia'],
        'es_premium': True
    }
    return render(request,'home.html', contexto)
