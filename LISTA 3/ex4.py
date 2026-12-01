# 4 - NumPy array 1D
import numpy as np

# a) Array de 10 a 50 com passo 5
array = np.arange(10, 51, 5)
print("Array original:", array)

# b) Elevar ao quadrado
quadrado = array ** 2
print("Ao quadrado:", quadrado)

# c) Filtrar maiores que 500
filtrado = quadrado[quadrado > 500]
print("Valores maiores que 500:", filtrado)
