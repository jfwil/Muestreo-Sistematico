import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("muestreo.xlsx", header=None)
df.columns = ["ID", "Edad", "Puntaje"]

df_filtrado = df[(df["Edad"] >= 65) & (df["Edad"] <= 70)]

tabla_frecuencia = df_filtrado["Edad"].value_counts().sort_index()

plt.figure(figsize=(10,6))
plt.bar(tabla_frecuencia.index, tabla_frecuencia.values, color="#1f77b4")

plt.title("Tabla de Frecuencia de Edades (60–64)", fontsize=18)
plt.xlabel("Edad", fontsize=14)
plt.ylabel("Frecuencia", fontsize=14)

plt.xticks(tabla_frecuencia.index, fontsize=12)
plt.yticks(fontsize=12)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()