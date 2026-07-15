from gerenciar_arquivo import carregar_pedidos


def mostrar_historico():

    pedidos = carregar_pedidos()

    print("\n===== HISTÓRICO =====\n")

    faturamento = 0

    for pedido in pedidos:

        print(
            f"Cliente: {pedido['cliente']['nome']}"
        )

        print(
            f"Data: {pedido['data']}"
        )

        print(
            f"Avaliação: {pedido.get('avaliacao', 'Sem avaliação')}"
        )

        print(
            f"Total: R$ {pedido['total']:.2f}"
        )

        print("-" * 30)

        faturamento += pedido["total"]

    print(
        f"\nFaturamento total: R$ {faturamento:.2f}"
    )