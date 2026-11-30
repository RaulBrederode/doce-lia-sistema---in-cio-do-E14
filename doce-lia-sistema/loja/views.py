# Ajuda: ninguém
from datetime import date, timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from cardapio.catalogo import ZONAS
from cardapio.models import Produto


def inicio(request):
    destaques = Produto.objects.filter(disponivel=True)[:3]
    return render(request, "loja/inicio.html", {"destaques": destaques})


def encomenda(request):
    """Mostra o formulário (GET) e confere o pedido (POST).

    Ainda NÃO grava: a encomenda vai para o banco no Encontro 18.
    """
    contexto = {"produtos": Produto.objects.filter(disponivel=True), "zonas": ZONAS,
                "amanha": (date.today() + timedelta(days=1)).isoformat()}
    if request.method == "POST":
        contexto["recebido"] = {
            "nome": request.POST.get("nome", "").strip(),
            "produto": request.POST.get("produto", ""),
            "quantidade": request.POST.get("quantidade", ""),
            "data": request.POST.get("data", ""),
            "forma": request.POST.get("forma", ""),
        }
    return render(request, "loja/encomenda.html", contexto)


def sobre(request):
    return render(request, "loja/sobre.html")


@login_required
def pedidos(request):
    """Área da Dona Lia: só entra quem fez login. A lista vem do banco no Encontro 18."""
    return render(request, "loja/pedidos.html", {"pedidos": []})


def design_system(request):
    return render(request, "loja/design_system.html")
