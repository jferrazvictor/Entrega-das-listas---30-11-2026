# 5 - Manipulacao de notas com NumPy
import numpy as np

notas = np.array([5.5, 8.0, 4.5, 9.0, 6.5])
print("Notas originais:", notas)

# a) Inserir 7.0 no indice 2
notas = np.insert(notas, 2, 7.0)
print("Apos inserir 7.0 no indice 2:", notas)

# b) Substituir notas < 6.0 por 6.0
notas[notas < 6.0] = 6.0
print("Apos substituir notas baixas:", notas)

# c) Remover indice 4
notas = np.delete(notas, 4)
print("Apos remover indice 4:", notas)
