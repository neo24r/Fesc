# -*- coding: utf-8 -*-
"""
Created on Wed Mar 11 13:58:04 2026

@author: neo24
"""

import tkinter as tk
from tkinter import Tk, Label, Button, Entry

def sumar():
    res = float(txt1.get()) + float(txt2.get())
    txt3.delete(0, 'end')
    txt3.insert(0, res)

def restar():
    res = float(txt1.get()) - float(txt2.get())
    txt3.delete(0, 'end')
    txt3.insert(0, res)

def multiplicar():
    res = float(txt1.get()) * float(txt2.get())
    txt3.delete(0, 'end')
    txt3.insert(0, res)

def dividir():
    res = float(txt1.get()) / float(txt2.get())
    txt3.delete(0, 'end')
    txt3.insert(0, res)

def modulo():
    res = float(txt1.get()) % float(txt2.get())
    txt3.delete(0, 'end')
    txt3.insert(0, res)

vent = Tk()
vent.title("Calculadora")
vent.geometry("450x300")

# Título estilo Letrero
lbl_tit = Label(vent, text="OPERACIONES ", bg="yellow", font=("Arial", 14, "bold"))
lbl_tit.grid(row=0, column=0, columnspan=3, sticky="we", pady=10)

# Entradas
lbl1 = Label(vent, text="Primer número:", bg="yellow")
lbl1.grid(row=1, column=0, padx=10, pady=5, sticky="w")
txt1 = Entry(vent, bg="pink")
txt1.grid(row=1, column=1, padx=10, pady=5)

lbl2 = Label(vent, text="Segundo número:", bg="yellow")
lbl2.grid(row=2, column=0, padx=10, pady=5, sticky="w")
txt2 = Entry(vent, bg="pink")
txt2.grid(row=2, column=1, padx=10, pady=5)

# Botones de Operación
btn1 = Button(vent, text="Sumar", bg="purple", fg="white", width=10, command=sumar)
btn1.grid(row=3, column=0, pady=5)

btn2 = Button(vent, text="Restar", bg="purple", fg="white", width=10, command=restar)
btn2.grid(row=3, column=1, pady=5)

btn3 = Button(vent, text="Multiplicar", bg="purple", fg="white", width=10, command=multiplicar)
btn3.grid(row=3, column=2, pady=5)

btn4 = Button(vent, text="Dividir", bg="purple", fg="white", width=10, command=dividir)
btn4.grid(row=4, column=0, pady=5)

btn5 = Button(vent, text="Módulo", bg="purple", fg="white", width=10, command=modulo)
btn5.grid(row=4, column=1, pady=5)

# Resultado
lbl_res = Label(vent, text="Resultado:", bg="yellow", font=("Arial", 10, "bold"))
lbl_res.grid(row=5, column=0, pady=20, sticky="e")
txt3 = Entry(vent, bg="pink")
txt3.grid(row=5, column=1, pady=20)

vent.mainloop()