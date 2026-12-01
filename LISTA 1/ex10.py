# 10 - Decodificador de Sinais de Satelite
bits = [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0]

def decodificar_sinal(bits):
    total_pacotes = 0
    indices = []

    for i in range(len(bits) - 2):
        if bits[i] == 1 and bits[i+1] == 0 and bits[i+2] == 0:
            total_pacotes += 1
            indices.append(i)

    return total_pacotes, indices

pacotes, posicoes = decodificar_sinal(bits)
print("Bits:", bits)
print("Total de pacotes validos:", pacotes)
print("Indices onde comecam:", posicoes)
