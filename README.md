# DNS Analysis Tool - BIND

Herramienta de análisis de datos DNS que procesa capturas de tráfico DNS desde archivos CSV comprimidos y genera visualizaciones interactivas.

## Descripción

Este proyecto analiza capturas de tráfico DNS almacenadas en archivos CSV comprimidos (gzip), agrupa los datos por intervalos de tiempo y genera gráficos interactivos utilizando Plotly para visualizar la cantidad de consultas DNS (hits) a lo largo del tiempo.

## Características

- Lectura y concatenación automática de múltiples archivos CSV comprimidos (.gz)
- Procesamiento de datos con agrupación temporal configurable
- Generación de gráficos interactivos HTML con Plotly
- Análisis de patrones de tráfico DNS
- Reportes separados por múltiples servidores BIND
- Generación de reportes de IPs y dominios con porcentajes
- Análisis por rango de fechas y horas
- Manejo robusto de errores en archivos dañados

## Requisitos

- Python 3.7+
- pandas
- plotly

## Instalación

1. Clonar el repositorio:
```bash
git clone <repository-url>
cd DNS-Analisis-Bind
```

2. Crear un entorno virtual (recomendado):
```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
```

3. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

### Script 1: Análisis DNS con Gráficos Dinámicos (`dns_analysis.py`)

1. Ejecutar el script:
```bash
python dns_analysis.py
```

2. Cuando se solicite, ingresar:
   - Rutas de directorios con archivos de captura de servidores BIND (ej: Primary, Secondary, etc.)
   - Intervalo de tiempo para agrupar datos (ej: '10min', '1H', '5min')

3. El script generará archivos HTML con gráficos interactivos para cada servidor:
   - `grafico_servidor1.html` - Gráfico del servidor 1
   - `grafico_servidor2.html` - Gráfico del servidor 2
   - `grafico_servidorN.html` - Gráfico del servidor N

### Script 2: Generador de Reportes (`generate_report.py`)

1. Ejecutar el script:
```bash
python generate_report.py
```

2. Ingresar:
   - Rutas de directorios con archivos de captura de servidores BIND
   - Nombres identificadores para cada servidor (ej: primary, secondary, ns1, ns2)

3. Seleccionar opción del menú:
   - **Opción 1**: Informe Total (requiere rango de fechas y horas)
   - **Opción 2**: Informe por Horas (requiere fecha y rango horario específico)
   - **Opción 3**: Ver rango de fechas disponibles
   - **Opción 4**: Salir

4. Los reportes se generarán como archivos CSV para cada servidor:
   - `reporte_ips_servidor1_YYYYMMDD_HH_HH.csv`
   - `reporte_dominios_servidor1_YYYYMMDD_HH_HH.csv`
   - `reporte_ips_servidor2_YYYYMMDD_HH_HH.csv`
   - `reporte_dominios_servidor2_YYYYMMDD_HH_HH.csv`

## Estructura del Proyecto

```
DNS-Analisis-Bind/
├── dns_analysis.py          # Script de análisis con gráficos dinámicos
├── generate_report.py       # Script generador de reportes
├── Files/                   # Directorio con archivos de captura DNS
│   ├── servidor1/           # Archivos del servidor BIND 1
│   │   └── dns_capture_*.csv.gz
│   ├── servidor2/           # Archivos del servidor BIND 2
│   │   └── dns_capture_*.csv.gz
│   └── servidorN/           # Archivos del servidor BIND N
│       └── dns_capture_*.csv.gz
├── requirements.txt         # Dependencias del proyecto
├── README.md               # Este archivo
├── .gitignore              # Archivos ignorados por Git
└── .venv/                  # Entorno virtual (Python 3.7+)
```

## Formato de Archivos de Entrada

Los archivos CSV deben:
- Estar comprimidos con gzip (.gz)
- Contener las siguientes columnas:
  - `Timestamp`: Fecha y hora (formato ISO 8601)
  - `IP_Origen`: Dirección IP del cliente
  - `Tipo_Consulta`: Tipo de consulta DNS (A, AAAA, MX, etc.)
  - `Dominio`: Nombre de dominio consultado

Ejemplo de nombre de archivo: `dns_capture_2025-11-07_00.csv.gz`

Ejemplo de contenido CSV:
```
Timestamp,IP_Origen,Tipo_Consulta,Dominio
2025-11-07 08:00:00,10.1.76.41,A,estaticos-cdn.lne.es.
2025-11-07 08:00:15,10.1.76.42,MX,mail.example.com.
```

## Configuración

### DNS Analysis (Gráficos)

Puede modificar el intervalo de agrupación temporal en el script `dns_analysis.py`:

```python
# Cambiar el intervalo según necesidad
interval = '10min'  # Opciones: '5min', '15min', '1H', '30min', etc.
```

### Generate Report (Reportes)

Los reportes se generan dinámicamente según las fechas y horas ingresadas por el usuario en el menú interactivo.

## Salida

### dns_analysis.py
- `grafico_PRI.html`: Gráfico interactivo de consultas DNS del servidor primario
- `grafico_SEC.html`: Gráfico interactivo de consultas DNS del servidor secundario

### generate_report.py
- `reporte_ips_PRI_*.csv`: Listado de IPs y cantidad de consultas (servidor primario)
- `reporte_dominios_PRI_*.csv`: Listado de dominios y porcentaje de consultas (servidor primario)
- `reporte_ips_SEC_*.csv`: Listado de IPs y cantidad de consultas (servidor secundario)
- `reporte_dominios_SEC_*.csv`: Listado de dominios y porcentaje de consultas (servidor secundario)

## Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request para sugerencias o mejoras.

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Autor

Proyecto desarrollado para análisis de seguridad y administración de sistemas (SGAD 2024).
