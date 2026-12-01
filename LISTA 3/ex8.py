# 8 - NumPy matriz 4x4 aleatoria
import numpy as np

matriz_np = np.random.randint(10, 100, size=(4, 4))
print("Matriz 4x4:")
print(matriz_np)

# b) Soma de cada linha e media de cada coluna
soma_linhas = np.sum(matriz_np, axis=1)
media_colunas = np.mean(matriz_np, axis=0)
print("Soma de cada linha:", soma_linhas)
print("Media de cada coluna:", media_colunas)

# c) Reshape 4x4 para 2x8
reshape = matriz_np.reshape(2, 8)
print("Matriz 2x8:")
print(reshape)
