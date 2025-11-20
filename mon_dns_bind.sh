#!/bin/bash

# Solicitar interfaz por teclado
read -p "Ingrese la interfaz de red a monitorear (ej: eth0, wlan0): " INTERFACE

# Validar que se ingresó una interfaz
if [ -z "$INTERFACE" ]; then
    echo "Error: Debe especificar una interfaz de red"
    exit 1
fi

OUTPUT_DIR="/var/Monitoreo"
ENABLE_DOMAIN=true   # ← cambia a false si no quieres analizar dominios
LOGFILE="$OUTPUT_DIR/dns_monitor.log"
DAY_TO_KEEP=7

exec > >(tee -a "$LOGFILE") 2>&1

CURRENT_HOUR=$(date '+%Y-%m-%d_%H')
CURRENT_CSV="$OUTPUT_DIR/dns_capture_${CURRENT_HOUR}.csv"

echo "Timestamp,IP_Origen,Tipo_Consulta,Dominio" > "$CURRENT_CSV"

trap 'gzip -f "$CURRENT_CSV" 2>/dev/null; exit' INT TERM

echo "Capturando en $INTERFACE -> $CURRENT_CSV"
echo ""
# Captura del trafico DNS (consultas estándar)
tcpdump -l -i "$INTERFACE" -n 'udp port 53 and udp[10] & 0x80 = 0' 2>/dev/null | while read -r line; do
    [[ ! "$line" =~ \\? ]] && continue
  
    NEW_HOUR=$(date '+%Y-%m-%d_%H')
    if [ "$NEW_HOUR" != "$CURRENT_HOUR" ]; then
        gzip -f "$CURRENT_CSV" &
        CURRENT_HOUR="$NEW_HOUR"
        CURRENT_CSV="$OUTPUT_DIR/dns_capture_${CURRENT_HOUR}.csv"
        echo "Timestamp,IP_Origen,Tipo_Consulta,Dominio" > "$CURRENT_CSV"
        echo "[$(date)] Nuevo archivo: $CURRENT_CSV"
    fi
        

    timestamp=$(date '+%Y-%m-%d %H:%M:%S')

    # Extraer IP origen usando solo Bash
    if [[ "$line" =~ IP[[:space:]]([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+)\.[0-9]+[[:space:]]*\> ]]; then
        ip="${BASH_REMATCH[1]}"
    else
        ip="N/A"
    fi

    # Determinar tipo de consulta
    if [[ "$line" =~ " AAAA?" ]]; then
        tipo="AAAA"
    elif [[ "$line" =~ " A?" ]]; then
        tipo="A"
    elif [[ "$line" =~ " MX?" ]]; then
        tipo="MX"
    elif [[ "$line" =~ " PTR?" ]]; then
        tipo="PTR"
    elif [[ "$line" =~ " TXT?" ]]; then
        tipo="TXT"
    else
        tipo="OTRO"
    fi

    # Extraer dominio (solo si está habilitado)
    if [ "$ENABLE_DOMAIN" = true ]; then
        # Captura el dominio justo después de "? "
        if [[ "$line" =~ \\?[[:space:]]*([^[:space:]\(]+) ]]; then
            dominio="${BASH_REMATCH[1]}"
        else
            dominio="N/A"
        fi
    else
        dominio="N/A"
    fi

    # Guardar si hay datos válidos
    if [ -n "$ip" ] && [ "$ip" != "N/A" ]; then
        echo "$timestamp,$ip,$tipo,$dominio" >> "$CURRENT_CSV"
        #echo "[$timestamp] $ip -> $tipo $dominio"
    fi
done 