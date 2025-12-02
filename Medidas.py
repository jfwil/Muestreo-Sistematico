import pandas as pd

df = pd.read_excel("muestreo.xlsx", header=None)
df.columns = ["ID", "Edad", "Puntaje"]

df_filtrado = df[(df["Edad"] >= 40) & (df["Edad"] <= 59)]


media_edad = df_filtrado["Edad"].mean()
mediana_edad = df_filtrado["Edad"].median()
moda_edad = df_filtrado["Edad"].mode()[0]


media_puntaje = df_filtrado["Puntaje"].mean()
mediana_puntaje = df_filtrado["Puntaje"].median()
moda_puntaje = df_filtrado["Puntaje"].mode()[0]

puntaje_min = df_filtrado["Puntaje"].min()
puntaje_max = df_filtrado["Puntaje"].max()
edades_puntaje_min = df_filtrado[df_filtrado["Puntaje"] == puntaje_min]["Edad"].tolist()
edades_puntaje_max = df_filtrado[df_filtrado["Puntaje"] == puntaje_max]["Edad"].tolist()

print("=== ESTADÍSTICAS PARA EDADES 18–29 ===")
print("\n--- EDAD ---")
print(f"Media:   {media_edad}")
print(f"Mediana: {mediana_edad}")
print(f"Moda:    {moda_edad}")

print("\n--- PUNTAJE ---")
print(f"Media:   {media_puntaje}")
print(f"Mediana: {mediana_puntaje}")
print(f"Moda:    {moda_puntaje}")

print("\n--- PUNTAJE MÍNIMO Y MÁXIMO ---")
print(f"Puntaje mínimo: {puntaje_min} → Edades: {edades_puntaje_min}")
print(f"Puntaje máximo: {puntaje_max} → Edades: {edades_puntaje_max}")