# 2 - Lista de salarios
salarios = [2500.0, 3200.0, 1800.0, 4500.0, 2100.0]

# a) Atualizar indice 2
salarios[2] = 2300.0
print("Salarios atualizados:", salarios)

# b) Buscar salario
busca = float(input("Digite um salario para buscar: "))
if busca in salarios:
    print("Salario encontrado!")
    # c) Remover
    salarios.remove(busca)
    print("Salario removido. Lista:", salarios)
else:
    print("Salario nao encontrado na lista.")

# d) Pop do ultimo elemento
removido = salarios.pop()
print("Elemento removido com pop:", removido)
print("Lista final:", salarios)
