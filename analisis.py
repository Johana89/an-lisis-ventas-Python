import pandas as pd
import matplotlib.pyplot as plt
import os

# Crear carpeta de resultados si no existe
os.makedirs("resultados", exist_ok=True)

# Leer el archivo CSV
df = pd.read_csv("ventas.csv")

# Mostrar las primeras filas
print("📊 Vista previa de los datos:\n")
print(df.head())

# Calcular ventas totales por sucursal
totales = df.groupby("Sucursal")["Ventas"].sum()
print("\n💰 Ventas totales por sucursal:\n", totales)

# Crear gráfico de barras
plt.figure(figsize=(8,5))
totales.plot(kind="bar", color=['#A7C7E7', '#F6C6EA', '#B5EAD7'])
plt.title("Ventas Totales por Sucursal")
plt.xlabel("Sucursal")
plt.ylabel("Guaraníes")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("resultados/grafico_ventas.png")
plt.show()

print("\n✅ Gráfico guardado en resultados/grafico_ventas.png")
