# -*- coding: utf-8 -*-
"""
Created on Tue Mar 17 13:10:32 2026

@author: neo24
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.metrics import mean_squared_error

#datos
df=pd.read_csv("WineQT.csv")

#dar el tamanio del df
df.shape

#dar la descripcion estadistica
df.describe()

#eliminar las ultima columna
df=df.iloc[:,:-1]

#mostrar los resultados
print(df)

#hacer nuevamente la descripcion estadistica
df.describe()

#dar la informacion de las varibales
df.info()

#======================visualizar la relacion de las variables======================
#visualizar la informacion de la variable fixed acidity vs volatile acidity
plt.figure(figsize=(8, 6))
sns.scatterplot(x='fixed acidity', y='volatile acidity', data=df, color='blue')
plt.title('Scatter Plot of Fixed Acidity vs Volatile Acidity')
plt.xlabel('Fixed Acidity')
plt.ylabel('Volatile Acidity')
plt.show()

# Scatter plot for citric acid vs residual sugar
plt.figure(figsize=(8, 6))
sns.scatterplot(x='citric acid', y='residual sugar', data=df, color='green')
plt.title('Scatter Plot of citric acid and residual sugar')
plt.xlabel('citric acid')
plt.ylabel('residual sugar')
plt.show()

# Scatter plot for fixed acidity vs volatile acidity
plt.figure(figsize=(8, 6))
sns.scatterplot(x='chlorides', y='free sulfur dioxide', data=df, color='red')
plt.title('Scatter Plot of chloride and free sulphur dioxide')
plt.xlabel('chlorides')
plt.ylabel('free sulfur dioxide')
plt.show()

# Scatter plot for fixed total sulfur dioxide vs density
plt.figure(figsize=(8, 6))
sns.scatterplot(x='total sulfur dioxide', y='density', data=df, color='purple')
plt.title('Scatter Plot of total surface dioxide and  density ')
plt.xlabel('total sulfur dioxide ')
plt.ylabel('density')
plt.show()