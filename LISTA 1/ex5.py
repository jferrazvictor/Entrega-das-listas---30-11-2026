# 5 - Controle de Qualidade Agricola
pesos = [120, 150, 180, 90, 200, 110, 160, 85, 170, 140]
peso_minimo = 100
peso_maximo = 180

def controle_qualidade(pesos, minimo, maximo):
    aprovados = []
    descartados = []

    for peso in pesos:
        if peso >= minimo and peso <= maximo:
            aprovados.append(peso)
        else:
            descartados.append(peso)

    porcentagem_perda = (len(descartados) / len(pesos)) * 100

    return aprovados, descartados, porcentagem_perda

aprovados, descartados, perda = controle_qualidade(pesos, peso_minimo, peso_maximo)
print("Pesos:", pesos)
print("Aprovados:", aprovados)
print("Descartados:", descartados)
print("Porcentagem de perda: {:.2f}%".format(perda))
