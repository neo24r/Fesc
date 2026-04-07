# -*- coding: utf-8 -*-
"""
Created on Wed Feb 25 13:28:19 2026

@author: neo24
"""
import pandas as pd
import numpy as np

#crear serie a partir de lista
s=pd.Series(['MATEMATICAS','HISTORIA','ECONOMIA','PROGRAMACION','INGLES'],dtype='string')
print(s)


serie1=pd.Series([1,2,3,5])
serie2=pd.Series([9,8,7,6])

serie1 + serie2

#operaciones relacionales
serie1 < serie2

serie1 == serie2

# series a partir de un diccionario
s2=pd.Series({'MATEMATICA':6,
              'ECONOMIA':8,
              'PROGRAMACION':8.5})
print(s2)

#Propiedades
s2.size
s2.index
s2.dtype

#acceder a los datos
s2[2]
s2['PROGRAMACION']
s2[['ECONOMIA','PROGRAMACION']]
s2.count()
s2.sum()
s2.cumsum()
s2.max()
s2.min()
s2.var()
s2.std()
s2.describe()


#DATA FRAME

#CREAR DATA FRAME A PARTIRD DE UN DICCIINARIO

datos={'nombres':['Maria','Luis','Carmen','Antonio'],
       'edad':[18,22,20,21],
       'materia':['matematicas','AC','IA','SO'],
       'correos':['mar@correo.com',
                  'luis@correo.com',
                  'carmen@correo.com',
                  'antonio@correo.com']}

df=pd.DataFrame(datos)
print(df)


# DataFrame a partir de lista de listas
df1 = pd.DataFrame([['Maria', 18],
                    ['Luis', 22],
                    ['Carmen', 20]],
                   columns=['Nombre', 'Edad'])  

# DataFrame a partir de lista de diccionarios
df2 = pd.DataFrame([{'Nombre': 'Maria', 'Edad': 18},
                    {'Nombre': 'Carmen', 'Edad': 20}])

#crear dataframe a partir de un array numpy
df3 = pd.DataFrame(np.random.randn(4, 3),
                   columns=['a', 'b', 'c'])

#propiedades de los dataframes
df2.shape()
df2.info()
df2.size()
df2.index()
df2.head(10)
