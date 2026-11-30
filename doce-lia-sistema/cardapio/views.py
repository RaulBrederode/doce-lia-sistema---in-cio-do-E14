# Ajuda: ninguém
from django.shortcuts import render

from .choices import Categoria
from .models import Produto


def cardapio(request):
    categoria = request.GET.get("categoria", "")
    produtos = Produto.objects.all()
    if categoria:
        produtos = produtos.filter(categoria=categoria)
    return render(request, "cardapio/cardapio.html",
                  {"produtos": produtos, "categorias": Categoria.choices, "categoria": categoria})
