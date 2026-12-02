from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .models import Membro, Lider, Pastor, Administrador, Usuario
from celulas.models import Celula

# Create your views here.
def login_view(request):
    if request.method == 'POST':
        nomeUsuario=request.POST.get("usuario").strip()
        senha=request.POST.get("senha").strip()

        usuario = authenticate(request, username=nomeUsuario, password=senha)

        if usuario is not None:
            login(request, usuario)
            return redirect('dashboard')

    return render(request, 'pessoas/login.html')

def removerMembro(request):
    if request.method == 'POST':
        nome=request.POST.get("nome")
        dataNascimento=request.POST.get("dataNascimento")

        membro = Membro.procurarPorNomeDataNascimento(nome, dataNascimento)
        if membro is not None:
            membro.delete()

def removerLider(request):
    if request.method == 'POST':
        nome=request.POST.get("nome")
        dataNascimento=request.POST.get("dataNascimento")

        lider = Lider.procurarPorNomeDataNascimento(nome, dataNascimento)
        if lider is not None:
            lider.delete()

def removerPastor(request):
    if request.method == 'POST':
        nome=request.POST.get("nome")
        dataNascimento=request.POST.get("dataNascimento")

        pastor = Pastor.procurarPorNomeDataNascimento(nome, dataNascimento)
        if Pastor is not None:
            Pastor.delete()

def removerAdministrador(request):
    if request.method == 'POST':
        nome=request.POST.get("usuario")

        admnistrador = Administrador.procurarPorNome(nome)
        if admnistrador is not None:
            admnistrador.delete()

def dashboard(request):
    return render(request, 'pessoas/dashboard.html')
   
def cadastroPessoa(request):
    celulas = Celula.objects.order_by("nome", "numero")

    if request.method == 'POST':
        nome=request.POST.get("nome")
        dataNascimento=request.POST.get("dataNascimento")
        batizado = request.POST.get("batizado")
        if batizado == "sim":
            batizado = True
        else:
            batizado = False
        conversao = request.POST.get("conversao") or None
        congregacao = request.POST.get("congregacao")
        celula = request.POST.get("celula")
        dataCelula=request.POST.get("dataCelula") or None
        endereco = request.POST.get("endereco")
        numero = request.POST.get("numero")
        frequencia=0
        celula = Celula.objects.filter(nome__icontains=celula).first()
        # membro = Membro(nome=nome, dataNascimento=dataNascimento, batizado=batizado, congregacao=congregacao, celula=celula, dataCelula=dataCelula, frequencia=frequencia, endereco=endereco, telefone=numero)
        # membro.adicionarMembro()

        Membro.objects.create(nome=nome, dataNascimento=dataNascimento, batizado=batizado, congregacao=congregacao, celula=celula, dataCelula=dataCelula, frequencia=frequencia, endereco=endereco, telefone=numero)
        
    return render(request, 'pessoas/cadastroPessoa.html', {"celulas" : celulas})

def cadastroLP(request):
    celulas = Celula.objects.order_by("nome", "numero")
    def limparData(data):
        return data if data else None

    if request.method == 'POST':
        nome=request.POST.get("nome")
        dataNascimento=request.POST.get("dataNascimento") or None
        batizado = request.POST.get("batizado")
        if batizado == "sim":
            batizado = True
        else:
            batizado = False
            conversao = limparData(request.POST.get("conversao"))
            congregacao = request.POST.get("congregacao")
            celula = request.POST.get("celula") or None
            dataCelula=limparData(request.POST.get("dataCelula"))
        endereco = request.POST.get("endereco") or None
        numero = request.POST.get("numero") or None
        nomeUsuario=request.POST.get("nomeUsuario")
        senha=request.POST.get("senha")
        frequencia=0
        celula = Celula.objects.filter(nome__icontains=celula).first()
        cargo = request.POST.get("cargo")
        if not Administrador.objects.filter(nomeUsuario__icontains=nomeUsuario).exists() and not Lider.objects.filter(nomeUsuario__icontains=nomeUsuario).exists() and not Pastor.objects.filter(nomeUsuario__icontains=nomeUsuario).exists():
            if cargo == "Lider":
                Lider.objects.create(nome=nome, dataNascimento=dataNascimento, batizado=batizado, congregacao=congregacao, celula=celula, dataCelula=dataCelula, frequencia=frequencia, conversao=conversao, endereco=endereco, telefone=numero, nomeUsuario=nomeUsuario, senha=senha)
            
            else:
                Pastor.objects.create(nome=nome, dataNascimento=dataNascimento, batizado=batizado, congregacao=congregacao, celula=celula, dataCelula=dataCelula, frequencia=frequencia, conversao=conversao, endereco=endereco, telefone=numero, nomeUsuario=nomeUsuario, senha=senha)
        else:
            print("Já tem alguém com o mesmo nome de usuário")
        
    return render(request, 'pessoas/cadastroLP.html', {"celulas" : celulas})