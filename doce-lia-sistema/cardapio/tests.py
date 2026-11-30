from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Produto


class ProdutoAdminTests(TestCase):
    def test_superuser_can_add_product_in_admin(self):
        user = get_user_model().objects.create_superuser(
            username="admin", email="admin@example.com", password="test-password"
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse("admin:cardapio_produto_add"),
            {
                "nome": "Bolo de cenoura",
                "categoria": "pote",
                "sabores": "Chocolate",
                "preco": "12.50",
                "unidade": "unidade",
                "disponivel": "on",
                "_save": "Salvar",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Produto.objects.filter(nome="Bolo de cenoura").exists())
        self.assertTrue(admin.site.is_registered(Produto))


class CardapioTests(TestCase):
    def setUp(self):
        Produto.objects.create(
            nome="Bolo de pote",
            categoria="pote",
            sabores="Chocolate",
            preco="9.00",
            unidade="unidade",
        )
        Produto.objects.create(
            nome="Bolo de milho",
            categoria="sao_joao",
            sabores="Tradicional",
            preco="25.00",
            unidade="unidade",
        )

    def test_cardapio_shows_products_from_database(self):
        response = self.client.get(reverse("cardapio"))

        self.assertContains(response, "Bolo de pote")
        self.assertContains(response, "Bolo de milho")

    def test_cardapio_filters_by_valid_category(self):
        response = self.client.get(reverse("cardapio"), {"categoria": "pote"})

        self.assertContains(response, "Bolo de pote")
        self.assertNotContains(response, "Bolo de milho")
