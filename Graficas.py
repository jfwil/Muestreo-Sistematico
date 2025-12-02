import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("muestreo.xlsx", header=None)

df.columns = ["ID", "Edad", "Puntaje"]

df_filtered = df[(df["Edad"] >= 18) & (df["Edad"] <= 29)]

plt.figure(figsize=(12,7))
plt.scatter(df_filtered["Edad"], df_filtered["Puntaje"],
            color="#d18f00", marker="x", s=100)

plt.title("Credit Score para edades 18–29", fontsize=20)
plt.xlabel("Edad", fontsize=16)
plt.ylabel("Credit Score", fontsize=16)

plt.grid(True, linestyle="--", alpha=0.4)
plt.xticks(fontsize=12)
plt.yticks(fontsize=12)

plt.show()