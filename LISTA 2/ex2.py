# 2 - Servico de Streaming
catalogo = [
    ("Matrix", 1999, "Acao", 8.7),
    ("Interestelar", 2014, "Ficcao", 9.0),
    ("John Wick", 2014, "Acao", 7.5),
    ("Vingadores", 2012, "Acao", 10.0),
    ("Duna", 2021, "Ficcao", 8.5),
    ("Rambo", 1982, "Acao", 6.5),
]

genero_alvo = "Acao"
nota_corte = 7.0

def filtrar_catalogo(catalogo, genero, nota_minima):
    filmes_aprovados = []
    filme_mais_antigo = None

    for filme in catalogo:
        titulo = filme[0]
        ano = filme[1]
        genero_filme = filme[2]
        nota = filme[3]

        if genero_filme == genero and nota >= nota_minima:
            filmes_aprovados.append(titulo)

            if filme_mais_antigo == None or ano < filme_mais_antigo[1]:
                filme_mais_antigo = (titulo, ano)

    return filmes_aprovados, filme_mais_antigo

aprovados, mais_antigo = filtrar_catalogo(catalogo, genero_alvo, nota_corte)
print("Filmes aprovados:", aprovados)
print("Filme mais antigo filtrado:", mais_antigo[0], "-", mais_antigo[1])
