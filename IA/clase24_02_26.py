# -*- coding: utf-8 -*-
"""
Created on Tue Feb 24 13:19:53 2026

@author: neo24
"""
import numpy as np
import matplotlib.pyplot as plt

#array de una dimension
al = np.array ([1,2,3])

#array de dos dimensiones
a2 = np.array([[1,2,3],[4,5,6]])

#array de tres dimensiones
import numpy as np

a3 = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
])

vacia = np.empty((3,3,))

ceros = np.zeros((2,3))

ceros = np.ones((2,2))

identidad = np.identity(2)

#vectores consecutivos

vector = np.linspace(-30,30,2)

#atributos para describir los arrays
print (a2.ndim) #numero de dimensiones
print (a2.shape) #tamaño del array
print (a2.size) # numero de elementos que tiene el array
print (a2.dtype) # tipo de datos de los elementos del array

#dividir arrays

a = np.array([[1,2,3],[4,5,6]])

print(a[1,0])