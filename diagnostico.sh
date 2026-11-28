#!/bin/bash
# diagnostico.sh - Reporte del estado del entorno
# Proyecto: Clasificador de commits - Equipo Tiffany

echo "=== SISTEMA ==="
uname -a
echo ""
echo "=== MEMORIA ==="
free -h
echo ""
echo "=== DISCO ==="
df -h /
echo ""
echo "=== VERSIONES ==="
git --version 2>/dev/null || echo "git NO instalado"
python3 --version 2>/dev/null || echo "python3 NO instalado"
docker --version 2>/dev/null || echo "docker NO instalado"
docker compose version 2>/dev/null || echo "compose NO instalado"
ollama --version 2>/dev/null || echo "ollama NO instalado"
echo ""
echo "=== SERVICIOS ==="
systemctl is-active docker 2>/dev/null || echo "docker inactivo"
echo ""
echo "=== CONTENEDORES ==="
docker ps -a 2>/dev/null || true
echo ""
echo "=== MODELOS ==="
ollama list 2>/dev/null || true
echo ""
echo "=== FIN DEL DIAGNOSTICO ==="
