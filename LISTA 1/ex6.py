# 6 - Sistema de Alerta de Manutencao de Frota
trajetos = [120, 150, 200, 180, 250, 300, 100, 220]
limite_revisao = 1000

def alerta_manutencao(trajetos, limite):
    km_total = 0
    dia_ultrapassou = -1
    precisa_recolher = False

    for i in range(len(trajetos)):
        km_total += trajetos[i]
        if km_total >= limite and dia_ultrapassou == -1:
            dia_ultrapassou = i
            precisa_recolher = True

    return km_total, dia_ultrapassou, precisa_recolher

km_total, dia, recolher = alerta_manutencao(trajetos, limite_revisao)
print("Trajetos diarios:", trajetos)
print("Quilometragem total:", km_total)
print("Dia que ultrapassou o limite:", dia)
print("Precisa recolher:", recolher)
