#!/usr/bin/env python3
"""
DNS Traffic Analysis Tool
Analiza capturas de tráfico DNS desde archivos CSV comprimidos
y genera visualizaciones interactivas.

Author: Ryu
"""

import pandas as pd
import plotly.express as px
import glob
import os
import sys
from pathlib import Path
import time


def read_and_concatenate_files(directory, pattern):
    """
    Lee y concatena múltiples archivos CSV comprimidos.

    Args:
        directory (str): Ruta al directorio con los archivos
        pattern (str): Patrón de búsqueda para los archivos (ej: "*.csv.gz")

    Returns:
        pd.DataFrame: DataFrame concatenado con todos los datos

    Raises:
        FileNotFoundError: Si no se encuentran archivos que coincidan con el patrón
        ValueError: Si los archivos están vacíos o no tienen el formato correcto
    """
    # Validar que el directorio existe
    if not os.path.isdir(directory):
        raise FileNotFoundError(f"El directorio '{directory}' no existe")

    # Buscar archivos que coincidan con el patrón
    files = glob.glob(os.path.join(directory, pattern))

    if not files:
        raise FileNotFoundError(
            f"No se encontraron archivos con el patrón '{pattern}' en '{directory}'"
        )

    print(f"Encontrados {len(files)} archivo(s) para procesar...")
    dataframes = []

    for file in files:
        try:
            print(f"Leyendo: {os.path.basename(file)}")
            df = pd.read_csv(file, compression='gzip', parse_dates=['Timestamp'], on_bad_lines='skip')

            if df.empty:
                print(f"Advertencia: {file} está vacío, se omitirá")
                continue

            dataframes.append(df)

        except Exception as e:
            print(f"Error al leer {file}: {str(e)}")
            print(f"Continuando con el siguiente archivo...")
            continue

    if not dataframes:
        raise ValueError("No se pudieron leer datos de ningún archivo")

    print(f"Concatenando {len(dataframes)} archivo(s)...")
    return pd.concat(dataframes, ignore_index=True)


def process_data(df, interval):
    """
    Procesa y agrupa los datos por intervalos de tiempo.

    Args:
        df (pd.DataFrame): DataFrame con los datos DNS
        interval (str): Intervalo de agrupación (ej: '10min', '1h', '5min')

    Returns:
        pd.Series: Serie temporal con el conteo de hits por intervalo

    Raises:
        ValueError: Si el DataFrame no contiene la columna Timestamp
    """
    if 'Timestamp' not in df.columns:
        raise ValueError("El DataFrame debe contener una columna 'Timestamp'")

    print(f"Procesando datos con intervalos de {interval}...")
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    df.set_index('Timestamp', inplace=True)
    grouped = df.resample(interval).size()

    print(f"Total de registros procesados: {len(df)}")
    print(f"Rango temporal: {df.index.min()} a {df.index.max()}")

    return grouped


def plot_data(grouped_data, output_file='output_plot.html'):
    """
    Genera un gráfico interactivo con Plotly.

    Args:
        grouped_data (pd.Series): Datos agrupados por intervalo de tiempo
        output_file (str): Nombre del archivo HTML de salida

    Returns:
        str: Ruta al archivo generado
    """
    print("Generando gráfico interactivo...")

    fig = px.line(
        grouped_data,
        title='Análisis de Tráfico DNS - Consultas por Intervalo de Tiempo',
        labels={
            'index': 'Tiempo',
            'value': 'Cantidad de Consultas DNS'
        }
    )

    # Mejorar el diseño del gráfico
    fig.update_layout(
        xaxis_title="Tiempo",
        yaxis_title="Número de Consultas",
        hovermode='x unified',
        template='plotly_white'
    )

    fig.write_html(output_file)
    output_path = os.path.abspath(output_file)
    print(f"Gráfico interactivo guardado como: {output_path}")

    return output_path


def main():
    """Función principal del programa."""
    print("=" * 60)
    print("DNS Traffic Analysis Tool")
    print("=" * 60)

    try:
        # Solicitar la ruta al usuario
        directory = input("\nIngrese la ruta donde se encuentran los archivos: ").strip()

        # Si no se proporciona ruta, usar el directorio Files por defecto
        if not directory:
            directory = "./Files"
            print(f"Usando directorio por defecto: {directory}")

        # Patrón para los archivos CSV comprimidos
        file_pattern = "dns_capture_*.csv.gz"

        # Solicitar el intervalo de actualización en minutos
        update_interval = int(input("Ingrese el intervalo de actualización en minutos: "))

        while True:
            # Leer y concatenar los archivos
            concatenated_data = read_and_concatenate_files(directory, file_pattern)

            # Procesar los datos
            grouped_hits = process_data(concatenated_data)

            # Graficar los datos
            plot_data(grouped_hits)

            # Esperar el intervalo especificado antes de actualizar
            print(f"Esperando {update_interval} minuto(s) para la próxima actualización...")
            time.sleep(update_interval * 60)

    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario.")
        sys.exit(0)

    except Exception as e:
        print(f"\nError: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    print("=" * 60)
    print("DNS Traffic Analysis Tool - BIND Servers")
    print("=" * 60)
    
    try:
        # Solicitar cantidad de servidores
        num_servers = int(input("\n¿Cuántos servidores BIND desea analizar?: ").strip())
        
        if num_servers < 1:
            print("Error: Debe especificar al menos 1 servidor.")
            sys.exit(1)
        
        # Diccionario para almacenar datos de servidores
        servers_data = {}
        
        # Solicitar información de cada servidor
        print(f"\nIngrese la información de los {num_servers} servidor(s):\n")
        for i in range(1, num_servers + 1):
            server_name = input(f"Nombre identificador del servidor {i} (ej: primary, secondary, ns1): ").strip()
            server_path = input(f"Ruta del directorio para {server_name}: ").strip()
            
            if not server_name or not server_path:
                print("Error: El nombre y la ruta no pueden estar vacíos.")
                sys.exit(1)
            
            servers_data[server_name] = server_path
        
        # Patrón para los archivos CSV comprimidos
        file_pattern = "dns_capture_*.csv.gz"
        
        # Solicitar el intervalo de sumatoria de hits
        interval = input("\nIngrese el intervalo de tiempo para la sumatoria de hits (por ejemplo, '10min', '1H', etc.): ").strip()
        
        if not interval:
            interval = '10min'
            print(f"Usando intervalo por defecto: {interval}")
        
        print(f"\nProcesando {num_servers} servidor(s) con intervalo de {interval}...\n")
        
        # Procesar cada servidor
        for server_name, server_path in servers_data.items():
            try:
                print(f"Analizando servidor: {server_name}")
                
                # Leer y concatenar los archivos
                server_data = read_and_concatenate_files(server_path, file_pattern)
                
                # Procesar los datos
                grouped_hits = process_data(server_data, interval=interval)
                
                # Graficar los datos
                output_file = f'grafico_{server_name}.html'
                plot_data(grouped_hits, output_file=output_file)
                print(f"✓ Gráfico generado: {output_file}\n")
                
            except Exception as e:
                print(f"✗ Error al procesar {server_name}: {str(e)}\n")
                continue
        
        print("=" * 60)
        print("Análisis completado.")
        print("=" * 60)
    
    except ValueError:
        print("Error: Debe ingresar un número válido de servidores.")
        sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario.")
        sys.exit(0)
    
    except Exception as e:
        print(f"\nError: {str(e)}", file=sys.stderr)
        sys.exit(1)