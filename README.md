# Proyecto Python: Análisis de propiedades y predicción de precios

## Descripción

Este proyecto consiste en el análisis de una base de datos de propiedades inmobiliarias utilizando Python, con el objetivo de explorar el comportamiento de los precios, identificar patrones relevantes en las características de los inmuebles y construir un modelo de regresión lineal para predecir precios.

El análisis incluye exploración inicial del dataset, estadísticas descriptivas, comparación de precios por tipo de propiedad y por presencia de piscina, identificación de las propiedades más costosas, visualización de resultados y desarrollo de un modelo predictivo basado en variables como superficie, número de habitaciones y año de construcción.

## Objetivos del proyecto

* Explorar una base de datos de propiedades inmobiliarias
* Analizar el comportamiento de los precios según distintas variables
* Obtener estadísticas descriptivas del precio de las propiedades
* Comparar precios promedio por tipo de propiedad
* Evaluar diferencias de precio según características del inmueble
* Visualizar hallazgos mediante gráficos
* Construir un modelo de regresión lineal para predecir precios
* Practicar un flujo de análisis de datos de principio a fin en Python

## Herramientas utilizadas

* Python
* Pandas
* Matplotlib
* Scikit-learn

## Flujo de trabajo del proyecto

El proyecto sigue las siguientes etapas:

### 1. Carga de datos

Se carga el archivo `data_propiedades.csv` con la información de propiedades.

### 2. Exploración inicial

Se revisan:

* dimensiones del dataset
* primeras filas
* tipos de datos
* valores nulos

### 3. Análisis descriptivo

Se calculan métricas clave del precio:

* precio mínimo
* precio promedio
* precio mediano
* precio máximo

### 4. Análisis por categorías

Se analiza:

* precio promedio por tipo de propiedad
* precio promedio según presencia de piscina
* top 10 propiedades más caras

### 5. Visualización

Se construyen gráficos para representar:

* precio promedio por tipo de propiedad
* comparación entre precio real y precio predicho del modelo

### 6. Modelo predictivo

Se entrena un modelo de **regresión lineal** para predecir el precio de las propiedades utilizando como variables:

* `Area_SqFt`
* `Rooms`
* `Build_Year`

El desempeño del modelo se evalúa mediante el **R²**.

## Estructura del proyecto

```bash
python-real-estate-analysis/
│
├── analisis_propiedades.py
├── data_propiedades.csv
└── README.md
```

## Principales análisis realizados

* Exploración general del dataset
* Estadísticas descriptivas de precios
* Precio promedio por tipo de propiedad
* Precio promedio según presencia de piscina
* Identificación de propiedades de mayor valor
* Visualización de patrones de precios
* Modelo de regresión lineal para predicción de precios

## Variables utilizadas en el modelo

### Variable objetivo

* `Price`

### Variables predictoras

* `Area_SqFt`
* `Rooms`
* `Build_Year`

## Resultado del proyecto

Este proyecto me permitió fortalecer habilidades en Python para análisis de datos, incluyendo limpieza y exploración de datos, análisis descriptivo, visualización de información y modelado predictivo con machine learning básico aplicado a un caso inmobiliario.

## Habilidades aplicadas

* análisis exploratorio de datos
* estadística descriptiva
* visualización de datos
* modelado predictivo
* regresión lineal
* interpretación de resultados
* estructura de proyectos de análisis en Python
