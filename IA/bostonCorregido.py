# -*- coding: utf-8 -*-
"""
Created on Mon Mar  2 13:29:08 2026

@author: mayte
"""
import pandas as pd
import numpy as np
from sklearn import metrics
import matplotlib.pyplot as plt
from sklearn.model_selection  import train_test_split
from sklearn.linear_model import LinearRegression
import seaborn as sns
from sklearn.datasets import load_boston

data = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data, sep="\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]

#=================prerprocesamiento de los datos====
#convertir a dataframe
dat=pd.DataFrame(data)

#revisar las 5 primeras lineas
dat.head()

#agregar los nombres a las columnas
#dat.columns=['CRIM','Proporción ZN','Proporción INDUS',
#             'CHAS','NOX','RM','EDAD','DIS',
#             'RAD','TAX','PTRATIO']
#ver el tamaño del set de datos
dat.shape
#para observar las columnas
dat.columns
#tipo de datos que tiene cada variable
dat.dtypes
#ver si hay datos perdidos
dat.isnull().sum()
#filas con valores perdidos
dat[dat.isnull().any(axis=1)]
#correlacion entre variables
corr=dat.corr()
#descripcion estadistica
dat.describe()

#crear un mapa de datos
plt.figure(figsize=(20,20))
sns.heatmap(corr, cbar=True,square=True,
            fmt='.1f', annot=True, annot_kws={'size':15},
            cmap='Greens')

#cancer_mama=pd.read_csv("breast_cancer.csv")

#titanic=pd.read_csv("https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv")

# Crear DataFrame con nombres de columnas
column_names = [
    "CRIM",      # tasa de criminalidad per cápita
    "ZN",        # proporción de terreno residencial
    "INDUS",     # proporción de zonas industriales
    "CHAS",      # variable río Charles (1 = sí, 0 = no)
    "NOX",       # concentración de óxidos nítricos
    "RM",        # promedio de habitaciones por vivienda
    "AGE",       # proporción de viviendas antiguas
    "DIS",       # distancia a centros de empleo
    "RAD",       # accesibilidad a autopistas
    "TAX",       # tasa de impuesto predial
    "PTRATIO",   # ratio alumno-profesor
    "B",         # proporción población afroamericana
    "LSTAT"      # porcentaje de población de bajo estatus
]

df = pd.DataFrame(data, columns=column_names)

# Agregar variable objetivo (precio medio)
df["MEDV"] = target

#=====================prerprocesamiento de los datos=====
#convertir a dataframe
#dat=pd.DataFrame(data)

#revisar las 5 primeras lineas
df.head()

#agregar los nombres a las columnas
#dat.columns=['CRIM', 'Proporción ZN', 'Proporción INDUS',
#             'CHAS', 'NOX', 'RM', 'EDAD', 'DIS',
#=================CREAR MODELO=============================
X= df.drop(["MEDV"], axis=1)
Y= df["MEDV"]
 
#dividir los datos en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X,Y, test_size=0.2, random_state=4)

# 3. Creamos y entrenamos el modelo
modelo = LinearRegression()
modelo.fit(X_train, y_train)

Intercepto = modelo.intercept_

coeficientes = pd.DataFrame([X_train.columns, modelo.coef_]).T
coeficientes = coeficientes.rename(columns={0: 'Attribute', 1: 'Coefficients'})
print(coeficientes)

# 5. Hacer una predicción (De tu imagen 613cbe)
y_pred = modelo.predict(X_test)

#evaluar el modelo
# #evaluar el modelo (Adaptado de tus capturas para que funcione con y_test)
print('R^2:', metrics.r2_score(y_test, y_pred))

# Ajusted R^2
r2 = metrics.r2_score(y_test, y_pred)
n = len(y_test)
p = X_test.shape[1]
adj_r2 = 1 - (1 - r2) * (n - 1) / (n - p - 1)
print('Ajusted R^2: ', adj_r2)

print('MAE:', metrics.mean_absolute_error(y_test, y_pred))
print('MSE:', metrics.mean_squared_error(y_test, y_pred))
print('RMSE:', np.sqrt(metrics.mean_squared_error(y_test, y_pred)))
# visualizar info en grafica
plt.scatter(y_test, y_pred)
plt.xlabel("Prices")
plt.xlabel("Predicted proces")
plt.title("Prices vs predicted prices")
plt.show()
