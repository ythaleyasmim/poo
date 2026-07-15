from datetime import datetime


class Pedido:

    def __init__(self):
        self.produtos = []
        self.data = datetime.now().strftime(
            "%d/%m/%Y %H:%M:%S"
        )

    def adicionar_produto(
        self,
        nome,
        quantidade,
        preco
    ):
        self.produtos.append(
            {
                "nome": nome,
                "quantidade": quantidade,
                "preco": preco
            }
        )

    def calcular_total(self):

        total = 0

        for item in self.produtos:
            total += (
                item["quantidade"]
                * item["preco"]
            )

        return total