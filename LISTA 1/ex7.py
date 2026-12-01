# 7 - Analise de Turbulencia em Voo
altitudes = [10000, 10200, 9600, 9500, 10100, 9400, 10300, 9700]

def analise_turbulencia(altitudes):
    teve_turbulencia = False
    maior_queda = 0

    for i in range(1, len(altitudes)):
        queda = altitudes[i - 1] - altitudes[i]
        if queda > maior_queda:
            maior_queda = queda
        if queda > 500:
            teve_turbulencia = True

    return teve_turbulencia, maior_queda

turbulencia, queda_max = analise_turbulencia(altitudes)
print("Altitudes registradas:", altitudes)
print("Houve turbulencia severa:", turbulencia)
print("Maior queda registrada:", queda_max, "metros")
