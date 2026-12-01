# 10 - Sistema Academico com NumPy
notas_alunos = np.array([
    [5.0, 7.5, 6.0],
    [8.0, 9.0, 4.0],
    [3.5, 5.0, 6.5],
    [7.0, 6.0, 8.5]
])

print("Notas dos alunos:")
print(notas_alunos)

# a) Media de cada aluno
medias = np.mean(notas_alunos, axis=1)
for i in range(len(medias)):
    print("Aluno {}: media = {:.2f}".format(i + 1, medias[i]))

# b) Avaliacao com maior media
medias_avaliacoes = np.mean(notas_alunos, axis=0)
melhor_avaliacao = np.argmax(medias_avaliacoes)
print("Avaliacao com maior media: Avaliacao", melhor_avaliacao + 1)

# c) Reajuste - notas < 6.0 viram 6.0
notas_alunos[notas_alunos < 6.0] = 6.0
print("Notas apos reajuste:")
print(notas_alunos)

# d) Remover ultima coluna
notas_alunos = np.delete(notas_alunos, 2, axis=1)
print("Notas sem a Avaliacao 3:")
print(notas_alunos)
