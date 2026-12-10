"""Campos de montos con los puntos de miles puestos mientras se escribe.

Problema que resuelve: si en un campo con "1.000.000" se borraba hasta "1." y se
escribía un 7, quedaba "1.7" y la calculadora lo leía como 1,7 en vez de 1.700.000.

Cómo funciona, en todos los campos marcados con data-miles:
- En cada tecla se vuelve a escribir el número con sus puntos de miles
  ("1" -> "17" -> "170" -> "1.700" -> ... -> "1.700.000"), así nunca queda un punto suelto.
- El punto siempre es separador de miles, como se escribe en Argentina; la coma es la de los decimales.
  Excepción: "0.5" se toma como 0,5 (nadie escribe miles empezando con cero).
- Borrar sobre un punto borra el número de al lado (si no, el punto volvería a aparecer).
- El cursor queda donde estaba aunque se agreguen o quiten puntos.

marca_apps.py lo agrega a todas las páginas (también a las hechas a mano) y marca los campos de MILES.
Para un campo nuevo de montos: sumar su id acá, o ponerle data-miles en el HTML.
"""
import re

# Campos de montos de cada página (los porcentajes, plazos y días quedan como están)
MILES = {
    'cuotas-vs-contado': ['precioContado', 'financiado', 'cuotaDirecta'],
    'pago-minimo-tarjeta': ['saldo', 'piso'],
    'meta-de-ahorro': ['obj', 'ini'],
    'prestamo-fijo-vs-uva': ['monto'],
    'rendimiento-real': ['ini', 'fin'],
    'pesos-a-dolares-historico': ['monto'],
    'actualizacion-alquiler': ['monto'],
    'aguinaldo': ['mejor'],
    'monotributo': ['fact'],
    'donde-dejar-la-plata': ['monto'],
    'mis-finanzas': ['mMonto', 'cMonto', 'oCan', 'oPre', 'oCom'],
}

JS = r'''<script id="fcl-numeros">
/* Puntos de miles mientras se escribe, en los campos con data-miles (ver _herramientas/numeros.py) */
(function () {
  var esMiles = function (el) { return el && el.tagName === 'INPUT' && el.hasAttribute('data-miles'); };
  /* cuántos dígitos y comas hay antes de la posición p */
  var cuenta = function (s, p) { var n = 0; for (var i = 0; i < p && i < s.length; i++) if (/[\d,]/.test(s[i])) n++; return n; };
  /* "0.5" o ".5": ahí el punto es la coma decimal */
  var puntoDecimal = function (s) { var t = s.replace(/[^\d.,]/g, ''); return t.indexOf(',') < 0 && /^0?\.\d*$/.test(t) ? s.replace('.', ',') : s; };
  function limpio(raw) {
    var s = String(raw).replace(/[^\d.,]/g, '').replace(/\./g, '');
    var c = s.indexOf(','), ent = c < 0 ? s : s.slice(0, c), dec = c < 0 ? null : s.slice(c + 1).replace(/,/g, '');
    ent = ent.replace(/^0+(?=\d)/, '');
    if (dec !== null && ent === '') ent = '0';
    ent = ent.replace(/\B(?=(\d{3})+(?!\d))/g, '.');
    return dec === null ? ent : ent + ',' + dec;
  }
  function formatear(el) {
    var v = puntoDecimal(el.value), p = el.selectionStart == null ? v.length : el.selectionStart, n = cuenta(v, p), nuevo = limpio(v);
    if (nuevo === el.value) return;
    el.value = nuevo;
    var q = 0; while (q < nuevo.length && cuenta(nuevo, q) < n) q++;
    if (document.activeElement === el) try { el.setSelectionRange(q, q); } catch (e) {}
  }
  window.fclMiles = formatear;
  /* Borrar sobre un punto de miles borra el dígito de al lado */
  window.addEventListener('beforeinput', function (e) {
    var el = e.target; if (!esMiles(el) || el.selectionStart !== el.selectionEnd) return;
    var v = el.value, p = el.selectionStart, i = -1;
    if (e.inputType === 'deleteContentBackward' && v[p - 1] === '.' && p >= 2) i = p - 2;
    else if (e.inputType === 'deleteContentForward' && v[p] === '.' && p + 1 < v.length) i = p + 1;
    if (i < 0) return;
    e.preventDefault();
    el.value = v.slice(0, i) + v.slice(i + 1);
    var q = e.inputType === 'deleteContentBackward' ? i : p; el.setSelectionRange(q, q);
    el.dispatchEvent(new Event('input', { bubbles: true }));
  }, true);
  /* Se corre antes que las cuentas de la página, así ya leen el número bien escrito */
  window.addEventListener('input', function (e) { if (esMiles(e.target)) formatear(e.target); }, true);
  document.addEventListener('DOMContentLoaded', function () { document.querySelectorAll('input[data-miles]').forEach(formatear); });
})();
</script>'''


def aplicar(s, carpeta):
    """Agrega el script (una sola vez) y marca los campos de montos de la página."""
    s = re.sub(r'<script id="fcl-numeros">.*?</script>', '', s, flags=re.S)
    if carpeta not in MILES: return s
    s = s.replace('</head>', JS + '</head>', 1)
    for id_ in MILES.get(carpeta, []):
        s = re.sub(r'(<input\b(?![^>]*\bdata-miles\b)[^>]*\bid="' + id_ + r'")', r'\1 data-miles', s, count=1)
    return s
