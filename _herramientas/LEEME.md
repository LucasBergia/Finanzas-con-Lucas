# Herramientas para regenerar el sitio

Se corren desde la carpeta del repo, en cualquier computadora con Python 3 y Google Chrome:

```sh
pip install segno playwright
sh _herramientas/build.sh
```

`build.sh` busca solo un Python que funcione y regenera todas las páginas. Se puede correr las veces que haga falta: el resultado es siempre el mismo.

- `gen.py`, `gen2.py`, `gen3.py`: generan las calculadoras y la app Mis finanzas. Los arreglos van acá, no en el HTML, porque cada corrida lo pisa.
- `index.html` (inicio) y `cuotas-vs-contado/index.html` están hechos a mano: se editan directo, y los scripts sólo les agregan la marca y los datos vivos.
- `vivo.py`: tasas e inflación que se actualizan solas (cuotas, meta de ahorro, dónde dejar la plata).
- `contacto.py`: bloque de WhatsApp con QR y el mensaje de cada app.
- `numeros.py`: pone los puntos de miles mientras se escribe en los campos de montos de todas las apps. Un campo de montos nuevo se suma en su lista `MILES` (o con `data-miles` en el HTML).
- `marca_apps.py`: encabezado, pie, Bianca pregunta, metadatos y tarjetas del inicio.
- `version.py`: guarda la versión del sitio en `version.json`. Quien tiene una herramienta abierta recibe los cambios solo, en menos de un minuto, sin perder lo que había cargado.
- `og.py`: imágenes para compartir (usa el Chrome instalado).

Datos que se cargan solos, en cada visita:
- Banco Central (api.bcra.gob.ar): inflación mensual de INDEC (variable 27), inflación esperada REM (29), dólar oficial minorista (4) y mayorista (5), tasa de préstamos personales (14), ICL (40) y el Régimen de Transparencia con la tasa y el CFT de cada banco (préstamos personales, prendarios e hipotecarios).
- ARCA (arca.gob.ar): tabla vigente de categorías del monotributo.
- ArgentinaDatos: dólar MEP (no tiene fuente oficial), tasas de plazo fijo y fondos money market.
- data912: precios de BYMA y su historial, que también sirve para detectar splits. Binance: cripto.

Datos manuales que quedan:
- Tabla del monotributo en `gen2.py`: la página lee la vigente de arca.gob.ar en cada visita; la guardada (agosto de 2026) es sólo el respaldo si ARCA no responde. Conviene actualizarla cada febrero y agosto.
- Ejemplos de tasas por tipo de préstamo en `gen.py` (publicadas en noviembre de 2026).
