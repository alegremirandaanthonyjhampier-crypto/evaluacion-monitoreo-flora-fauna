from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# --- 1. Rutas y configuración ---
RUTA_CSV = Path("DataSetPlantaciones.csv")  # Ajusta ruta si está en otra carpeta
RUTA_SALIDA = Path("outputs")
RUTA_SALIDA.mkdir(parents=True, exist_ok=True)

# --- 2. Cargar datos originales sin alterar el archivo fuente ---
df = pd.read_csv(RUTA_CSV, encoding="latin1", sep=None, engine="python")
df.columns = [c.replace("ï»¿", "").strip() for c in df.columns]


def limpiar_texto(valor):
    if isinstance(valor, str):
        try:
            return valor.encode("latin1").decode("utf-8")
        except Exception:
            return valor
    return valor


for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].apply(limpiar_texto)

# --- 3. Resumen general y estadísticos descriptivos ---
print(f"Total de filas: {df.shape[0]} | Total de columnas: {df.shape[1]}")
print("\nValores nulos por columna:")
nulos = df.isnull().sum()
print(nulos[nulos > 0])

print("\nEstadísticos descriptivos de SUPERFICIE_PLANTACION (ha):")
desc_sup = df["SUPERFICIE_PLANTACION"].describe()
print(desc_sup)

# Comparación de superficie total vs. deduplicada por plantación/certificado/superficie
sup_bruta = df["SUPERFICIE_PLANTACION"].sum()
sup_sin_doble_conteo = df.drop_duplicates(
    subset=["ID_PLANTACION", "NUMERO_CERTIFICADO", "SUPERFICIE_PLANTACION"]
)["SUPERFICIE_PLANTACION"].sum()
print(f"\nSuma bruta por fila (riesgo doble conteo multiespecie): {sup_bruta:,.2f} ha")
print(f"Suma deduplicada (ID + Certificado + Superficie): {sup_sin_doble_conteo:,.2f} ha")

# Exportar tablas resumen para el informe / compañeros
df["DEPARTAMENTO"].value_counts().to_csv(RUTA_SALIDA / "freq_departamento.csv")
df["ESPECIE"].dropna().value_counts().to_csv(RUTA_SALIDA / "freq_especie.csv")
df["PERIODO"].value_counts().sort_index().to_csv(RUTA_SALIDA / "freq_periodo.csv")
df["FINALIDAD"].value_counts().to_csv(RUTA_SALIDA / "freq_finalidad.csv")
df["REGIMEN_TENENCIA"].value_counts().to_csv(RUTA_SALIDA / "freq_tenencia.csv")

# --- 4. Gráficos exploratorios ---
# Gráfico 1: Distribución de superficie (<= 50 ha) y régimen de tenencia
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

sup_bajo = df[df["SUPERFICIE_PLANTACION"] <= 50]["SUPERFICIE_PLANTACION"]
axes[0].hist(sup_bajo, bins=25, color="#2b6cb0", edgecolor="white")
axes[0].set_title(f"Distribución de Superficie (<= 50 ha; n = {len(sup_bajo)})")
axes[0].set_xlabel("Superficie de plantación (ha)")
axes[0].set_ylabel("Frecuencia")

ten = df["REGIMEN_TENENCIA"].value_counts().iloc[::-1]
axes[1].barh(ten.index, ten.values, color="#2f855a")
axes[1].set_title("Registros por Régimen de Tenencia")
axes[1].set_xlabel("Número de registros")

plt.tight_layout()
plt.savefig(RUTA_SALIDA / "superficie_y_tenencia.png", dpi=150)
plt.close()

# Gráfico 2: Top 8 especies registradas
top_esp = df["ESPECIE"].dropna().value_counts().head(8).iloc[::-1]
plt.figure(figsize=(8, 4))
plt.barh(top_esp.index, top_esp.values, color="#2b6cb0")
plt.title("Top 8 Especies Registradas en Plantaciones (SERFOR)")
plt.xlabel("Número de registros")
plt.tight_layout()
plt.savefig(RUTA_SALIDA / "top_8_especies.png", dpi=150)
plt.close()

print(f"\nTablas y gráficos guardados en: {RUTA_SALIDA.resolve()}")
