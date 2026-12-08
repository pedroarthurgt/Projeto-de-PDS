from django.shortcuts import render
from .models import Celula
from django.contrib.auth.decorators import login_required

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

@login_required(login_url='login')
def listarCelula(request):
    pesquisa=""
    if request.method=="POST":
        pesquisa=request.POST.get("pesquisa", "").strip()
    celulas = Celula.objects.all()
    if pesquisa: 
        celulas=Celula.objects.all().filter(nome__icontains=pesquisa)
    return render(request, 'celulas/listarCelula.html', {"celulas": celulas})

'''@login_required(login_url='login')
def removerMembro(request):
    if (request.method == "GET"):
        membro_id=request.GET.get("membro")
        membro=get_object_or_404(Membro, id=membro_id)
        membro.delete()
    return redirect('listarM')

@login_required(login_url='login')
def atualizarMembro(request):
    celulas = Celula.objects.order_by("nome", "numero")
    if request.method == "POST":
        nomeP = request.POST.get("nomeP")
        dataNascimentoP = request.POST.get("dataNascimentoP")
        dictMembro = {
            "nome": request.POST.get("nome"),
            "dataNascimento": request.POST.get("dataNascimento"),
            "batizado": True if request.POST.get("batizado") == "sim" else False,
            "conversao": request.POST.get("conversao"),
            "congregacao": request.POST.get("congregacao"),
            "celula": Celula.objects.filter(nome__icontains=request.POST.get("celula")).first(),
            "dataCelula": request.POST.get("dataCelula"),
            "endereco": request.POST.get("endereco"),
            "numero": request.POST.get("numero")
        }
        dictMembro = {k: v for k, v in dictMembro.items() if v!=""}
    Membro.objects.filter(nome__icontains=nomeP, dataNascimento__icontains=dataNascimentoP).update(**dictMembro)

    return render(request, 'pessoas/cadastroPessoa.html', {"celulas" : celulas})'''
