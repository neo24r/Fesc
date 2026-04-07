# -*- coding: utf-8 -*-
"""
Created on Wed Mar 18 13:22:36 2026

@author: neo24
"""

#Regresion logitsica
import os
import threading
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

from google import genai
 
API_KEY="AIzaSyDu_hSc6N27uokdYo20J8ublNEBsWtpOG0"


def crear_dataset():
    datos= [
    #positivos
    ("La clase estuvo muy clara y entendi todo", "Positivo"),
    ("Me gusto mucho la explicacion del prodfesor", "Positivo"),
    ("El curso es excelente y muy util", "Positivo"),
    ("Aprendi bastante con los ejercicicos", "Positivo"),
    ("La actividad fue interesante y divertida", "Positivo"),
    ("El contenido esta muy bien explicado", "Positivo"),
    ("La plataforma funciona muy bien", "Positivo"),
    ("Me sineto motivado para seguir aprendiendo", "Positivo"),
    ("Las practicas me ayudaron muchissimo", "Positivo"),
    ("Todo estuvo muy bien organizado", "Positivo"),
    
    #negativos
    ("No entendi nada de la clase", "Negativo"),
    ("La explicacion fue muy confusa", "Negativo"),
    ("El sistema falla mucho", "Negativo"),
    ("La actividad fue aburrida y complicada", "Negativo"),
    ("No me gusto el curso", "Negativo"),
    ("Los ejercicico fueron demasiado dificiles", "Negativo"),
    ("La plataforma es lenta y se traba", "Negativo"),
    ("Estoy frustado por queno aprendi", "Negativo"),
    ("El tema esta mal explicado", "Negativo"),
    ("No funciono la practica", "Negativo"),
    
    #neutrales
    ("La clase fue hoy en la mañana", "Neutral"),
    ("Entregue la tarea en la plataforma", "Neutral"),
    ("El examen sera el viernes", "Neutral"),
    ("Revise el material del curso", "Neutral"),
    ("El profesor dejo una actividad", "Neutral"),
    ("Hoy tuvimos laboratorios", "Neutral"),
    ("Subi mi archivo al sistema", "Neutral"),
    ("La sesion duro dos horas", "Neutral"),
    ("Hay una tarea pendiente", "Neutral"),
    ("Lei las instrucciones del ejercicio", "Neutral"),
   
    ]
    
    df=pd.DataFrame(datos, columns=["texto","etiqueta"])
    return df

class ClasificadorComentarios:
    def _init_(self):
        self.modelo=Pipeline([
            ("tfidf",TfidfVectorizer(lowercase=True, stop_words=None)),
            ("clf",LogisticRegression(max_iter=1000))
            ])
        self.esta_entrenado=False
        self.reporte=""
        self.accuracy = None
    def entrenar(self,df):
        X = df["texto"]
        y = df["etiqueta"]
        
        X_train, X_test, y_train, y_test= train_test_split(
            X,y,
            test_size=0.25,
            random_state=42,
            stratify=y
            )
        self.modelo_fit(X_train, y_train)
        
        y_pred = self.modelo.predict(X_test)
        self.accuracy = accuracy_score(y_test, y_pred)
        self.reporte=classification_report(y_test, y_pred, digits=4)
        self.esta_entrenado=True
        
        return self.accuracy, self.reporte
    
    def predecir(self, texto):
        if not self.esta_entrenado:
            raise ValueError("El modelo aun no a sido entrenado")
            
        pred = self.modelo.predict([texto])[0]
        probs = self.modelo.predict_proba([texto])[0]
        clases = self.modelo.classes_
        
        resultados = {clase: float(prob) for clase, prob in zip (clases, probs)}
        confianza = max(resultados.values())
        
        return pred, resultados, confianza
    
    
