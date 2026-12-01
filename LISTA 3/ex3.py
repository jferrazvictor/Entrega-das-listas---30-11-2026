# 3 - Fatiamento de lista
vetor = list(range(1, 11))
print("Vetor original:", vetor)

# a) Indices pares
indices_pares = vetor[::2]
print("Elementos nos indices pares:", indices_pares)

# b) Numeros impares por valor
impares = []
for num in vetor:
    if num % 2 != 0:
        impares.append(num)
print("Numeros impares:", impares)

# c) Lista invertida sem .reverse()
invertida = vetor[::-1]
print("Lista invertida:", invertida)