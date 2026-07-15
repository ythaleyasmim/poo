import json
import os


ARQUIVO_PEDIDOS = "pedidos.json"


def carregar_pedidos():

    if os.path.exists(ARQUIVO_PEDIDOS):

        with open(
            ARQUIVO_PEDIDOS,
            "r",
            encoding="utf-8"
        ) as arquivo:

            return json.load(arquivo)

    return []


def salvar_pedido(
    cliente,
    pedido,
    avaliacao
):

    pedidos = carregar_pedidos()

    novo_pedido = {

        "cliente": {
            "nome": cliente.nome,
            "telefone": cliente.telefone,
            "endereco": cliente.endereco
        },

        "data": pedido.data,

        "produtos": pedido.produtos,

        "total": pedido.calcular_total(),

        "avaliacao": avaliacao
    }

    pedidos.append(
        novo_pedido
    )

    with open(
        ARQUIVO_PEDIDOS,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            pedidos,
            arquivo,
            ensure_ascii=False,
            indent=4
        )