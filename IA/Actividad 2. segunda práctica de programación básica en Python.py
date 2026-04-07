# -*- coding: utf-8 -*-
"""
Created on Fri Feb 20 15:33:14 2026

@author: neo24
"""

# ==========================================
# PROYECTO: Ejercicios de Lógica en Python
# ==========================================

def ejercicio_1():
    print("1. Verificación de Tributación")
    try:
        edad = int(input("Introduce tu edad: "))
        ingresos = float(input("Introduce tus ingresos mensuales : "))
        
        if edad > 16 and ingresos >= 1000:
            print("Tienes que tributar")
        else:
            print("No tienes que tributar")
    except ValueError:
        print("Error: Por favor, introduce numeros válidos.")


def calcular_factura(cantidad, iva=21):
    total = cantidad + (cantidad * (iva / 100))
    return total


def ejercicio_3():
    print("3. Contador de Letras")
    frase = input("Introduce una frase: ")
    letra = input("Introduce la letra que quieres buscar: ")
    

    conteo = frase.lower().count(letra.lower())
    
    print(f"La letra '{letra}' aparece {conteo} veces en la frase.")


if __name__ == "__main__":
    ejercicio_1()
    
    print("2. Cálculo de IVA ")
    monto = 100
    print(f"Total con IVA por defecto (21%) sobre {monto}€: {calcular_factura(monto)}Um")
    print(f"Total con IVA reducido (10%) sobre {monto}€: {calcular_factura(monto, 10)}Um")
    
    
    ejercicio_3()