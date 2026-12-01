# 1 - Cadastro de numeros inteiros
n = int(input("Quantos numeros deseja cadastrar? "))
numeros = []

for i in range(n):
    num = int(input("Digite o {}o numero: ".format(i + 1)))
    numeros.append(num)

# achar maior e menor
maior = numeros[0]
menor = numeros[0]
soma = 0
pares = 0

for num in numeros:
    if num > maior:
        maior = num
    if num < menor:
        menor = num
    soma += num
    if num % 2 == 0:
        pares += 1

media = soma / len(numeros)

print("Maior valor:", maior)
print("Menor valor:", menor)
print("Media aritmetica:", media)
print("Quantidade de pares:", pares)