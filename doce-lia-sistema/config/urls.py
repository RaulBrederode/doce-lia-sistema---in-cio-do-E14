"""Rotas do projeto (a recepção do prédio).

admin/ e contas/ (login e logout) ficam aqui; o resto vai para os apps, pelo include.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("contas/", include("django.contrib.auth.urls")),
    path("cardapio/", include("cardapio.urls")),
    path("", include("loja.urls")),
]
