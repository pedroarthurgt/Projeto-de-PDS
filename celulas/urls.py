from django.urls import path, include
from . import views

urlpatterns = [
    path('cadastroCelula', views.cadastroCelula, name="cadastroC"),
    path('listarCelula', views.listarCelula, name="listarC")
]