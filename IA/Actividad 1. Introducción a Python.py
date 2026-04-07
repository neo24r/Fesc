# -*- coding: utf-8 -*-
"""
Created on Mon Feb 16 14:27:07 2026

@author: neo24
"""

#1.	Escribir un programa que almacene el abecedario en una lista, elimine de la lista las letras 
#que ocupen posiciones múltiplos de 3, y muestre por pantalla la lista resultante.

abecedario = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
resultado = []
posicion = 1

for i in abecedario:
    if posicion % 3 != 0:
        resultado.append(i)
    posicion = posicion + 1

print("Abecedario filtrado:")
print(resultado)

#2.	Escribir un programa que pida al usuario una palabra y muestre por pantalla el número de 
#veces que contiene cada vocal.
palabra = input("Introduce una palabra: ")
palabra_minuscula = palabra.lower()

vocales = ['a', 'e', 'i', 'o', 'u']

print("Análisis de la palabra:", palabra)

for vocal in vocales:
    conteo = palabra_minuscula.count(vocal)
    print("La vocal", vocal, "aparece", conteo, "veces.")
    
    
    
    
    
    
    
    
    
    
    
    