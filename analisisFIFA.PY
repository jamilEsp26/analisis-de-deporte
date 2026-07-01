import os
import sys
import subprocess

# Auto-instalar dependencias si no están presentes
try:
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
except ImportError:
    print("Faltan librerías. Intentando instalarlas automáticamente...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas", "matplotlib", "seaborn"])
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns

def main():
    csv_path = "jugadores2024.csv"
    if not os.path.exists(csv_path):
        print(f"Error: No se encontró el archivo '{csv_path}' en el directorio actual.")
        return

    print("Cargando datos de jugadores2024.csv...")
    df = pd.read_csv(csv_path)
    
    # Mostrar información básica en consola
    print("\nInformación del Dataset:")
    print(df.info())
    print("\nResumen Estadístico:")
    print(df.describe())

    # Configuración estética de las gráficas
    sns.set_theme(style="darkgrid")
    plt.rcParams.update({
        'figure.facecolor': '#121214',
        'axes.facecolor': '#1a1a1e',
        'text.color': '#f3f4f6',
        'axes.labelcolor': '#d1d5db',
        'xtick.color': '#9ca3af',
        'ytick.color': '#9ca3af',
        'grid.color': '#2e2e33',
        'font.size': 11,
        'axes.titlesize': 14,
        'axes.labelsize': 12
    })

    # --- 1. Gráfico de Distribución de Posiciones ---
    print("\nGenerando gráfico de distribución de posiciones...")
    plt.figure(figsize=(10, 6))
    posicion_counts = df['posicion'].value_counts()
    sns.barplot(x=posicion_counts.values, y=posicion_counts.index, hue=posicion_counts.index, palette="viridis", legend=False)
    plt.title("Distribución de Jugadores por Posición")
    plt.xlabel("Cantidad de Jugadores")
    plt.ylabel("Posición")
    plt.tight_layout()
    plt.savefig("distribucion_posiciones.png", dpi=150, facecolor='#121214')
    plt.close()
    print("Guardado: distribucion_posiciones.png")

    # --- 2. Gráfico de Rating vs Valor de Mercado ---
    print("Generando gráfico de dispersión de Rating vs Valor de Mercado...")
    plt.figure(figsize=(10, 6))
    # Limpiamos valores nulos para el gráfico de dispersión
    df_clean = df.dropna(subset=['rating', 'valor'])
    sns.scatterplot(data=df_clean, x='rating', y='valor', hue='posicion', palette="tab20", alpha=0.7)
    plt.title("Relación entre Rating FIFA y Valor de Mercado")
    plt.xlabel("Rating de Jugador")
    plt.ylabel("Valor de Mercado (€)")
    # Formatear el eje Y a formato legible (ej. 1M, 500k)
    import matplotlib.ticker as ticker
    formatter = ticker.FuncFormatter(lambda x, pos: f'€{x*1e-6:.1f}M' if x >= 1e6 else f'€{x*1e-3:.0f}K')
    plt.gca().yaxis.set_major_formatter(formatter)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', title="Posición")
    plt.tight_layout()
    plt.savefig("relacion_rating_valor.png", dpi=150, facecolor='#121214')
    plt.close()
    print("Guardado: relacion_rating_valor.png")

    # --- 3. Top 10 Goleadores ---
    print("Generando gráfico de los Top 10 Goleadores...")
    plt.figure(figsize=(10, 6))
    top_goleadores = df.nlargest(10, 'goles')
    # Crear un gráfico de barras agrupadas/comparativo para goles y asistencias
    df_melted = pd.melt(top_goleadores, id_vars=['nombre'], value_vars=['goles', 'asistencias'],
                        var_name='Estadística', value_name='Cantidad')
    sns.barplot(data=df_melted, x='Cantidad', y='nombre', hue='Estadística', palette=["#f59e0b", "#3b82f6"])
    plt.title("Top 10 Goleadores y sus Asistencias")
    plt.xlabel("Cantidad")
    plt.ylabel("Jugador")
    plt.tight_layout()
    plt.savefig("top10_goleadores.png", dpi=150, facecolor='#121214')
    plt.close()
    print("Guardado: top10_goleadores.png")

    # --- 4. Distribución de Edad ---
    print("Generando gráfico de distribución de edad...")
    plt.figure(figsize=(10, 6))
    sns.histplot(data=df, x='edad', kde=True, color='#8b5cf6', bins=15)
    plt.title("Distribución de Edades de los Jugadores")
    plt.xlabel("Edad")
    plt.ylabel("Número de Jugadores")
    plt.tight_layout()
    plt.savefig("distribucion_edad.png", dpi=150, facecolor='#121214')
    plt.close()
    print("Guardado: distribucion_edad.png")

    print("\n¡Gráficos generados con éxito! Revisa los archivos PNG guardados en esta carpeta.")

if __name__ == "__main__":
    main()