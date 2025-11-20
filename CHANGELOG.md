# Changelog

Todos los cambios notables en este proyecto se documentarán en este archivo.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [0.2.2] - 2025-11-20

### Mejorado
- Implementación de entrada dinámica de número de servidores
- Solicita cantidad de servidores antes de pedir rutas
- Soporte para N servidores (sin límite predefinido)
- Mejora de flujo de usuario en ambos scripts
- Mayor coherencia entre documentación e implementación

## [0.2.1] - 2025-11-20

### Mejorado
- Generalización de servidores PRI/SEC a variables dinámicas
- Soporte para múltiples servidores BIND (sin límite)
- Nombres identificadores personalizables para cada servidor
- Documentación actualizada con referencias a servidores BIND genéricos
- Ejemplos prácticos de uso con diferentes configuraciones

## [0.2.0] - 2025-11-20

### Añadido
- Script `generate_report.py` para generar reportes de IPs y dominios
- Menú interactivo en `generate_report.py` con opciones de análisis
- Soporte para análisis separados de servidores PRI y SEC
- Reportes por rango de fechas y horas
- Información de fecha y hora en nombres de archivos CSV
- Manejo mejorado de errores en lectura de archivos

### Mejorado
- Mejor documentación en README.md
- Mejor estructura del proyecto con carpetas PRI/SEC
- Manejo más robusto de archivos dañados con `on_bad_lines='skip'`
- Mensajes de error más descriptivos

### Documentación
- Creado archivo CONTRIBUTING.md
- Creado archivo CHANGELOG.md
- Actualizado README.md con ejemplos de uso completos
- Documentación de formato de archivos CSV

## [0.1.0] - 2025-11-07

### Inicial
- Script `dns_analysis.py` para análisis de tráfico DNS
- Generación de gráficos interactivos con Plotly
- Soporte para múltiples archivos CSV comprimidos
- Configuración de intervalos de tiempo personalizado