def explicar_con_gemini(texto, prediccion, probabilidades):
    if not API_KEY:
        return(
            "No se encontro la Api key de Gemini.\n\n"
            "Coloca la clave en la variable API_KEY o en la variable de entorno GEMINI_API_KEY")
    try:
        client = genai.Client(api_key=API_KEY)
        
        prompt = f"""
Eres un asistente experto en analisis educativo.

Tengo un modelo de machine learning que clasifico el siguiente comentario:
    Texto:"{texto}"
Prediccion del modelo: {prediccion}

Probabilidades aproximadas:
    {probabilidades}
    
Tu tarea:
    1.Explicar por que ese comentario puede prertenecer a esa categoria.
    2. Haz una explicacion breve, clara y en español.
    3.Sugiere una aplicacion pedagogica si el comentario es negativo.
    4.No inventes datos tecnicos no proporcionados.
"""

        response =client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt)
        if hasattr(response,"text") and response.text:
            return response.text.strip()
        
        return "Gemini no devolvio texto"
    
    except Exception as e:
        return f"Error al conectar con Gemini:\n{str(e)}"
    
    class App:
        def _init_(self,root):
            self.root =root
            self.root.title("Proyecto ML + Gemini | Clasificador de comentarios")
            self.root.geometry("950x700")
            self.root.configure(bg="#f4f6f8")
            self.Clasificador= ClasificadorComentarios()
            self.df = crear_dataset()
            self.crear_widgets()
            
    def crear_widgets(self):
        titulo =tk.Label(
            self.root,
            text="Clasificador de comentarios estudioantes",
            font=("Arial", 18,"bold"),
            bg="#f4f6f8",
            fg="1f2d3d"
        )
        titulo.pack(pady=10)
        
        subtitulo =tk.Label(
            self.root,
            text="Machine Learning con scikit-learn + explicacion Gemini",
            font=("Arial", 11),
            bg="#f4f6f8",
            fg="445566"
        )
        subtitulo.pack(pady=2)
        
        frame = tk.Frame(self.root, bg="f4f6f8")
        frame.pack(fill="both",expand=True,padx=15, pady=10)
        
        lbl_texto= tk.Label(
            frame,
            text="Escribe un comentario",
            font=("Arial", 12, "bold"),
            bg="#f4f6f8"
        )
        lbl_texto.pack(anchor="W")
        
        self.txt_entrada=scrolledtext.ScrolledText(frame, height=6, font=("Arial",11))
        self.txt_entrada.pack(fill="x",pady=5)
        
        frame_botones=tk.Frame(frame, bg="f4f6f8")
        frame_botones.pack(fill="x", pady=10)
        
        btn_entrenar = ttk.Button(frame_botones, text="Entrenar modelo",
                                  command=self.entrenar_modelo)
        btn_entrenar.grid(row=0, column=0, padx=5, pady=5)
        
        btn_predecir = ttk.Button(frame_botones, text="Predecir",
                                  command=self.predecir_texto)
        btn_predecir.grid(row=0, column=1, padx=5, pady=5)
        
        btn_gemini = ttk.Button(frame_botones, text="Explicar con gemini",
                                command=self.explicar_texto)
        btn_gemini.grid(row=0, column=2, padx=5, pady=5)
        
        btn_ejemplo = ttk.Button(frame_botones, text="Cargar ejemplo",
                                 command=self.cargar_ejemplo)
        btn_ejemplo.grid(row=0, column=3, padx=5, pady=5)
        
        btn_limpiar = ttk.Button(frame_botones, text="Limpiar",
                                 command=self.limpiar_todo)
        btn_limpiar.grid(row=0, column=4, padx=5, pady=5)
        
        lbl_resultado = tk.Label(
            frame,
            text="Resultado d ela prediccion",
            font=("Arial", 12, "bold"),
            bg="f4f6f8"
            )
        lbl_resultado.pack(anchor="w", pady=(15,0))
        
        self.txt_resultado = scrolledtext.ScrolledText(frame, height=10, 
                                                       font=("Consolas", 10))
        self.txt_resultado.pack(fill="both",expand=False, pady=5)
        
        lbl_gemini = tk.Label(
            frame,
            text="Explicacion generada por gemini",
            font=("Arial", 12, "bold"),
            bg="f4f6f8"
            )
        lbl_gemini.pack(anchor="w", pady=(15,0))
        
        self.txt_gemini = scrolledtext.ScrolledText(frame, height=12, 
                                                       font=("Arial", 11))
        self.txt_gemini.pack(fill="both",expand=False, pady=5)
        
        self.lbl_estado = tk.Label(
            self.root,
            text="Estado: Listo",
            font=("Arial", 10),
            bg="#dde7f0",
            ancho="w"
        )
        self.lbl_estado.pack(fill="x", side="bottom")
        self.ultima_prediccion = None
        self.ultimas_probabilidades= None

    def set_estado(self, texto):
        self.lbl_estado.config(text=f"Estado: {texto}")

    def entrenar_modelo(self):
        try:
            acc, rep= self.Clasificador.entrenar(self,df)
            
            salida= (
                "Modelo entrenado correctamente\n"
                f"Accuracy: {acc:.4f}\n\n "
                "Reporte de clasificacion: \n"
                f"{rep}\n"
            )
            self.txt_resultado.delete("1.0", tk.END)
            
            self.txt_resultado.insert(tk.END, salida)
            
            self.set_estado("modelo entrenado")
            messagebox.showinfo("Exito", "El modelo se entreno correctamente")
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo entrenar el modelo:\n{str(e)}")
            
            self.set_estado("error al entrenar")
            
        def predecir_texto(self):
            texto = self.txt_entrada.get("1.0", tk.END).strip()
            
            if not texto:
                messagebox.showwarning("Aviso","Escribe un comentario antes de predecir")
                return
            if not self.Clasificador.esta_entrenado:
                messagebox.showwarning("Aviso","Primero debes entrenar el modelo")
                return
            try:
                pred, probs, confianza= self.Clasificador.predecir(texto)
                self.ultima_prediccion=pred
                self.ultimas_probabilidades=probs
                
                salida=[
                    "RESULTADO DE PREDICCION",
                    f"Texto: {texto}",
                    f"Clase predicha: {pred}",
                    f"Confianza maxima {confianza:.4f}",
                    "",
                    "Probabilidades por clase:"
                ]
                for clase,prob in probs.tems():
                    salida.append(f"  -{clase}: {prob:.4f}")
                    
                self.txt_resultado.delete("1.0", tk.END)
                
                self.txt_resultado.insert(tk.END,"\n".join(salida))
                self.set_estado("prediccion realizada")
                
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo realizar la prediccion:\n{str(e)}")
                self.set_estado("error en prediccion")
                
            def explicar_texto(self):
                texto = self.txt_entrada.get("1.0", tk.END).strip()
                
                if not texto:
                    messagebox.showwarning("Aviso", "Escribir comentario")
                    return
                if not self.Clasificador.esta_entrenado:
                    messagebox.showwarning("Aviso","Primero entrena el modelo")
                    return
            if self.ultima_prediccion is None or self.ultimas_probabilidades is None:
                try:
                    pred, probs, _=self.Clasificador.predecir(texto)
                    self.ultima_prediccion=pred
                    self.ultimas_probabilidades=probs
                except Exception as e:
                    messagebox.showerror("Error",
                                         "N o se pudo generar la prediccion previa:\n{str(e)}")
                    return
                self.txt_gemini.delete("1.0", tk.END)
                self.txt_gemini.insert(tk.END, "Consultando Gemini...\n")
                self.set_estado("consultando gemini")
                
            
                
        
                   
        
    
    