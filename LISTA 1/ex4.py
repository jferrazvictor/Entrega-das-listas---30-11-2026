# 4 - Merge de Listas Ordenadas

lista_a = [1, 3, 5, 7, 9]
lista_b = [2, 4, 6, 8, 10, 12]

def merge_ordenado(lista1, lista2):
    resultado = []
    i = 0
    j = 0

    while i < len(lista1) and j < len(lista2):
        if lista1[i] <= lista2[j]:
            resultado.append(lista1[i])
            i += 1
        else:
            resultado.append(lista2[j])
            j += 1

    # adiciona o que sobrou
    while i < len(lista1):
        resultado.append(lista1[i])
        i += 1
    while j < len(lista2):
        resultado.append(lista2[j])
        j += 1

    return resultado

merged = merge_ordenado(lista_a, lista_b)
print("Lista A:", lista_a)
print("Lista B:", lista_b)
print("Lista merged:", merged)