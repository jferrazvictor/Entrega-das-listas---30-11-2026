# 4 - Motor Grafico (Colisao)
obstaculos = [
    (10, 10, 5),
    (12, 11, 4),
    (50, 50, 3),
    (13, 9, 6),
]
jogador = (11, 10, 3)

def verificar_colisao(obstaculos, jogador):
    jog_x = jogador[0]
    jog_y = jogador[1]
    jog_raio = jogador[2]

    colidiu = False
    quantidade = 0

    for obs in obstaculos:
        obs_x = obs[0]
        obs_y = obs[1]
        obs_raio = obs[2]

        # distancia simplificada (soma das diferencas absolutas)
        distancia = abs(jog_x - obs_x) + abs(jog_y - obs_y)
        soma_raios = jog_raio + obs_raio

        if distancia < soma_raios:
            colidiu = True
            quantidade += 1

    return colidiu, quantidade

colidiu, qtd = verificar_colisao(obstaculos, jogador)
if colidiu:
    print("Impacto Detectado!")
else:
    print("Caminho Livre")
print("Quantidade de objetos atingidos:", qtd)