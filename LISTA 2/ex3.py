# 3 - Sistema de Caixa (Recibo)
carrinho = [
    ("PROD001", 3, 25.90),
    ("PROD002", 1, 150.00),
    ("PROD003", 5, 12.50),
    ("PROD004", 2, 89.90),
]

def calcular_nota(carrinho):
    total_compra = 0
    item_mais_caro = None
    maior_valor = 0

    for item in carrinho:
        codigo = item[0]
        qtd = item[1]
        preco = item[2]

        valor_item = qtd * preco
        total_compra += valor_item

        if valor_item > maior_valor:
            maior_valor = valor_item
            item_mais_caro = (codigo, valor_item)

    return total_compra, item_mais_caro

total, mais_caro = calcular_nota(carrinho)
print("Valor total da nota fiscal: R$ {:.2f}".format(total))
print("Produto mais caro:", mais_caro[0], "- R$ {:.2f}".format(mais_caro[1]))
