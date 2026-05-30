
import os
import pandas as pd
import matplotlib.pyplot as plt

# Definir rutas relativas estrictas para evitar problemas de portabilidad
url_datos = "https://datahub.io/core/global-temp/r/monthly.csv"
ruta_datos = os.path.join("datos", "monthly.csv")

# Descarga automatizada del archivo si no existe
if not os.path.exists(ruta_datos):
    print("Descargando dataset de anomalías climáticas...")
    df_raw = pd.read_csv(url_datos)
    df_raw.to_csv(ruta_datos, index=False)

# Carga y filtrado de datos para aislar la fuente GISTEMP
df = pd.read_csv(ruta_datos)
df_gistemp = df[df['Source'] == 'GISTEMP'].copy()
df_gistemp['Date'] = pd.to_datetime(df_gistemp['Date'])

# --- MÉTRICAS ---
temp_promedio = df_gistemp['Mean'].mean()
temp_maxima = df_gistemp['Mean'].max()
temp_minima = df_gistemp['Mean'].min()

print("\n==============================================")
print("   REPORTE DE INDICADORES CLIMÁTICOS (UTN)    ")
print("==============================================")
print(f"Desviación Promedio Histórica: {temp_promedio:.4f} °C")
print(f"Anomalía Máxima Detectada:    {temp_maxima} °C")
print(f"Anomalía Mínima Detectada:    {temp_minima} °C")
print("==============================================\n")

# --- GENERACIÓN DEL GRÁFICO AUTOMATIZADO ---
plt.figure(figsize=(11, 5))
plt.plot(df_gistemp['Date'], df_gistemp['Mean'], color='darkred', linewidth=1, label='Anomalía Mensual')
plt.axhline(temp_promedio, color='blue', linestyle='--', label=f'Promedio ({temp_promedio:.2f} °C)')

plt.title('EVOLUCIÓN DE LA TEMPERATURA GLOBAL (GISTEMP)', fontsize=12, fontweight='bold')
plt.xlabel('Eje Temporal (Años)')
plt.ylabel('Desviación de Temperatura (°C)')
plt.legend(loc='upper left')
plt.grid(True, linestyle=':')

# Guardar el gráfico resultante en la carpeta /resultados
ruta_grafico = os.path.join("resultados", "evolucion_temperatura.png")
plt.savefig(ruta_grafico, dpi=300, bbox_inches='tight')
print(f"Gráfico exportado con éxito a: {ruta_grafico}")
