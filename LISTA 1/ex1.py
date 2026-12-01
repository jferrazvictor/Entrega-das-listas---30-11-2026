# 1  -  Média  Móvel:  Escreva  uma  função  que  receba  uma  lista  de  números  e  um  número  inteiro k (tamanho da janela). A função deve retornar uma lista com as médias de cada sublista contígua de tamanho k. 

numeros = [10, 20, 30, 40, 50, 60, 70]
k = 3

def media_movel(lista, k):
    medias = []
    for i in range(len(lista) - k + 1):
        soma = 0
        for j in range(i, i + k):
            soma += lista[j]
        media = soma / k
        medias.append(media)
    return medias

resultado = media_movel(numeros, k)
print("Lista original:", numeros)
print("Janela k:", k)
print("Medias moveis:", resultado)