# -*- coding: utf-8 -*-
"""
Created on Tue Feb 24 14:38:24 2026

@author: neo24
"""

import numpy as np
import matplotlib.pyplot as plt

# 1. f(x) = x^2 - 4x + 3
x1 = np.linspace(-2, 6, 100)
y1 = x1**2 - 4*x1 + 3

plt.figure()
plt.plot(x1, y1)
plt.title("f(x) = x^2 - 4x + 3")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid()
plt.show()

# 2. Gráfico de barras
nombres = ["Ana", "Luis", "Carlos", "Sofía", "María"]
calificaciones = [8, 7, 9, 10, 6]
colores = ["red", "blue", "green", "purple", "orange"]

plt.figure()
plt.bar(nombres, calificaciones, color=colores)
plt.title("Calificaciones de estudiantes")
plt.xlabel("Estudiantes")
plt.ylabel("Calificaciones")
plt.show()

# 3. f(x) = sin(x) + cos(x)
x2 = np.linspace(-2*np.pi, 2*np.pi, 100)
y2 = np.sin(x2) + np.cos(x2)

plt.figure()
plt.plot(x2, y2)
plt.title("f(x) = sin(x) + cos(x)")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid()
plt.show()