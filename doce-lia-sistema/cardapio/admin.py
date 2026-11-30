from django.contrib import admin

from .models import Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("nome", "categoria", "preco", "unidade", "disponivel")
    list_filter = ("categoria", "disponivel", "so_sao_joao")
    search_fields = ("nome", "sabores")
