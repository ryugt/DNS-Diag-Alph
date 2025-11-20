#!/usr/bin/env python3
"""
DNS Generate report Tool
Analiza los archivos CSV comprimidos de capturas de tráfico DNS y genera reportes de IPs y dominios.

Author: Ryu
"""
import pandas as pd
import os
import glob
from datetime import datetime

# Leer y concatenar los archivos CSV comprimidos
def read_and_concatenate_files(directory, pattern):
    files = glob.glob(os.path.join(directory, pattern))
    dataframes = []

    for file in files:
        try:
            df = pd.read_csv(file, compression='gzip', parse_dates=['Timestamp'], on_bad_lines='skip')
            dataframes.append(df)
        except Exception as e:
            print(f"Error al leer {file}: {e}")
            continue

    if not dataframes:
        return pd.DataFrame()
    
    return pd.concat(dataframes, ignore_index=True)

# Filtrar datos por rango de fechas y horas
def filter_by_date_time(df, start_date, start_hour, end_date, end_hour):
    start_datetime = pd.to_datetime(f"{start_date} {start_hour:02d}:00:00")
    end_datetime = pd.to_datetime(f"{end_date} {end_hour:02d}:59:59")
    
    mask = (df['Timestamp'] >= start_datetime) & (df['Timestamp'] <= end_datetime)
    return df[mask]

# Filtrar datos por hora del día
def filter_by_hour(df, hour):
    return df[df['Timestamp'].dt.hour == hour]

# Generar el reporte de IPs y dominios
def generate_report(df, suffix=""):
    if df.empty:
        print("No hay datos disponibles para el rango especificado.")
        return None, None
    
    # Reporte de IPs
    ip_report = df['IP_Origen'].value_counts().reset_index()
    ip_report.columns = ['IP_Origen', 'Cantidad_Consultas']

    # Reporte de dominios
    domain_report = df['Dominio'].value_counts(normalize=True).reset_index()
    domain_report.columns = ['Dominio', 'Porcentaje']
    domain_report['Porcentaje'] *= 100

    return ip_report, domain_report

# Mostrar menú principal
def show_menu():
    print("\n=== MENÚ DE ANÁLISIS DNS ===")
    print("1. Informe Total")
    print("2. Informe por Horas")
    print("3. Ver rango de fechas disponibles")
    print("4. Salir")
    choice = input("Seleccione una opción (1-4): ").strip()
    return choice

# Mostrar rango de fechas disponibles
def show_available_dates(servers_data):
    for server_name, server_df in servers_data.items():
        if not server_df.empty:
            min_date = server_df['Timestamp'].min()
            max_date = server_df['Timestamp'].max()
            print(f"\n{server_name}: {min_date} a {max_date}")
        else:
            print(f"\n{server_name}: No hay datos disponibles")

if __name__ == "__main__":
    print("=" * 60)
    print("DNS Generate Report Tool - BIND Servers")
    print("=" * 60)
    
    try:
        # Solicitar cantidad de servidores
        num_servers = int(input("\n¿Cuántos servidores BIND desea analizar?: ").strip())
        
        if num_servers < 1:
            print("Error: Debe especificar al menos 1 servidor.")
            exit(1)
        
        # Diccionario para almacenar datos de servidores
        servers_data = {}
        
        # Solicitar información de cada servidor
        print(f"\nIngrese la información de los {num_servers} servidor(s):\n")
        for i in range(1, num_servers + 1):
            server_name = input(f"Nombre identificador del servidor {i} (ej: primary, secondary, ns1): ").strip()
            server_path = input(f"Ruta del directorio para {server_name}: ").strip()
            
            if not server_name or not server_path:
                print("Error: El nombre y la ruta no pueden estar vacíos.")
                exit(1)
            
            # Patrón para los archivos CSV comprimidos
            file_pattern = "dns_capture_*.csv.gz"
            
            # Leer y concatenar los archivos
            try:
                server_df = read_and_concatenate_files(server_path, file_pattern)
                servers_data[server_name] = server_df
                print(f"✓ Datos cargados para {server_name}\n")
            except Exception as e:
                print(f"✗ Error al cargar datos de {server_name}: {str(e)}\n")
                continue
        
        if not servers_data:
            print("Error: No se pudo cargar datos de ningún servidor.")
            exit(1)
        
        # Menú interactivo
        while True:
            choice = show_menu()

            if choice == "1":
                # Informe total
                print("\n=== INFORME TOTAL ===")
                start_date = input("Ingrese la fecha de inicio (YYYY-MM-DD): ").strip()
                start_hour = int(input("Ingrese la hora de inicio (0-23): ").strip())
                end_date = input("Ingrese la fecha de fin (YYYY-MM-DD): ").strip()
                end_hour = int(input("Ingrese la hora de fin (0-23): ").strip())

                # Generar reportes para cada servidor
                for server_name, server_data in servers_data.items():
                    # Filtrar datos
                    filtered_data = filter_by_date_time(server_data, start_date, start_hour, end_date, end_hour)
                    
                    # Generar los reportes
                    ip_report, domain_report = generate_report(filtered_data, "_total")
                    if ip_report is not None:
                        ip_report.to_csv(f'reporte_ips_{server_name}_total.csv', index=False)
                        domain_report.to_csv(f'reporte_dominios_{server_name}_total.csv', index=False)
                        print(f"✓ Reportes {server_name} generados")

            elif choice == "2":
                # Informe por horas
                print("\n=== INFORME POR HORAS ===")
                start_date = input("Ingrese la fecha (YYYY-MM-DD): ").strip()
                start_hour = int(input("Ingrese la hora de inicio (0-23): ").strip())
                end_hour = int(input("Ingrese la hora de fin (0-23): ").strip())

                # Reemplazar guiones por guiones bajos en la fecha para el nombre del archivo
                date_formatted = start_date.replace("-", "")

                # Generar reportes para cada servidor
                for server_name, server_data in servers_data.items():
                    # Filtrar datos por rango de horas
                    hour_data = server_data[
                        (server_data['Timestamp'].dt.date == pd.to_datetime(start_date).date()) &
                        (server_data['Timestamp'].dt.hour >= start_hour) &
                        (server_data['Timestamp'].dt.hour <= end_hour)
                    ]
                    
                    # Generar los reportes
                    ip_report, domain_report = generate_report(hour_data, f"_horas_{start_hour}_{end_hour}")
                    if ip_report is not None:
                        ip_report.to_csv(f'reporte_ips_{server_name}_{date_formatted}_{start_hour:02d}_{end_hour:02d}.csv', index=False)
                        domain_report.to_csv(f'reporte_dominios_{server_name}_{date_formatted}_{start_hour:02d}_{end_hour:02d}.csv', index=False)
                        print(f"✓ Reportes {server_name} {start_date} {start_hour:02d}:00-{end_hour:02d}:59 generados")

            elif choice == "3":
                # Ver rango de fechas disponibles
                show_available_dates(servers_data)

            elif choice == "4":
                print("Saliendo del programa...")
                break

            else:
                print("Opción no válida. Por favor, seleccione 1, 2, 3 o 4.")
    
    except ValueError:
        print("Error: Debe ingresar un número válido de servidores.")
        exit(1)
    
    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario.")
        exit(0)
    
    except Exception as e:
        print(f"\nError: {str(e)}")
        exit(1)