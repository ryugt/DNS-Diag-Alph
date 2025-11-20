# DNS Analysis Tool - BIND

Herramienta de análisis de tráfico DNS para servidores BIND que incluye captura automática de datos, procesamiento y visualización interactiva de consultas DNS.

## Descripción

Este proyecto proporciona un conjunto de herramientas para:
1. **Capturar** consultas DNS desde servidores BIND usando TCPDUMP
2. **Procesar** capturas de tráfico DNS almacenadas en archivos CSV comprimidos (gzip)
3. **Analizar** y generar gráficos interactivos y reportes detallados

Agrupa los datos por intervalos de tiempo y genera visualizaciones interactivas utilizando Plotly para analizar la cantidad de consultas DNS (hits) a lo largo del tiempo.

## Características

- **Captura de datos**: Script BASH (`mon_dns_bind.sh`) para capturar consultas DNS con TCPDUMP
- Automatización horaria de capturas de tráfico DNS
- Exportación de datos a archivos CSV comprimidos (gzip)
- Lectura y concatenación automática de múltiples archivos CSV comprimidos (.gz)
- Procesamiento de datos con agrupación temporal configurable
- Generación de gráficos interactivos HTML con Plotly
- Análisis de patrones de tráfico DNS
- Reportes separados por múltiples servidores BIND
- Generación de reportes de IPs y dominios con porcentajes
- Análisis dinámico por rango de fechas y horas
- Manejo robusto de errores en archivos dañados
- Entrada dinámica: Soporte para N servidores (sin límite)

## Requisitos

- Python 3.7+
- TCPDUMP (para captura de tráfico DNS)
- Dependencias Python:
  - pandas >= 2.0.0
  - plotly >= 5.0.0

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

### Script 0: Captura de Tráfico DNS (`mon_dns_bind.sh`)

1. Ejecutar el script (requiere permisos de administrador):
```bash
sudo bash mon_dns_bind.sh
```

2. El script automáticamente:
   - Captura consultas DNS usando TCPDUMP en puerto 53
   - Genera archivos CSV cada hora
   - Comprime los datos en formato gzip
   - Almacena los archivos en directorios organizados

### Script 1: Análisis DNS con Gráficos Dinámicos (`dns_analysis.py`)

1. Ejecutar el script:
```bash
python dns_analysis.py
```

2. Responder a las preguntas interactivas:
   - ¿Cuántos servidores BIND desea analizar?
   - Nombre e identificador de cada servidor
   - Ruta de directorios con archivos de captura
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

2. Responder a las preguntas interactivas:
   - ¿Cuántos servidores BIND desea analizar?
   - Nombre e identificador de cada servidor
   - Ruta de directorios con archivos de captura

3. Seleccionar opción del menú:
   - **Opción 1**: Informe Total (requiere rango de fechas y horas)
   - **Opción 2**: Informe por Horas (requiere fecha y rango horario específico)
   - **Opción 3**: Ver rango de fechas disponibles
   - **Opción 4**: Salir

4. Los reportes se generarán como archivos CSV para cada servidor:
   - `reporte_ips_servidor1_YYYYMMDD_HH_HH.csv`
   - `reporte_dominios_servidor1_YYYYMMDD_HH_HH.csv`
   - Y así para todos los servidores configurados

## Estructura del Proyecto

```
DNS-Analisis-Bind/
├── mon_dns_bind.sh          # Script BASH de captura de tráfico DNS
├── dns_analysis.py          # Script de análisis con gráficos dinámicos
├── generate_report.py       # Script generador de reportes
├── Files/                   # Directorio con archivos de captura DNS
│   ├── servidor1/           # Archivos del servidor BIND 1
│   │   └── dns_capture_*.csv.gz
│   ├── servidor2/           # Archivos del servidor BIND 2
│   │   └── dns_capture_*.csv.gz
│   └── servidorN/           # Archivos del servidor BIND N
│       └── dns_capture_*.csv.gz
├── requirements.txt         # Dependencias Python
├── README.md               # Este archivo
├── CONTRIBUTING.md         # Guía para contribuidores
├── CHANGELOG.md            # Historial de cambios
├── EXAMPLES.md             # Ejemplos de uso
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

### Captura de Tráfico (mon_dns_bind.sh)

Edita el script para configurar:
- Directorios de salida
- Frecuencia de captura
- Opciones de TCPDUMP
- Retención de archivos

### DNS Analysis (Gráficos)

El intervalo de agrupación se configura interactivamente:
```
Opciones: '5min', '10min', '15min', '30min', '1H', '2H', etc.
```

### Generate Report (Reportes)

Los reportes se generan dinámicamente según:
- Rango de fechas seleccionado
- Rango de horas específico
- Servidores BIND configurados

## Salida

### mon_dns_bind.sh
- Archivos CSV comprimidos: `dns_capture_YYYY-MM-DD_HH.csv.gz`
- Estructura: Timestamp, IP_Origen, Tipo_Consulta, Dominio

### dns_analysis.py
- `grafico_servidor1.html`: Gráfico interactivo del servidor 1
- `grafico_servidor2.html`: Gráfico interactivo del servidor 2
- `grafico_servidorN.html`: Gráfico interactivo del servidor N

### generate_report.py
- `reporte_ips_servidor1_*.csv`: Listado de IPs y cantidad de consultas
- `reporte_dominios_servidor1_*.csv`: Listado de dominios y porcentaje de consultas
- Y así para todos los servidores configurados

## Contribuciones

Las contribuciones son bienvenidas. Por favor, consulta [CONTRIBUTING.md](CONTRIBUTING.md) para más detalles sobre cómo contribuir.

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT. Ver [LICENSE](LICENSE) para más detalles.

## Autor

Proyecto desarrollado para análisis de seguridad y administración de sistemas (SGAD 2024).

## Historial de Cambios

Ver [CHANGELOG.md](CHANGELOG.md) para el historial completo de versiones y cambios.
