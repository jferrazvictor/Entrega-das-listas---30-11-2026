# 7 - Matriz 3x2 e transposta
matriz = [[1, 2], [3, 4], [5, 6]]

# a) Atualizar valor
matriz[1][0] = 99
print("Matriz atualizada:", matriz)

# b) Transposta
def transpor(matriz):
    linhas = len(matriz)
    colunas = len(matriz[0])
    transposta = []

    for j in range(colunas):
        nova_linha = []
        for i in range(linhas):
            nova_linha.append(matriz[i][j])
        transposta.append(nova_linha)

    return transposta

trans = transpor(matriz)
print("Matriz transposta:", trans)
