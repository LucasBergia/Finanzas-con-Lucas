"""Actualización automática de las herramientas para quien las tiene abiertas.

Cada build calcula una huella (versión) del contenido de todas las páginas y la guarda
en version.json, en la raíz del sitio, y dentro de cada página.

En el navegador, cada página consulta version.json al abrirse, cada minuto y cada vez
que se vuelve a la pestaña. Si hay una versión nueva, se recarga sola y vuelve a poner
lo que la persona ya había escrito (montos, fechas, opciones elegidas), así no pierde nada.
Para no cortarle mientras escribe, espera a que pasen unos segundos sin teclear.

Se corre al final de build.sh, después de marca_apps.py. Es idempotente.
"""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marca_apps import APPS, REPO

PATRON = re.compile(r'<script id="fcl-version">.*?</script>', re.S)

JS = r'''<script id="fcl-version">
/* Recarga sola cuando se publica una versión nueva, sin perder lo cargado (ver _herramientas/version.py) */
(function () {
  var V = '__V__', U = '__U__', K = 'fcl-campos:' + location.pathname, ultimaTecla = 0;
  if (!/^https?:$/.test(location.protocol)) return;
  addEventListener('input', function () { ultimaTecla = Date.now(); }, true);
  function grupoActivo(g) { var hs = Array.prototype.slice.call(g.children); for (var i = 0; i < hs.length; i++) if (hs[i].getAttribute('aria-pressed') === 'true' || hs[i].classList.contains('active')) return i; return -1; }
  function guardar() {
    var d = { campos: {}, grupos: {} };
    document.querySelectorAll('input[id],select[id],textarea[id]').forEach(function (el) {
      if (/^(file|password|hidden|button|submit)$/.test(el.type)) return;
      d.campos[el.id] = (el.type === 'checkbox' || el.type === 'radio') ? el.checked : el.value; });
    document.querySelectorAll('[id]').forEach(function (g) { if (g.querySelector(':scope > button')) { var i = grupoActivo(g); if (i >= 0) d.grupos[g.id] = i; } });
    d.scroll = scrollY;
    try { sessionStorage.setItem(K, JSON.stringify(d)); } catch (e) {}
  }
  function restaurar() {
    var d; try { d = JSON.parse(sessionStorage.getItem(K) || 'null'); sessionStorage.removeItem(K); } catch (e) {}
    if (location.search.indexOf('v=') >= 0) try { var u = new URL(location.href); u.searchParams.delete('v'); history.replaceState(null, '', u.href); } catch (e) {}
    if (!d) return;
    Object.keys(d.grupos || {}).forEach(function (id) { var g = document.getElementById(id), b = g && g.children[d.grupos[id]]; if (b && grupoActivo(g) !== d.grupos[id]) b.click(); });
    Object.keys(d.campos || {}).forEach(function (id) { var el = document.getElementById(id); if (!el) return;
      if (el.type === 'checkbox' || el.type === 'radio') { if (el.checked !== d.campos[id]) { el.checked = d.campos[id]; el.dispatchEvent(new Event('change', { bubbles: true })); } return; }
      if (el.value === d.campos[id]) return;
      el.value = d.campos[id]; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); });
    if (d.scroll) scrollTo(0, d.scroll);
  }
  function chequear() {
    fetch(U + '?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j || !j.v || j.v === V) return;
      if (Date.now() - ultimaTecla < 8000) return;           /* está escribiendo: se prueba en el próximo chequeo */
      var ya = sessionStorage.getItem('fcl-intento');         /* si el servidor todavía da la versión vieja, no insistir enseguida */
      if (ya && ya.split('|')[0] === j.v && Date.now() - +ya.split('|')[1] < 120000) return;
      sessionStorage.setItem('fcl-intento', j.v + '|' + Date.now());
      guardar();
      var u = new URL(location.href); u.searchParams.set('v', j.v); location.replace(u.href);
    }).catch(function () {});
  }
  addEventListener('DOMContentLoaded', function () { restaurar(); chequear(); setInterval(chequear, 60000); });
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') chequear(); });
})();
</script>'''


def rutas():
    for c in APPS:
        yield c, os.path.join(REPO, c, 'index.html') if c else os.path.join(REPO, 'index.html')


def main():
    paginas = {c: PATRON.sub('', open(r, encoding='utf-8').read()) for c, r in rutas()}
    h = hashlib.sha256()
    for c in sorted(paginas): h.update(c.encode()); h.update(paginas[c].encode())
    v = h.hexdigest()[:12]
    for (c, r) in rutas():
        url = 'version.json' if c == '' else '../version.json'
        s = paginas[c].replace('</head>', JS.replace('__V__', v).replace('__U__', url) + '</head>', 1)
        open(r, 'w', encoding='utf-8', newline='').write(s)
    open(os.path.join(REPO, 'version.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps({'v': v}) + '\n')
    print('versión', v)


if __name__ == '__main__':
    main()
