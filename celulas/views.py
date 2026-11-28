from django.shortcuts import render
from .models import Celula

# Create your views here.
def multiplicarCelula(self):
    celula = Celula(self.nome, self.numero+1, self.lider)
    celula.save()
    return celula

def cadastroCelula(request):
    if request.method == 'POST':
        nome=request.POST.get("nome")
        celula = request.POST.get("celula")
        endereco = request.POST.get("endereco")
        celula = Celula.criar(nome, celula, endereco)
        celula.adicionarCelula()
        
    return render(request, 'celulas/cadastroCelula.html')