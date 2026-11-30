# Ajuda: ninguém
from django.shortcuts import render

from .catalogo import CATEGORIAS, PRODUTOS


def cardapio(request):
    categoria = request.GET.get("categoria", "")
    produtos = [p for p in PRODUTOS if not categoria or p.categoria == categoria]
    return render(request, "cardapio/cardapio.html",
                  {"produtos": produtos, "categorias": CATEGORIAS, "categoria": categoria})
