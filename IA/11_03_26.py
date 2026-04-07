# -*- coding: utf-8 -*-
"""
Created on Wed Mar 11 13:28:00 2026

@author: neo24
"""

import tkinter as tk
from tkinter import Tk, Label, Button, Entry

def sumar():
    # Es bueno usar try/except por si el usuario deja el campo vacío o escribe letras
    try:
        n1 = txt1.get()
        n2 = txt2.get()
        resultado = float(n1) + float(n2)
        txt3.delete(0, 'end')
        txt3.insert(0, resultado)
    except ValueError:
        txt3.delete(0, 'end')
        txt3.insert(0, "Error")

vent = Tk()
vent.title("Ejemplo usando place")
vent.geometry("400x200") # Ajusté un poco el tamaño para que se vea mejor

# Primer número
lbl1 = Label(vent, text="Introduce el primer número", bg="Yellow")
lbl1.place(x=10, y=10, width=200, height=30)

txt1 = Entry(vent, bg="pink")
txt1.place(x=220, y=10, width=50, height=30)

# Segundo número (Corregí la posición Y para que no se encime con el primero)
lbl2 = Label(vent, text="Introduce el segundo número", bg="Yellow")
lbl2.place(x=10, y=50, width=200, height=30)

txt2 = Entry(vent, bg="pink")
txt2.place(x=220, y=50, width=50, height=30)

# Botón sumar
btn1 = Button(vent, text="Sumar", bg="purple", fg="white", command=sumar)
btn1.place(x=100, y=100, width=80, height=30)

# Resultado (Corregí los errores de escritura aquí)
txt3 = Entry(vent, bg="pink")
txt3.place(x=200, y=100, width=80, height=30)


#lbl1.pack()
#txt1.pack(pady=6)
#lbl2.pack(pady=6)
#txt2.pack(pady=6)
#txt3.pack(pady=6)
#btn1.pack(pady=6)

lbl1.grid(row=0, column=0, padx=6,pady=6)
txt1.grid(row=0, column=1, padx=6,pady=6)
lbl2.grid(row=1,column=0, padx=6,pady=6)
txt2.grid(row=1, column=1, padx=6,pady=6)
btn1.grid(row=1, column=2, padx=6,pady=6)
txt3.grid(row=2, column=1, padx=6,pady=6)



vent.mainloop()








