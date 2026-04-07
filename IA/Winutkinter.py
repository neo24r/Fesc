# -*- coding: utf-8 -*-
"""
Created on Tue Mar 17 14:14:53 2026

@author: neo24
"""

# -*- coding: utf-8 -*-
import pandas as pd
import tkinter as tk
from sklearn.linear_model import LinearRegression

# 1. Cargar los datos y entrenar el modelo rápido
df = pd.read_csv("WineQT.csv")
df = df.iloc[:, :-1] # quitar el Id igual que antes

X = df.drop('quality', axis=1)
y = df['quality']

modelo = LinearRegression()
modelo.fit(X, y)

# 2. Función para el botón
def predecir_calidad():
    # Sacamos los datos de los cuadros de texto
    # Hay que ponerlos en el mismo orden que el CSV
    datos = [[
        float(e1.get()), float(e2.get()), float(e3.get()), 
        float(e4.get()), float(e5.get()), float(e6.get()), 
        float(e7.get()), float(e8.get()), float(e9.get()), 
        float(e10.get()), float(e11.get())
    ]]
    
    prediccion = modelo.predict(datos)
    resultado.config(text="Resultado: " + str(round(prediccion[0], 2)))

# 3. La interfaz (Tkinter)
ventana = tk.Tk()
ventana.title("Mi Prediccion de Vinos")
ventana.geometry("300x600")

# Lista de lo que vamos a pedir (para no escribir 11 veces Label)
etiquetas = [
    "Fixed Acidity", "Volatile Acidity", "Citric Acid", "Residual Sugar",
    "Chlorides", "Free Sulfur", "Total Sulfur", "Density",
    "pH", "Sulphates", "Alcohol"
]

cuadros = []

# Un bucle simple para poner los textos y los cuadros
for texto in etiquetas:
    tk.Label(ventana, text=texto).pack()
    cuadro = tk.Entry(ventana)
    cuadro.pack()
    cuadros.append(cuadro)

# Asignamos cada cuadro a una variable e1, e2, e3... para que sea facil
e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11 = cuadros

# Boton y resultado
tk.Button(ventana, text="CALCULAR", command=predecir_calidad).pack(pady=10)
resultado = tk.Label(ventana, text="Resultado: ", font=("Arial", 12, "bold"))
resultado.pack()

ventana.mainloop()





