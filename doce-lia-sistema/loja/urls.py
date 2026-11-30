# Ajuda: ninguém
from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("encomenda/", views.encomenda, name="encomenda"),
    path("sobre/", views.sobre, name="sobre"),
    path("pedidos/", views.pedidos, name="pedidos"),
    path("design-system/", views.design_system, name="design_system"),
]
