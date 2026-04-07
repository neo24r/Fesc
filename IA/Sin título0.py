# -*- coding: utf-8 -*-
"""
Created on Tue Mar 10 14:27:46 2026

@author: neo24
"""
from tkinter import *

def mensaje():
    print("¡Mensaje del botón ejecutado!")

ventana = Tk()

# Título de la ventana
ventana.title("Ventana de prueba")

# Redimensionar (Ancho: Sí, Alto: No)
ventana.resizable(True, False) 

# Tamaño de ventana
ventana.geometry("650x350")

# Color fondo (¡Ese color #aa6581 se ve genial!)
ventana.config(bg="#aa6581")

# Etiquetas
lb1 = Label(ventana, text="Este es el label de tkinter")
lb1.pack()

lb2 = Label(ventana, text="Este es el label de tkinter")
lb2.pack()

# Crear botón (Añadimos 'text=')
btn = Button(ventana, text="Presiona el botón", command=mensaje)
btn.pack()



# ¡No olvides el cierre!
ventana.mainloop()