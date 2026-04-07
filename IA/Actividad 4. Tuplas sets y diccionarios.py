# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 14:33:23 2026

@author: neo24
"""
# --- EJERCICIO 1: MESES DEL AÑO ---
meses = ("Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
         "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre")

numero = int(input("Introduce un número (1-12): "))

if (numero > 0 and numero <= len(meses)):
    print("El mes es:", meses[numero - 1])
else:
    print("Error: número no válido")


# --- EJERCICIO 2: PRODUCTO ESCALAR ---
v1 = (1, 2, 3)
v2 = (-1, 0, 2)

producto = (v1[0] * v2[0]) + (v1[1] * v2[1]) + (v1[2] * v2[2])

print("El producto escalar de", v1, "y", v2, "es:", producto)


# --- EJERCICIO 3: CRÉDITOS ---
asignaturas = {"Matemáticas": 6, "Redes": 4, "Sistemas Operativos": 5}
total = 0

for nombre in asignaturas:
    puntos = asignaturas[nombre]
    print(nombre, "tiene", puntos, "créditos")
    total = total + puntos

print("El total de créditos es:", total)


# --- EJERCICIO 4: GESTIÓN DE CLIENTES ---
clientes = {}
opcion = 0

while opcion != 6:
    print("\n1.Añadir 2.Eliminar 3.Mostrar 4.Listar todos 5.Preferentes 6.Terminar")
    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        nif = input("NIF: ")
        nom = input("Nombre: ")
        dir = input("Dirección: ")
        tel = input("Teléfono: ")
        cor = input("Correo: ")
        pref = input("¿Es preferente? (si/no): ") == "si"
        
        datos = {"nombre": nom, "dirección": dir, "teléfono": tel, "correo": cor, "preferente": pref}
        clientes[nif] = datos

    elif opcion == 2:
        nif = input("Introduce el NIF a eliminar: ")
        if nif in clientes:
            del clientes[nif]
            print("Cliente eliminado.")
        else:
            print("No existe ese NIF.")

    elif opcion == 3:
        nif = input("NIF del cliente a ver: ")
        if nif in clientes:
            print("Datos:", clientes[nif])
        else:
            print("No encontrado.")

    elif opcion == 4:
        print("LISTA DE CLIENTES:")
        for nif in clientes:
            print(nif, clientes[nif]["nombre"])

    elif opcion == 5:
        print("CLIENTES PREFERENTES:")
        for nif in clientes:
            if clientes[nif]["preferente"] == True:
                print(nif, clientes[nif]["nombre"])

print("Programa finalizado.")