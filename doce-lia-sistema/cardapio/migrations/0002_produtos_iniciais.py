from django.db import migrations


def criar_produtos_iniciais(apps, schema_editor):
    Produto = apps.get_model("cardapio", "Produto")
    Produto.objects.bulk_create(
        [
            Produto(
                nome="Bolo de pote",
                categoria="pote",
                sabores="Chocolate, ninho com morango, prestígio",
                preco="9.00",
                unidade="unidade",
            ),
            Produto(
                nome="Bolo de festa",
                categoria="festa",
                sabores="Chocolate, ninho, abacaxi com coco",
                preco="90.00",
                unidade="kg",
            ),
            Produto(
                nome="Bolo de milho",
                categoria="sao_joao",
                sabores="Tradicional",
                preco="25.00",
                unidade="unidade",
                so_sao_joao=True,
            ),
            Produto(
                nome="Canjica",
                categoria="sao_joao",
                sabores="Com canela",
                preco="12.00",
                unidade="pote de 500 ml",
                so_sao_joao=True,
            ),
            Produto(
                nome="Pé de moleque",
                categoria="sao_joao",
                sabores="Amendoim",
                preco="3.50",
                unidade="unidade",
                so_sao_joao=True,
                disponivel=False,
            ),
        ]
    )


class Migration(migrations.Migration):

    dependencies = [
        ("cardapio", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(criar_produtos_iniciais, migrations.RunPython.noop),
    ]
