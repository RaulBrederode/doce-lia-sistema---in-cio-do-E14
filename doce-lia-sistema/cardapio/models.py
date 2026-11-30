from django.db import models

from .choices import Categoria


class Produto(models.Model):
    nome = models.CharField("nome", max_length=80)
    categoria = models.CharField("categoria", max_length=10, choices=Categoria)
    sabores = models.CharField("sabores", max_length=255)
    preco = models.DecimalField("preço", max_digits=7, decimal_places=2)
    unidade = models.CharField("unidade", max_length=50)
    so_sao_joao = models.BooleanField("só em maio e junho", default=False)
    disponivel = models.BooleanField("disponível", default=True)

    class Meta:
        ordering = ["id"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return self.nome

    def preco_formatado(self):
        return f"R$ {self.preco:.2f}".replace(".", ",")

    def nome_categoria(self):
        return self.get_categoria_display()

    def imagem(self):
        return f"img/{self.categoria}.svg"
