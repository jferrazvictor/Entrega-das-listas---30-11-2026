# 6 - Matriz 3x3 digitada pelo usuario
matriz = []

print("Digite os valores da matriz 3x3:")
for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input("Elemento [{}][{}]: ".format(i, j)))
        linha.append(valor)
    matriz.append(linha)

# b) Imprimir formatado
print("\nMatriz:")
for i in range(3):
    for j in range(3):
        print(matriz[i][j], end="\t")
    print()

# c) Diagonais
print("Diagonal principal:", end=" ")
for i in range(3):
    print(matriz[i][i], end=" ")
print()

print("Diagonal secundaria:", end=" ")
for i in range(3):
    print(matriz[i][2 - i], end=" ")
print()