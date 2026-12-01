# 3 - Concatenação Alternada: Desenvolva uma função que receba duas listas (de tamanhos possivelmente diferentes) e retorne uma única lista intercalando os elementos de ambas até o fim da menor, adicionando o restante da maior ao final.

lista1 = [1, 2, 3]
lista2 = ['a', 'b', 'c', 'd', 'e']

def concatenar_alternado(lista1, lista2):
    lista_alternada = []

    menor_tamanho = min(len(lista1), len(lista2))
    for i in range(menor_tamanho):
        lista_alternada.append(lista1[i])
        lista_alternada.append(lista2[i])

    # Adicionar o restante da maior lista
    if len(lista1) > menor_tamanho:
        lista_alternada.extend(lista1[menor_tamanho:])
    elif len(lista2) > menor_tamanho:
        lista_alternada.extend(lista2[menor_tamanho:])

    return lista_alternada

concatenada = concatenar_alternado(lista1, lista2)
print("Lista 1:", lista1)
print("Lista 2:", lista2)
print("Lista concatenada alternadamente:", concatenada)