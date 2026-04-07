# -*- coding: utf-8 -*-
"""
Created on Tue Mar 24 12:30:19 2026

@author: neo24
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
import tkinter as tk
from tkinter import messagebox, ttk
from google import genai


GENI_API_KEY = "AIzaSyC8E000QKqpKhh8cVvpi7aupuEdWV-R_3g" 
client = genai.Client(api_key=GENI_API_KEY)

def entrenar_modelo():
    """Entrena un modelo de regresión logística con datos sintéticos."""
    np.random.seed(42)
    n_samples = 1500
    horas = np.random.uniform(1, 20, n_samples)
    asistencia = np.random.uniform(50, 100, n_samples)
    tareas = np.random.uniform(0, 10, n_samples)
    
    # Lógica de aprobación: más peso a tareas y horas de estudio
    puntaje = (0.35 * horas) + (0.08 * asistencia) + (0.6 * tareas)
    aprobado = (puntaje >= 12).astype(int)
    
    X = pd.DataFrame({'horas': horas, 'asistencia': asistencia, 'tareas': tareas})
    modelo = LogisticRegression()
    modelo.fit(X, y=aprobado)
    return modelo

# Inicializar modelo de ML
modelo_lr = entrenar_modelo()

def obtener_explicacion_gemini(h, a, t, prob, resultado):
    """Consulta a la IA para dar retroalimentación pedagógica."""
    status = "APROBADO" if resultado == 1 else "REPROBADO"
    
    # Prompt optimizado para un perfil de tutor
    prompt = (
        f"Actúa como un tutor académico de informática. Un estudiante tiene los siguientes indicadores: "
        f"Horas de estudio: {h}/20, Asistencia: {a}%, Tareas: {t}/10. "
        f"El modelo predice: {status} (Probabilidad de éxito: {prob:.2%}). "
        f"Explica brevemente por qué obtuvo este resultado y da un consejo académico motivador y corto."
    )
    
    try:
        # Usamos gemini-2.0-flash, que es el modelo más estable y rápido en 2026
        response = client.models.generate_content(
            model="gemini-2.0-flash", 
            contents=prompt
        )
        return response.text
    except Exception as e:
        # Captura errores de cuota, red o API Key
        return f"Aviso de IA: No se pudo generar la explicación (Error: {str(e)})"

def predecir():
    """Lógica del botón: Predicción de ML + Llamada a Gemini."""
    try:
        # Validación de entradas
        h = float(entry_horas.get())
        a = float(entry_asistencia.get())
        t = float(entry_tareas.get())
        
        if not (1 <= h <= 20) or not (50 <= a <= 100) or not (0 <= t <= 10):
            messagebox.showwarning("Rango Inválido", "Por favor ingresa valores dentro de los límites indicados.")
            return

        # 1. Predicción con Scikit-Learn
        entrada = pd.DataFrame([[h, a, t]], columns=['horas', 'asistencia', 'tareas'])
        prediccion = modelo_lr.predict(entrada)[0]
        probabilidad = modelo_lr.predict_proba(entrada)[0][1]
        
        # Actualizar UI con el resultado de la regresión
        res_txt = "APROBADO" if prediccion == 1 else "REPROBADO"
        color = "#27ae60" if prediccion == 1 else "#c0392b"
        
        lbl_resultado_val.config(text=res_txt, foreground=color)
        lbl_prob_val.config(text=f"Confianza de la predicción: {probabilidad:.2%}")
        
        # 2. Obtener feedback de Gemini
        txt_explicacion.delete(1.0, tk.END)
        txt_explicacion.insert(tk.END, "Consultando con la IA de Google...")
        root.update() # Refrescar la ventana para mostrar el mensaje de espera
        
        explicacion_ia = obtener_explicacion_gemini(h, a, t, probabilidad, prediccion)
        
        txt_explicacion.delete(1.0, tk.END)
        txt_explicacion.insert(tk.END, explicacion_ia)

    except ValueError:
        messagebox.showerror("Error", "Ingresa valores numéricos válidos en todos los campos.")

# --- INTERFAZ GRÁFICA (Tkinter) ---
root = tk.Tk()
root.title("Predictor Académico - FES Cuautitlán")
root.geometry("550x650")
root.configure(bg="#f5f6fa")

style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 10))
style.configure("TLabel", background="#f5f6fa", font=("Segoe UI", 10))

# Título
tk.Label(root, text="Panel de Análisis de Rendimiento", font=("Segoe UI", 16, "bold"), bg="#f5f6fa", fg="#2f3640").pack(pady=20)

# Formulario
frame_form = ttk.Frame(root)
frame_form.pack(pady=10)

labels = ["Horas de estudio (1-20):", "Asistencia (50-100%):", "Tareas entregadas (0-10):"]
entries = []

for i, text in enumerate(labels):
    ttk.Label(frame_form, text=text).grid(row=i, column=0, sticky="w", pady=8, padx=5)
    e = ttk.Entry(frame_form, width=15)
    e.grid(row=i, column=1, padx=10)
    entries.append(e)

entry_horas, entry_asistencia, entry_tareas = entries

# Botón de acción
btn_analizar = tk.Button(root, text="ANALIZAR RENDIMIENTO", command=predecir, bg="#3498db", fg="white", font=("Segoe UI", 10, "bold"), padx=20, pady=10, relief="flat")
btn_analizar.pack(pady=20)

# Resultados de ML
frame_res = tk.Frame(root, bg="#f5f6fa")
frame_res.pack(fill="x", padx=40)

lbl_resultado_val = tk.Label(frame_res, text="-", font=("Segoe UI", 20, "bold"), bg="#f5f6fa")
lbl_resultado_val.pack()

lbl_prob_val = tk.Label(frame_res, text="Esperando datos...", font=("Segoe UI", 9), bg="#f5f6fa", fg="#7f8c8d")
lbl_prob_val.pack()

# Feedback de IA
tk.Label(root, text="Retroalimentación del Tutor IA:", font=("Segoe UI", 10, "italic"), bg="#f5f6fa", fg="#34495e").pack(pady=(20,0))
txt_explicacion = tk.Text(root, height=10, wrap="word", padx=15, pady=15, bg="white", font=("Segoe UI", 10), borderwidth=0)
txt_explicacion.pack(fill="both", padx=30, pady=10)

root.mainloop()