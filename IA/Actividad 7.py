# -*- coding: utf-8 -*-
"""
Created on Wed Feb 25 14:11:01 2026

@author: neo24
"""

import pandas as pd
import matplotlib.pyplot as plt

#Ejercicio 1

s1=pd.Series({'EU':1,
              'Alemania':2,
              'Colombia':3,
              'Japon':4})

print(s1)
s1['Japon']

#Ejercicio2
s2=pd.Series({7:'Rocero',
              4:'Peña',
              9:'Juninho',
              21:'Carrasquilla'})

s2 [10] ='Cesar'

#EJERCICIO 3
Contabilidad={'Mes':['Enero','Febrero','Marzo','Abril'],
       'Ventas':[30500,35600,28300,33900],
       'Gastos':[22000,23400,18100,20700]}
df=pd.DataFrame(Contabilidad)
print(df)

plt.scatter(df['Ventas'], df['Gastos'])

# Etiquetas
plt.xlabel('Ventas')
plt.ylabel('Gastos')
plt.title('Gastos vs Ventas')

# Mostrar gráfica
plt.show()

