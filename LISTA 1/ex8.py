# 8 - Apuracao de Urna Eletronica
votos = [1, 2, 1, 3, 0, 2, 1, 0, 3, 1, 2, 2, 0, 1, 3, 2, 1, 0, 2, 1]

def apurar_votos(votos):
    # descobrir quais ids existem
    ids = []
    for voto in votos:
        if voto not in ids:
            ids.append(voto)

    # contar votos de cada id
    resultado = []
    for id in ids:
        total = 0
        for voto in votos:
            if voto == id:
                total += 1
        resultado.append([id, total])

    # achar o vencedor (ignorando voto em branco que é 0)
    vencedor_id = -1
    maior_votos = 0
    for item in resultado:
        if item[0] != 0 and item[1] > maior_votos:
            maior_votos = item[1]
            vencedor_id = item[0]

    # calcular porcentagem de brancos
    votos_brancos = 0
    for voto in votos:
        if voto == 0:
            votos_brancos += 1
    porcentagem_brancos = (votos_brancos / len(votos)) * 100

    return resultado, vencedor_id, porcentagem_brancos

resultado_eleicao, vencedor, brancos = apurar_votos(votos)
print("Votos:", votos)
print("Resultado da eleicao:", resultado_eleicao)
print("Vencedor (ID):", vencedor)
print("Porcentagem de votos em branco: {:.2f}%".format(brancos))
