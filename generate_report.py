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
    print("2. Informe por Horas (con rango de fechas)")
    print("3. Informe por IPs y Horas")
    print("4. Ver rango de fechas disponibles")
    print("5. Salir")
    choice = input("Seleccione una opción (1-5): ").strip()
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
                # Informe por horas (puede consolidar múltiples días)
                print("\n=== INFORME POR HORAS ===")
                print("Puede generar reportes para un solo día o consolidar múltiples días.")

                start_date = input("Ingrese la fecha de inicio (YYYY-MM-DD): ").strip()
                start_hour = int(input("Ingrese la hora de inicio (0-23): ").strip())
                end_date = input("Ingrese la fecha de fin (YYYY-MM-DD, presione Enter para usar la fecha de inicio): ").strip()

                # Si no se ingresa fecha de fin, usar la fecha de inicio
                if not end_date:
                    end_date = start_date

                end_hour = int(input("Ingrese la hora de fin (0-23): ").strip())

                # Validar fechas
                try:
                    start_dt = pd.to_datetime(start_date)
                    end_dt = pd.to_datetime(end_date)

                    if start_dt > end_dt:
                        print("Error: La fecha de inicio no puede ser posterior a la fecha de fin.")
                        continue

                    # Crear timestamps completos para el filtro
                    start_datetime = pd.to_datetime(f"{start_date} {start_hour:02d}:00:00")
                    end_datetime = pd.to_datetime(f"{end_date} {end_hour:02d}:59:59")

                except Exception as e:
                    print(f"Error al procesar las fechas: {e}")
                    continue

                # Determinar si es un solo día o rango de días
                is_single_day = (start_date == end_date)

                # Formatear nombres de archivo
                start_date_formatted = start_date.replace("-", "")
                end_date_formatted = end_date.replace("-", "")

                if is_single_day:
                    file_suffix = f"{start_date_formatted}_{start_hour:02d}_{end_hour:02d}"
                    description = f"{start_date} {start_hour:02d}:00-{end_hour:02d}:59"
                else:
                    file_suffix = f"{start_date_formatted}_{start_hour:02d}_a_{end_date_formatted}_{end_hour:02d}"
                    description = f"{start_date} {start_hour:02d}:00 a {end_date} {end_hour:02d}:59"

                # Generar reportes para cada servidor
                for server_name, server_data in servers_data.items():
                    # Filtrar datos por rango de fechas y horas
                    hour_data = server_data[
                        (server_data['Timestamp'] >= start_datetime) &
                        (server_data['Timestamp'] <= end_datetime)
                    ]

                    # Generar los reportes
                    ip_report, domain_report = generate_report(hour_data, f"_horas")
                    if ip_report is not None:
                        ip_filename = f'reporte_ips_{server_name}_{file_suffix}.csv'
                        domain_filename = f'reporte_dominios_{server_name}_{file_suffix}.csv'

                        ip_report.to_csv(ip_filename, index=False)
                        domain_report.to_csv(domain_filename, index=False)

                        print(f"✓ Reportes {server_name} ({description}) generados")
                        print(f"  - {ip_filename}")
                        print(f"  - {domain_filename}")

            elif choice == "3":
                # Informe por IPs y Horas
                print("\n=== INFORME POR IPS Y HORAS ===")
                ip_input = input("Ingrese las IPs origen separadas por comas: ").strip()
                if not ip_input:
                    print("Error: Debe ingresar al menos una IP.")
                    continue
                
                target_ips = [ip.strip() for ip in ip_input.split(',')]
                
                print("Puede generar reportes para un solo día o consolidar múltiples días.")

                start_date = input("Ingrese la fecha de inicio (YYYY-MM-DD): ").strip()
                start_hour = int(input("Ingrese la hora de inicio (0-23): ").strip())
                end_date = input("Ingrese la fecha de fin (YYYY-MM-DD, presione Enter para usar la fecha de inicio): ").strip()

                # Si no se ingresa fecha de fin, usar la fecha de inicio
                if not end_date:
                    end_date = start_date

                end_hour = int(input("Ingrese la hora de fin (0-23): ").strip())

                # Validar fechas
                try:
                    start_dt = pd.to_datetime(start_date)
                    end_dt = pd.to_datetime(end_date)

                    if start_dt > end_dt:
                        print("Error: La fecha de inicio no puede ser posterior a la fecha de fin.")
                        continue

                    # Crear timestamps completos para el filtro
                    start_datetime = pd.to_datetime(f"{start_date} {start_hour:02d}:00:00")
                    end_datetime = pd.to_datetime(f"{end_date} {end_hour:02d}:59:59")

                except Exception as e:
                    print(f"Error al procesar las fechas: {e}")
                    continue

                # Determinar si es un solo día o rango de días
                is_single_day = (start_date == end_date)

                # Formatear nombres de archivo
                start_date_formatted = start_date.replace("-", "")
                end_date_formatted = end_date.replace("-", "")

                if is_single_day:
                    file_suffix = f"{start_date_formatted}_{start_hour:02d}_{end_hour:02d}"
                    description = f"{start_date} {start_hour:02d}:00-{end_hour:02d}:59"
                else:
                    file_suffix = f"{start_date_formatted}_{start_hour:02d}_a_{end_date_formatted}_{end_hour:02d}"
                    description = f"{start_date} {start_hour:02d}:00 a {end_date} {end_hour:02d}:59"

                # Generar reportes para cada servidor
                for server_name, server_data in servers_data.items():
                    # Filtrar datos por rango de fechas y horas
                    time_filtered_data = server_data[
                        (server_data['Timestamp'] >= start_datetime) &
                        (server_data['Timestamp'] <= end_datetime)
                    ]
                    
                    # Filtrar por IPs
                    filtered_data = time_filtered_data[time_filtered_data['IP_Origen'].isin(target_ips)]
                    
                    if filtered_data.empty:
                        print(f"No se encontraron datos para las IPs especificadas en {server_name} durante el periodo indicado.")
                        continue

                    # Generar los reportes
                    ip_report, domain_report = generate_report(filtered_data, f"_ips_filtradas")
                    if ip_report is not None:
                        ip_filename = f'reporte_ips_{server_name}_ips_filtradas_{file_suffix}.csv'
                        domain_filename = f'reporte_dominios_{server_name}_ips_filtradas_{file_suffix}.csv'
                        detail_filename = f'reporte_detalle_{server_name}_ips_filtradas_{file_suffix}.csv'

                        ip_report.to_csv(ip_filename, index=False)
                        domain_report.to_csv(domain_filename, index=False)
                        
                        # Exportar reporte detallado con horas
                        target_columns = ['Timestamp', 'IP_Origen', 'Tipo_Consulta', 'Dominio']
                        # Verificar si existen las columnas, si no, exportar todo
                        if all(col in filtered_data.columns for col in target_columns):
                            filtered_data[target_columns].to_csv(detail_filename, index=False)
                        else:
                            filtered_data.to_csv(detail_filename, index=False)

                        print(f"✓ Reportes filtrados por IP para {server_name} ({description}) generados")
                        print(f"  - {ip_filename}")
                        print(f"  - {domain_filename}")
                        print(f"  - {detail_filename}")

            elif choice == "4":
                # Ver rango de fechas disponibles
                show_available_dates(servers_data)

            elif choice == "5":
                print("Saliendo del programa...")
                break

            else:
                print("Opción no válida. Por favor, seleccione 1, 2, 3, 4 o 5.")
    
    except ValueError:
        print("Error: Debe ingresar un número válido de servidores.")
        exit(1)
    
    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario.")
        exit(0)
    
    except Exception as e:
        print(f"\nError: {str(e)}")
        exit(1)