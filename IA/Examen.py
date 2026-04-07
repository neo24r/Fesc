# -*- coding: utf-8 -*-
"""
Created on Wed Mar  4 13:17:27 2026

@author: neo24
"""
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
#===================Examen======================
#======Diccionarios=============
#Diccionario calificaiones
Calificaciones = {"Rodrigo": 9, "David": 8, "Kevin": 8}

# agregar nuevo usuario
Calificaciones.update({"Jesus": 9})

#actualizar calificaciones
Calificaciones.update({"David": 10})

#obtener calificaion de un estudiante
Calificaciones.get("Rodrigo")

#Mostrar promedio
Promedio=sum(Calificaciones.values()) / len(Calificaciones)

#estudiantes con calificaion mas alta y mas baja
alto = max(Calificaciones, key=Calificaciones.get)

bajo = min(Calificaciones, key=Calificaciones.get)

#===========Listas==========
lista=[1,2,3,4,5]

#agregar numero
lista.append(6)

#eliminar numero
lista.remove(2)

#ordenar numeros 
lista.sort()

#calcular promedio
promedio = sum(lista) / len(lista)

#mayor y menor
mayor = max(lista)
menor = min(lista)

#==============numpy===========
#Matriza aleatoria
matriz = np.random.randint(-5, 41, size=(7, 7))

#Matriz original
print(matriz)

#promedio tempreratura por ciudad
promedios = np.mean(matriz, axis=1)

#tempreratura mas alta para cada ciudad
maximas = np.max(matriz, axis=1)

#a farenheit
matriz_f = (matriz * 9/5) + 32

#=============matplotlib=============
semestres = ["2020-1", "2020-2", "2021-1", "2021-2", "2022-1", "2022-2"]
aprobados = [120, 150, 180, 160, 200, 220]

#grafico de barras
plt.bar(semestres, aprobados, color='lightblue', label='Estudiantes Aprobados')


#Superponer gráfico
plt.plot(semestres, aprobados, color='blue', marker='o', label='Tendencia')

#etiquetas
plt.xlabel("Semestres")
plt.ylabel("Numero de alumnos")
plt.title("Aprobados por semestre")

#Agregar cuadrícula
plt.grid(True)

#Mostrar la gráfica
plt.show()










