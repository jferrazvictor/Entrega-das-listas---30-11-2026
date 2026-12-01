# 1 - Estufa Inteligente
sensores = [
    (1, 32.0, 25.0),
    (2, 36.5, 22.0),   # temperatura alta
    (3, 30.0, 18.0),   # umidade baixa
    (4, 37.0, 15.0),   # os dois alertas
]

def monitorar_estufa(sensores):
    alertas = []
    maior_temp = sensores[0][1]
    menor_umidade = sensores[0][2]

    for sensor in sensores:
        id_sensor = sensor[0]
        temp = sensor[1]
        umidade = sensor[2]

        # atualizar maior temp e menor umidade
        if temp > maior_temp:
            maior_temp = temp
        if umidade < menor_umidade:
            menor_umidade = umidade

        # verificar se dispara alerta
        if temp > 35 or umidade < 20:
            if id_sensor not in alertas:
                alertas.append(id_sensor)

    return alertas, (maior_temp, menor_umidade)

alertas, picos = monitorar_estufa(sensores)
print("Sensores em alerta:", alertas)
print("Maior temperatura:", picos[0])
print("Menor umidade:", picos[1])
