# 5 - Imagem Digital (Pixels RGB)
pixels = [
    (255, 100, 50),
    (0, 0, 0),
    (120, 200, 80),
    (0, 0, 0),
    (60, 60, 60),
    (255, 255, 255),
    (10, 20, 30),
]

def processar_imagem(pixels):
    imagem_processada = []
    pixels_pretos = 0

    for pixel in pixels:
        r = pixel[0]
        g = pixel[1]
        b = pixel[2]

        media = (r + g + b) // 3
        imagem_processada.append(media)

        if r == 0 and g == 0 and b == 0:
            pixels_pretos += 1

    return imagem_processada, pixels_pretos

nova_imagem, pretos = processar_imagem(pixels)
print("Imagem processada (escala de cinza):", nova_imagem)
print("Quantidade de pixels pretos puros:", pretos)