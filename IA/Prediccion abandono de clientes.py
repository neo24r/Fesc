# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 13:46:37 2026

@author: neo24
"""
import tkinter as tk
from tkinter import messagebox, scrolledtext
import requests
from sklearn.linear_model import LogisticRegression
import numpy as np

# --- CONFIGURACIÓN DE GROQ ---
GROQ_API_KEY = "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"
URL_GROQ = "https://api.groq.com/openai/v1/chat/completions"

# --- 1. ENTRENAMIENTO DEL MODELO DE ML ---
X_train = np.array([
    [12, 50, 0, 40], [2, 80, 5, 5], [24, 40, 1, 30], 
    [1, 95, 10, 2], [36, 30, 0, 50], [5, 70, 4, 10],
    [48, 20, 0, 60], [3, 100, 8, 1]
])
y_train = np.array([0, 1, 0, 1, 0, 1, 0, 1]) 

modelo = LogisticRegression()
modelo.fit(X_train, y_train)

# --- 2. LÓGICA DE LA IA (GROQ) ---
def obtener_analisis_ia(estado, datos):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    prompt = f"""
    Eres un experto analista comercial. Un cliente tiene un estado de: {estado}.
    Datos técnicos:
    - Meses de antigüedad: {datos[0]}
    - Pago mensual: {datos[1]} USD
    - Quejas: {datos[2]}
    - Horas de uso: {datos[3]}
    
    Escribe un reporte breve en ESPAÑOL con:
    1. Explicación del riesgo.
    2. Nivel de urgencia.
    3. Una estrategia para que no se vaya.
    """
    
    # Hemos actualizado el nombre del modelo a uno más estándar
    data = {
        "model": "llama-3.1-8b-instant", 
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
        
    try:
        response = requests.post(URL_GROQ, headers=headers, json=data)
        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        else:
            # Esto nos dirá qué está mal exactamente (ej: Model not found)
            error_info = response.json()
            return f"Error de API {response.status_code}: {error_info.get('error', {}).get('message', 'Error desconocido')}"
    except Exception as e:
        return f"Error de conexión: {str(e)}"

def ejecutar_prediccion():
    try:
        # Leer datos de la interfaz
        m = float(entry_meses.get())
        p = float(entry_pago.get())
        q = float(entry_quejas.get())
        h = float(entry_horas.get())
        
        # Predicción ML
        input_data = np.array([[m, p, q, h]])
        pred = modelo.predict(input_data)[0]
        estado_txt = "EN RIESGO DE ABANDONO" if pred == 1 else "CLIENTE ESTABLE"
        
        # Consultar IA
        reporte = obtener_analisis_ia(estado_txt, [m, p, q, h])
        
        # Mostrar resultados en el cuadro de texto
        txt_display.config(state=tk.NORMAL) # Habilitar escritura
        txt_display.delete(1.0, tk.END)
        txt_display.insert(tk.END, f"ESTADO: {estado_txt}\n")
        txt_display.insert(tk.END, "="*45 + "\n")
        txt_display.insert(tk.END, reporte)
        txt_display.config(state=tk.DISABLED) # Deshabilitar para que no se borre accidentalmente
        
    except ValueError:
        messagebox.showwarning("Atención", "Por favor ingresa solo números en los campos.")

# --- 3. INTERFAZ GRÁFICA ---
ventana = tk.Tk()
ventana.title("Analizador de Churn (Groq Llama 3.1)")
ventana.geometry("520x700")

main_frame = tk.Frame(ventana)
main_frame.pack(padx=20, pady=20)

tk.Label(main_frame, text="--- Análisis de Clientes ---", font=("Arial", 14, "bold")).pack(pady=10)

# Diccionario para crear los campos más rápido
labels = ["Meses de antigüedad:", "Pago mensual ($):", "Número de quejas:", "Uso semanal (horas):"]
entries = []

for label_text in labels:
    tk.Label(main_frame, text=label_text).pack()
    ent = tk.Entry(main_frame, width=30)
    ent.pack(pady=5)
    entries.append(ent)

# Asignamos las entradas a variables fáciles de usar
entry_meses, entry_pago, entry_quejas, entry_horas = entries

btn = tk.Button(main_frame, text="ANALIZAR CON IA", command=ejecutar_prediccion, 
                bg="#2ecc71", fg="white", font=("Arial", 11, "bold"), width=25, height=2)
btn.pack(pady=20)

txt_display = scrolledtext.ScrolledText(main_frame, width=55, height=18, font=("Segoe UI", 10), state=tk.DISABLED)
txt_display.pack()

ventana.mainloop()