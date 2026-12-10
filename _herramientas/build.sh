#!/bin/sh
# Regenera todas las páginas de Finanzas con Lucas con la marca aplicada.
# Se corre desde cualquier carpeta: sh _herramientas/build.sh
set -e; cd "$(dirname "$0")"
export PYTHONUTF8=1
# Busca un Python que funcione (en Windows "python3" puede ser un acceso directo vacío de la tienda)
for c in "$PYTHON" python3 python py "$LOCALAPPDATA/Programs/Python/Python312/python.exe"; do
  [ -n "$c" ] && "$c" -c 'import sys' >/dev/null 2>&1 && PY="$c" && break
done
[ -n "$PY" ] || { echo "No encontré Python instalado"; exit 1; }
"$PY" gen.py >/dev/null; "$PY" gen2.py; "$PY" gen3.py; "$PY" vivo.py >/dev/null; "$PY" marca_apps.py >/dev/null; "$PY" og.py >/dev/null; "$PY" version.py; echo listo
