# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 14:00:13 2026

@author: neo24
"""
import tkinter as tk
from tkinter import messagebox, scrolledtext
from PIL import Image, ImageTk
import requests
from sklearn.linear_model import LogisticRegression
import numpy as np

GROQ_API_KEY = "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"
URL_GROQ = "https://api.groq.com/openai/v1/chat/completions"

X_train = np.array([
    [12, 50, 0, 40], [2, 80, 5, 5], [24, 40, 1, 30], 
    [1, 95, 10, 2], [36, 30, 0, 50], [5, 70, 4, 10],
    [48, 20, 0, 60], [3, 100, 8, 1] 
])
y_train = np.array([0, 1, 0, 1, 0, 1, 0, 1]) 
modelo = LogisticRegression().fit(X_train, y_train)

def obtener_analisis_ia(estado, datos):
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    prompt = f"Explica brevemente por qué un cliente con {datos[2]} quejas y {datos[0]} meses de antigüedad está en estado: {estado}. Dame consejos comerciales rápidos."
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.5
    }
    try:
        response = requests.post(URL_GROQ, headers=headers, json=data)
        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        else:
            return f"Error en la IA (Código {response.status_code})."
    except:
        return "Error de conexión con el servidor de IA."

def analizar():
    try:
        vals = [float(e.get()) for e in entries]
        
        pred = modelo.predict([vals])[0]
        estado_txt = "RIESGO DE ABANDONO" if pred == 1 else "CLIENTE ESTABLE"
        color_txt = "red" if pred == 1 else "green"
        
        lbl_resultado_estado.config(text=f"ESTADO: {estado_txt}", fg=color_txt)
        
        reporte = obtener_analisis_ia(estado_txt, vals)
        
        txt_display.config(state=tk.NORMAL)
        txt_display.delete(1.0, tk.END)
        txt_display.insert(tk.END, reporte)
        txt_display.config(state=tk.DISABLED)
        
    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa números válidos. Borra el ejemplo si vas a poner tus propios datos.")

root = tk.Tk()
root.title("Predictor de Churn con Ejemplos")
root.geometry("450x780")

try:
    img_perro = Image.open("perro.png")
    img_perro = img_perro.resize((100, 100), Image.LANCZOS)
    render = ImageTk.PhotoImage(img_perro)
    lbl_img = tk.Label(root, image=render)
    lbl_img.image = render
    lbl_img.pack(pady=10)
except:
    tk.Label(root, text="[Imagen perro.png]", fg="gray").pack(pady=10)

tk.Label(root, text="Panel de Datos del Cliente", font=("Arial", 12, "bold")).pack()

datos_config = [
    ("Meses Antigüedad:", "24"),
    ("Pago Mensual ($):", "45.5"),
    ("Número de Quejas:", "0"),
    ("Uso Semanal (Hrs):", "35")
]

entries = []

for texto, ejemplo in datos_config:
    tk.Label(root, text=texto).pack(pady=(5, 0))
    entry = tk.Entry(root, width=25, justify='center')
    entry.insert(0, ejemplo) 
    entry.pack()
    entries.append(entry)

btn_analizar = tk.Button(root, text="Analizar Cliente", command=analizar, height=2, width=20, bg="#E1E1E1")
btn_analizar.pack(pady=20)

lbl_resultado_estado = tk.Label(root, text="ESTADO: Esperando datos...", font=("Arial", 10, "bold"))
lbl_resultado_estado.pack()

txt_display = scrolledtext.ScrolledText(root, width=50, height=15, font=("Arial", 9), state=tk.DISABLED)
txt_display.pack(pady=10)

root.mainloop()