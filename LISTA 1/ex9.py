# 9 - Escala Critica de Plantao Medico
disponibilidade = [
    [1, 5, 10, 15, 20],     # medico 0
    [1, 2, 10, 15, 25],     # medico 1
    [5, 10, 20, 25, 30],    # medico 2
    [1, 2, 5, 15, 20, 25],  # medico 3
]

def escala_critica(disponibilidade):
    # juntar todos os dias que aparecem
    todos_dias = []
    for medico in disponibilidade:
        for dia in medico:
            if dia not in todos_dias:
                todos_dias.append(dia)

    # contar quantos medicos tem em cada dia
    menor_cobertura = 999
    dia_critico = -1
    for dia in todos_dias:
        contagem = 0
        for medico in disponibilidade:
            if dia in medico:
                contagem += 1
        if contagem < menor_cobertura:
            menor_cobertura = contagem
            dia_critico = dia

    # achar quais medicos trabalham nesse dia
    medicos_no_dia = []
    for i in range(len(disponibilidade)):
        if dia_critico in disponibilidade[i]:
            medicos_no_dia.append(i)

    return dia_critico, medicos_no_dia

dia_crit, medicos = escala_critica(disponibilidade)
print("Dia critico:", dia_crit)
print("Medicos disponiveis nesse dia (IDs):", medicos)
