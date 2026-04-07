# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 13:45:27 2026

@author: neo24
"""
#=================TUPLAS
t =('a','b','c','d')
print(type(t))

t1='a'
print(t1)

tu=tuple()

t3=('A',)+t[1:]

#===========sets
set1={1,2,3,4, "Mayte",1,2,5,10}

#Agregar elemengtos a los sets

set1.add("Ejemplo")

#agregar mas de un elemento al set
set1.update(["a","b","True","False"])

#Eliminar datos
set1.discard("Ejemplo")

#=============DICCIONARIOS
carro={"marca":"ford","modelo":"mustang","año":"1994"}

#Obtener info del diccionario
carro.get("modelo")
carro.keys()

#agregar valores al diccionario
carro.update({"color":"negro"}) 

#VArios valores adl diccionario
lista_marcas={"ford","audi","seat"}
carros={"marca":lista_marcas}
carros.update({"colores":["rojo","azul","gris"]})


#Ejercicio usando tuples
#Crear tupla con los meses del año, pedir un numero al usuario 
#y si el numero esta entre 1 y la 
#longitud maxima de la tupla mostar el contenido de esa posicion
#sino mensaje de error
meses = ("Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
         "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre")

numero = int(input("Introduce un número: "))

if (numero > 0 and numero <= len(meses)):
    print(meses[numero - 1])
else:
    print("Error: el número no es válido")
    
#Ejemplo con dccionario
#Preguntar edad,direccion,telefono, nombre y lo guarde en un diccionario 
#luego diga nombre tieene edad vive en la direccion y su numero de telefono es telefono

nombre=input("Como te llamas")
edad=input("Cual es tu edad")
direccion=input("Cual es tu direccion")
telefono=input("Cual es tu telefono")

persona={"nombre":nombre,"edad":edad,"direccion":direccion,"telefono":telefono}
print(persona["nombre"],"tiene la edad de", persona["edad"],"vive en ",persona["direccion"],"y su telefono es", persona["telefono"])








