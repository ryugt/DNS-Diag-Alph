# Ejemplos de Uso

## Ejemplo 1: Análisis de Gráficos DNS

```bash
# Activar entorno virtual
source .venv/bin/activate

# Ejecutar el script
python dns_analysis.py

# Cuando se solicite:
# ¿Cuántos servidores BIND desea analizar?: 2
# Nombre identificador del servidor 1: primary
# Ruta del directorio para primary: Files/primary/
# Nombre identificador del servidor 2: secondary
# Ruta del directorio para secondary: Files/secondary/
# Ingrese el intervalo de tiempo para la sumatoria de hits: 10min

# Se generarán:
# - grafico_primary.html
# - grafico_secondary.html
```

## Ejemplo 2: Generar Reportes Totales

```bash
# Ejecutar el script
python generate_report.py

# Cuando se solicite:
# ¿Cuántos servidores BIND desea analizar?: 2
# Nombre identificador del servidor 1: primary
# Ruta del directorio para primary: Files/primary/
# Nombre identificador del servidor 2: secondary
# Ruta del directorio para secondary: Files/secondary/

# En el menú, seleccionar opción 1 (Informe Total)
# - Ingrese la fecha de inicio: 2025-11-17
# - Ingrese la hora de inicio (0-23): 00
# - Ingrese la fecha de fin: 2025-11-19
# - Ingrese la hora de fin (0-23): 23

# Se generarán:
# - reporte_ips_primary_total.csv
# - reporte_dominios_primary_total.csv
# - reporte_ips_secondary_total.csv
# - reporte_dominios_secondary_total.csv
```

## Ejemplo 3: Generar Reportes por Horas

```bash
# Ejecutar el script
python generate_report.py

# Cuando se solicite:
# ¿Cuántos servidores BIND desea analizar?: 2
# Nombre identificador del servidor 1: ns1
# Ruta del directorio para ns1: Files/ns1/
# Nombre identificador del servidor 2: ns2
# Ruta del directorio para ns2: Files/ns2/

# En el menú, seleccionar opción 2 (Informe por Horas)
# - Ingrese la fecha: 2025-11-17
# - Ingrese la hora de inicio (0-23): 08
# - Ingrese la hora de fin (0-23): 17

# Se generarán:
# - reporte_ips_ns1_20251117_08_17.csv
# - reporte_dominios_ns1_20251117_08_17.csv
# - reporte_ips_ns2_20251117_08_17.csv
# - reporte_dominios_ns2_20251117_08_17.csv
```

## Ejemplo 4: Ver Rango de Fechas Disponibles

```bash
# Ejecutar el script
python generate_report.py

# En el menú, seleccionar opción 3 (Ver rango de fechas disponibles)

# Se mostrará:
# Datos servidor1: 2025-11-07 00:00:00 a 2025-11-19 23:59:59
# Datos servidor2: 2025-11-07 00:00:00 a 2025-11-19 23:59:59
```

## Interpretación de Reportes

### Reporte de IPs
- **IP_Origen**: Dirección IP del cliente que realizó la consulta
- **Cantidad_Consultas**: Número total de consultas DNS realizadas desde esa IP

### Reporte de Dominios
- **Dominio**: Nombre de dominio consultado
- **Porcentaje**: Porcentaje de todas las consultas que corresponden a ese dominio

## Formato de Gráficos

Los archivos HTML generados contienen gráficos interactivos donde puedes:
- Pasar el mouse sobre los puntos para ver valores exactos
- Hacer zoom en áreas específicas
- Descargar la imagen del gráfico
- Usar herramientas de navegación en la barra superior

## Casos de Uso Reales

### Monitoreo de Servidores BIND

```bash
# Analizar tráfico de los servidores primarios y secundarios
python dns_analysis.py
# Ingresar rutas a directorios de ambos servidores
# Revisar grafico_primary.html y grafico_secondary.html
```

### Análisis de Hora Pico

```bash
# Generar reportes para las horas con mayor tráfico
python generate_report.py
# Opción 2: Informe por Horas
# Analizar período de 08:00 a 18:00 (horario laboral)
```

### Investigación de Anomalías

```bash
# Comparar reportes entre servidores BIND para identificar diferencias
python generate_report.py
# Opción 1: Informe Total
# Comparar reporte_dominios_servidor1 y reporte_dominios_servidor2
```
