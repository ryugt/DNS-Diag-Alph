#!/bin/bash

# Script para limpiar archivos generados antes de subir a GitHub

echo "Limpiando archivos de resultados..."

# Eliminar gráficos HTML
rm -f grafico_*.html output_plot.html

# Eliminar reportes CSV
rm -f reporte_*.csv

echo "✅ Archivos de resultados limpiados correctamente"
echo ""
echo "Archivos eliminados:"
echo "  - Gráficos HTML (grafico_*.html)"
echo "  - Reportes CSV (reporte_*.csv)"
echo ""
echo "Ahora puedes hacer git add . y git commit"
