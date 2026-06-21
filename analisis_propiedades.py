import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Cargar archivo CSV
archivo = "data_propiedades.csv"
df = pd.read_csv(archivo)

print("=" * 50)
print("ANÁLISIS DE PROPIEDADES")
print("=" * 50)

# Exploración inicial
print("\nDimensiones del dataset:")
print(df.shape)

print("\nPrimeras filas:")
print(df.head())

print("\nTipos de datos:")
print(df.dtypes)

print("\nValores nulos:")
print(df.isnull().sum())

# Estadísticas de precio
print("\nESTADÍSTICAS DE PRECIO")
print(f"Precio mínimo: ${df['Price'].min():,.0f}")
print(f"Precio promedio: ${df['Price'].mean():,.0f}")
print(f"Precio mediano: ${df['Price'].median():,.0f}")
print(f"Precio máximo: ${df['Price'].max():,.0f}")

# Precio promedio por tipo
precio_tipo = df.groupby("Property_Type")["Price"].mean().sort_values(ascending=False)

print("\nPRECIO PROMEDIO POR TIPO DE PROPIEDAD")
for tipo, precio in precio_tipo.items():
    print(f"{tipo}: ${precio:,.0f}")

# Precio promedio según piscina
precio_piscina = df.groupby("Has_Pool")["Price"].mean()

print("\nPRECIO PROMEDIO SEGÚN PISCINA")
for piscina, precio in precio_piscina.items():
    print(f"Piscina = {piscina}: ${precio:,.0f}")

# Top 10 propiedades más caras
top10 = df.nlargest(10, "Price")

print("\nTOP 10 PROPIEDADES MÁS CARAS")
print(top10[["Property_Type", "Location", "Area_SqFt", "Price"]])

# Gráfico precio promedio por tipo
plt.figure(figsize=(8, 5))
precio_tipo.plot(kind="bar")
plt.title("Precio Promedio por Tipo de Propiedad")
plt.xlabel("Tipo de Propiedad")
plt.ylabel("Precio ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Preparación para regresión
df_modelo = df[["Area_SqFt", "Rooms", "Build_Year", "Price"]].dropna()

X = df_modelo[["Area_SqFt", "Rooms", "Build_Year"]]
y = df_modelo["Price"]

# División train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Modelo
modelo = LinearRegression()
modelo.fit(X_train, y_train)

# Predicciones
y_pred = modelo.predict(X_test)

# Resultados
r2 = r2_score(y_test, y_pred)

print("\nRESULTADOS DEL MODELO")
print(f"R² = {r2:.3f}")

coeficientes = pd.DataFrame({
    "Variable": X.columns,
    "Coeficiente": modelo.coef_
})

print("\nCOEFICIENTES DEL MODELO")
print(coeficientes)

print("\nIntercepto:")
print(f"${modelo.intercept_:,.2f}")

# Gráfico real vs predicho
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred)
plt.title("Precio Real vs Precio Predicho")
plt.xlabel("Precio Real ($)")
plt.ylabel("Precio Predicho ($)")
plt.tight_layout()
plt.show()