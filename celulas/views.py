from django.shortcuts import render
from .models import Celula

# Create your views here.
def cadastroCelula(request):
    from pessoas.models import Lider
    
    celulas = Celula.objects.all()
    lideres = Lider.objects.all()

    if request.method == 'POST':
        if request.POST.get("novaCelula") in "True":
            nome=request.POST.get("nome")
            endereco=request.POST.get("endereco")
            liderId=request.POST.get("lider")
            liderId=Lider.objects.filter(nomeUsuario__icontains=liderId).first().id
            novaCelula=Celula(nome, 1, liderId, endereco)
        else:
            celulaId=request.POST.get("celula")
            liderId=request.POST.get("lider")
            endereco=request.POST.get("endereco")
            celulaUltima = Celula.objects.filter(id__icontains=celulaId).first()
            liderId = lideres.filter(nomeUsuario__icontains=liderId).first().id
            novaCelula=Celula(celulaUltima.nome, celulaUltima.numero+1, liderId, endereco)
            novaCelula.adicionarCelula()

    return render(request, 'celulas/cadastroCelula.html', {"celulas" : celulas, "lideres" : lideres})