# -*- coding: utf-8 -*-
"""
Created on Mon Feb 23 15:47:34 2026

@author: neo24
"""
import numpy as np
import matplotlib.pyplot as plt

# EJERCICIO 1
A = np.random.rand(5, 5)
B = np.random.rand(5, 5)

print("Matriz A:\n", A)
print("\nMatriz B:\n", B)

if A.shape == B.shape:
    print("\nMismo tamaño")
    C = A + B
    print("\nSuma A+B:\n", C)

X = A[0, :]
Y = B[1, :]

plt.figure()
plt.plot(X, Y)
plt.show()

# EJERCICIO 2
x = np.linspace(-10, 10, 100)
y = np.cos(x)

plt.figure()
plt.plot(x, y, 'm')
plt.xlabel('x')
plt.ylabel('cos(x)')
plt.title('Función coseno')
plt.grid(True)
plt.show()

# EJERCICIO 3
M = np.random.randint(0, 11, (5, 6))
print("\nMatriz 5x6:\n", M)

# EJERCICIO 4
suma = A[:, 1] + B[:, 2]
print("\nSuma columna 2 de A + columna 3 de B:\n", suma)




