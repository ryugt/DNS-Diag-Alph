# Resumen del Proyecto - DNS Analysis Bind

## 📋 Descripción General

Herramienta de análisis de tráfico DNS que procesa capturas de datos desde archivos CSV comprimidos y genera visualizaciones interactivas y reportes detallados.
Incluido el script para sistemas Linux, con el objetivo de usar el TCPDUMP para la obtencion de las consultas al puerto 53 *(consultas DNS)*

## 🎯 Objetivos Alcanzados

✅ **Lectura y procesamiento**: Concatenación automática de múltiples archivos CSV.gz
✅ **Análisis visual**: Gráficos interactivos con Plotly para múltiples servidores BIND
✅ **Reportes**: Generación de reportes de IPs y dominios
✅ **Flexibilidad**: Soporte para análisis de múltiples servidores (no limitado a 2)
✅ **Personalización**: Nombres identificadores personalizables para cada servidor
✅ **Robustez**: Manejo de errores en archivos dañados
✅ **Documentación**: Completa y clara

## 📁 Archivos Principales

| Archivo | Descripción |
|---------|-------------|
| `dns_analysis.py` | Script para generar gráficos dinámicos |
| `generate_report.py` | Script para generar reportes en CSV |
| `mon_dns_bind.sh` | Script BASH capturar consultas DNS y guardarlos en archivos CVS cada hora en formato compreso |
| `requirements.txt` | Dependencias del proyecto |
| `README.md` | Documentación principal |
| `CONTRIBUTING.md` | Guía para contribuidores |
| `CHANGELOG.md` | Historial de cambios |
| `EXAMPLES.md` | Ejemplos de uso |
| `VALIDATION.md` | Checklist de validación |
| `.gitignore` | Configuración para Git |

## 🚀 Funcionalidades

### dns_analysis.py
- Lectura de múltiples archivos CSV comprimidos
- Agrupación de datos por intervalos configurable
- Generación de gráficos interactivos para múltiples servidores BIND
- Manejo robusto de errores

### generate_report.py
- Menú interactivo con 4 opciones
- Análisis total por rango de fechas
- Análisis por rango de horas específico
- Visualización de fechas disponibles
- Generación de reportes de IPs y dominios
- Nombres descriptivos con identificador de servidor y fecha/hora

### mon_dns_bind.sh
- Captura de consultas DNS usando TCPDUMP en puerto 53
- Automatización horaria de capturas de tráfico DNS
- Exportación de datos a archivos CSV comprimidos (gzip)
- Rotación y almacenamiento de archivos por hora
- Integración con scripts de análisis Python

## 📊 Tipos de Salida

### Gráficos (HTML interactivos)
- `grafico_servidor1.html` - Tráfico del servidor BIND 1
- `grafico_servidor2.html` - Tráfico del servidor BIND 2
- `grafico_servidorN.html` - Tráfico del servidor BIND N

### Reportes (CSV)
- `reporte_ips_servidor1_*.csv` - Análisis de IPs
- `reporte_dominios_servidor1_*.csv` - Análisis de dominios
- `reporte_ips_servidor2_*.csv` - Análisis de IPs
- `reporte_dominios_servidor2_*.csv` - Análisis de dominios
- Y así para todos los servidores BIND configurados

## 🔧 Requisitos Técnicos

- Python 3.7+
- pandas >= 2.0.0
- plotly >= 5.0.0

## 📝 Instalación Rápida

```bash
# 1. Clonar repositorio
git clone https://github.com/usuario/DNS-Analisis-Bind.git
cd DNS-Analisis-Bind

# 2. Crear entorno virtual
python -m venv .venv
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar script
python dns_analysis.py
# o
python generate_report.py
```

## 📈 Flujo de Uso Típico

1. **Preparación**: Organizar archivos CSV.gz en directorios para cada servidor BIND, obtenidos con la ejecucion del script `mon_dns_bind.sh` en el servidor BIND
2. **Análisis gráfico**: Ejecutar `dns_analysis.py` para visualización temporal
3. **Reportes**: Ejecutar `generate_report.py` para análisis detallado de cada servidor
4. **Revisión**: Abrir archivos HTML en navegador o CSV en editor

## 🛠️ Características Destacadas

- **Escalabilidad**: Maneja múltiples servidores BIND automáticamente
- **Flexibilidad**: Intervalos, rangos y nombres de servidores configurables
- **Confiabilidad**: Continúa procesando incluso con archivos dañados
- **Interactividad**: Gráficos que permiten zoom y exploración
- **Claridad**: Reportes con información percentual y totales
- **Generalización**: No limitado a configuraciones de 2 servidores

## 📚 Documentación Incluida

- ✅ README.md - Guía completa
- ✅ CONTRIBUTING.md - Para colaboradores
- ✅ CHANGELOG.md - Historial de versiones
- ✅ EXAMPLES.md - Casos de uso prácticos
- ✅ VALIDATION.md - Checklist de validación
- ✅ Docstrings en código Python

## ✨ Mejoras Futuras Sugeridas

1. Tests unitarios y de integración
2. Interfaz gráfica (GUI)
3. Exportación a formatos adicionales (JSON, XLSX)
4. Sistema de logging más robusto
5. Análisis estadísticos avanzados
6. Soporte para bases de datos

## 📄 Licencia

MIT - Código abierto

## 👤 Autor

Proyecto desarrollado para ryuGT

## 🎓 Versiones
- **v1.0.2** (2025-11-20): Se modifica el script de reportes para el reporte por fechas (de inicio a fin)
- **v1.0.1** (2025-11-20): Se aumenta el script para captura de peticiones DNS
- **v1.0.0** (2025-11-20): Subido al repositorio en GITHUB
- **v0.2.0** (2025-11-20): Generador de reportes y menú interactivo
- **v0.1.0** (2025-11-07): Análisis con gráficos dinámicos

---

**Estado**: ✅ LISTO PARA PRODUCCIÓN

El proyecto está completamente documentado, funcional y listo para ser subido a GitHub.
