import re, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))  # carpeta _herramientas
sys.path.insert(0, AQUI)
from contacto import CSS_C, bloque as contacto_bloque
REPO = os.path.dirname(AQUI)  # carpeta del sitio
MARK = '<svg viewBox="0 0 100 100" width="26" height="26" role="img" aria-label="Finanzas con Lucas"><path d="M20 10 V80 H90" fill="none" stroke="#FFFFFF" stroke-width="17" stroke-linecap="square"/><path d="M44 58 L60 42 L70 50 L90 24" fill="none" stroke="#6FA0FF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="90" cy="24" r="8" fill="#6FA0FF"/></svg>'
hub = open(REPO + '/index.html', encoding='utf-8').read()
FAV = re.search(r'<link rel="icon"[^>]+>', hub).group(0)
IG = re.search(r'<a class="ig-pill".*?</a>', hub, re.S).group(0)
CSS = '''
:root{--bg:#F3F6FF;--surface:#FFFFFF;--surface-2:#E8EEFF;--border:#D3DCF7;--text:#070B2E;--muted:#4B5680;--primary:#1730F5;--accent:#1730F5;--soft:#E1E8FF;--ok:#12804A;--ok-soft:#E1F5EA;--bad:#B23A3A;--bad-soft:#FAE7E7;--shadow:rgba(7,11,46,.10);--ig-grad:linear-gradient(135deg,#4f5bd5,#962fbf,#d62976,#fa7e1e,#feda75)}
@media (prefers-color-scheme:dark){:root{--bg:#03040A;--surface:#0A0F33;--surface-2:#101746;--border:#23307A;--text:#FFFFFF;--muted:#A9B6DA;--accent:#6FA0FF;--soft:#111B55;--ok:#3ED28D;--ok-soft:#0F3A2C;--bad:#F17272;--bad-soft:#3B1717;--shadow:rgba(0,0,0,.55)}
 body{background-image:radial-gradient(60% 55% at 78% 20%,rgba(23,48,245,.55),rgba(23,48,245,0) 70%),radial-gradient(55% 60% at 12% 90%,rgba(18,36,200,.45),rgba(18,36,200,0) 70%);background-size:160% 160%;background-attachment:fixed;animation:fclmov 18s ease-in-out infinite alternate}}
@keyframes fclmov{0%{background-position:0% 0%}100%{background-position:100% 60%}}
@media (prefers-reduced-motion:reduce){body{animation:none!important}}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;background-color:var(--bg);color:var(--text);font-family:'Manrope',ui-sans-serif,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:'Bricolage Grotesque',ui-sans-serif,system-ui,sans-serif;margin:0;text-wrap:balance}
a{color:inherit}
header.top{border-bottom:1px solid var(--border);background:var(--surface)}
.top-inner{max-width:1120px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 20px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none}
.brand-mark{width:40px;height:40px;border-radius:11px;background:#1730F5;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.brand h1{font-size:18px;font-weight:800}.brand p{margin:2px 0 0;font-size:12.5px;color:var(--muted)}
.ig-pill{display:inline-flex;align-items:center;gap:8px;padding:8px 16px 8px 8px;border-radius:999px;background:var(--surface-2);border:1px solid var(--border);text-decoration:none;font-size:13px;font-weight:600}
.ig-pill .ig-icon{width:26px;height:26px;border-radius:8px;background:var(--ig-grad);display:flex;align-items:center;justify-content:center}.ig-pill .ig-icon svg{width:14px;height:14px}
.ig-pill .ig-label{display:flex;flex-direction:column;line-height:1.2}.ig-pill .ig-label small{font-weight:500;color:var(--muted);font-size:11px}
main{max-width:1120px;margin:0 auto;padding:28px 20px 56px}
.volver{display:inline-block;font-size:13px;font-weight:700;color:var(--accent);text-decoration:none;padding:10px 0;min-height:44px}
.eyebrow{font-size:11.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:8px}
main>h2{font-size:30px;font-weight:800;letter-spacing:-.02em;margin-bottom:8px}
.lead{font-size:15px;color:var(--muted);max-width:68ch;line-height:1.6;margin:0 0 24px}
.layout{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:20px;align-items:start}
@media (max-width:860px){.layout{grid-template-columns:1fr}}
.card{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:22px;box-shadow:0 1px 2px var(--shadow)}
.card h3{font-size:16px;font-weight:800;margin-bottom:14px}
label.f{display:block;font-size:13px;font-weight:700;margin:14px 0 6px}
label.f small{display:block;font-weight:500;color:var(--muted);font-size:12px;margin-top:2px}
input[type=text]{width:100%;min-height:46px;padding:10px 14px;border-radius:11px;border:1px solid var(--border);background:var(--surface-2);color:var(--text);font:600 16px 'Manrope',sans-serif;font-variant-numeric:tabular-nums}
input[aria-invalid=true]{border-color:var(--bad)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.err{margin-top:12px;padding:10px 12px;border-radius:10px;background:var(--bad-soft);color:var(--bad);font-size:13px;font-weight:600}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:16px}
.kpi{background:var(--surface-2);border:1px solid var(--border);border-radius:12px;padding:14px}
.kpi span{display:block;font-size:13px;font-weight:700;color:var(--muted)}
.kpi b{display:block;font:800 24px 'Bricolage Grotesque',sans-serif;margin-top:4px;font-variant-numeric:tabular-nums}
.kpi small{display:block;font-size:12px;color:var(--muted);margin-top:3px;line-height:1.4}
.kpi.ok b{color:var(--ok)}.kpi.bad b{color:var(--bad)}
.verd{padding:14px 16px;border-radius:12px;background:var(--soft);font-size:14.5px;line-height:1.55;margin-bottom:16px}
.verd b{font-weight:800}
.scroll{overflow-x:auto}
.seg3{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.seg3 button{min-height:44px;padding:8px 14px;border-radius:10px;border:1px solid var(--border);background:var(--surface-2);color:var(--text);font:700 13px Manrope,sans-serif;cursor:pointer}.seg3 button[aria-pressed=true]{background:#1730F5;border-color:#1730F5;color:#fff}
/* Aviso para deslizar cuando la tabla no entra a lo ancho (lo activa el JS con la clase desborda) */
.scroll.desborda::before{content:'Deslizá de costado para ver todas las columnas';position:sticky;left:0;display:block;font-size:12.5px;font-weight:600;color:var(--muted);margin-bottom:6px}
/* Respuesta al apretar botones y enlaces de acción */
.seg3 button,.fc-wa,.prop a,.prop button,.irres{transition:background-color .15s,transform .1s}
.seg3 button:active,.fc-wa:active,.prop a:active,.prop button:active,.irres:active{transform:translateY(1px)}
/* Barra fija en celular que lleva al resultado, para no tener que buscarlo debajo de los datos */
.irres{display:none}
@media (max-width:860px){.irres{position:fixed;left:12px;right:12px;bottom:12px;z-index:15;display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:52px;padding:10px 16px;border-radius:14px;background:#1730F5;color:#FFFFFF;text-decoration:none;font:700 14px 'Manrope',sans-serif;box-shadow:0 8px 24px rgba(7,11,46,.35);transition:opacity .2s,transform .2s}
 .irres b{font:800 17px 'Bricolage Grotesque',sans-serif;white-space:nowrap}.irres.oculto{opacity:0;transform:translateY(16px);pointer-events:none}}
@media (prefers-reduced-motion:reduce){.irres{transition:none}}
table{width:100%;border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums}
th{font-size:12.5px;font-weight:700;color:var(--muted);text-align:right;padding:8px 6px;border-bottom:1px solid var(--border)}
td{text-align:right;padding:8px 6px;border-bottom:1px solid var(--border)}th:first-child,td:first-child{text-align:left}
.nota{font-size:12px;color:var(--muted);line-height:1.55;margin-top:14px}
footer{border-top:1px solid var(--border);padding:20px;text-align:center;font-size:12px;color:var(--muted)}
'''
JS = '''
const $ = id => document.getElementById(id);
const nf = (v, d) => isFinite(v) ? Number(v).toLocaleString('es-AR', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }) : '-';
/* Redondea a pesos; si el resultado es 0 no le pone signo (evita "−$0") */
const plata = v => { if (!isFinite(v)) return '-'; const r = Math.round(v); return (r < 0 ? '−$' : '$') + nf(Math.abs(r)); };
const pc = (v, d) => isFinite(v) ? nf(v * 100, d == null ? 1 : d) + '%' : '-';
const enUSD = v => isFinite(v) ? 'US$ ' + nf(v, Math.abs(v) < 10 ? 2 : 0) : '-';
const nMeses = n => n + (n === 1 ? ' mes' : ' meses');
/* Datos compartidos con copia en el navegador: si no hay internet se usa la última copia guardada */
async function fclJSON(url, horas) {
  const k = 'fcl:' + url; let g = null; try { g = JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) {}
  if (g && Date.now() - g.t < horas * 3600e3) return g.d;
  try { const r = await fetch(url); if (!r.ok) throw new Error(r.status); const d = await r.json(); try { localStorage.setItem(k, JSON.stringify({ t: Date.now(), d })); } catch (e) {} return d; }
  catch (e) { if (g) return g.d; throw e; }
}
/* Dólar MEP del último día hábil (venta), vía ArgentinaDatos */
async function fclMEP() { const d = await fclJSON('https://api.argentinadatos.com/v1/cotizaciones/dolares/bolsa', 4); const u = d[d.length - 1]; return { v: u.venta, fecha: u.fecha }; }
/* Inflación esperada para los próximos 12 meses (mediana del REM del Banco Central, en % anual) */
async function fclREM() { const desde = new Date(Date.now() - 200 * 864e5).toISOString().slice(0, 10);
  const j = await fclJSON('https://api.bcra.gob.ar/estadisticas/v4.0/monetarias/29?desde=' + desde + '&limit=20', 12);
  const d = j.results[0].detalle.slice().sort((a, b) => a.fecha < b.fecha ? 1 : -1)[0]; if (!(d && d.valor > 0 && d.valor < 500)) throw new Error('REM'); return { anual: d.valor / 100, fecha: d.fecha }; }
/* Inflación mensual oficial de INDEC, tal como la publica el Banco Central (variable 27, desde 1943), de la más vieja a la más nueva */
async function fclIPC() { const j = await fclJSON('https://api.bcra.gob.ar/estadisticas/v4.0/monetarias/27?limit=3000', 12);
  const d = j.results[0].detalle.map(x => ({ fecha: x.fecha, valor: x.valor })).sort((a, b) => a.fecha < b.fecha ? -1 : 1); if (d.length < 100) throw new Error('IPC'); return d; }
/* Dólar oficial del Banco Central: minorista, promedio vendedor de los bancos (variable 4, desde junio de 2010); antes, el mayorista de referencia (variable 5, desde 2002) */
async function fclOficial() {
  const bajar = async (v, desde, hasta) => { let out = [], off = 0; for (;;) { const j = await fclJSON(`https://api.bcra.gob.ar/estadisticas/v4.0/monetarias/${v}?desde=${desde}&hasta=${hasta}&limit=3000&offset=${off}`, 12); const d = j.results[0].detalle; out = out.concat(d); if (d.length < 3000) return out; off += 3000; } };
  const hoy = new Date().toISOString().slice(0, 10), [mino, mayo] = await Promise.all([bajar(4, '2010-06-01', hoy), bajar(5, '2002-01-01', '2010-05-31')]), m = new Map();
  mayo.forEach(x => m.set(x.fecha, { fecha: x.fecha, venta: x.valor, tipo: 'mayorista' })); mino.forEach(x => m.set(x.fecha, { fecha: x.fecha, venta: x.valor, tipo: 'minorista' }));
  return [...m.values()].sort((a, b) => a.fecha < b.fecha ? -1 : 1); }
/* Mensaje de WhatsApp con el resultado: lo usan todos los botones "Hablar con Lucas" de la página */
function fclWA(texto) { const url = 'https://wa.me/5493624689882?text=' + encodeURIComponent(texto); document.querySelectorAll('a.fc-wa').forEach(a => a.href = url); return url; }
/* Acepta 1.000.000 · 1000000 · 21,5 · 21.5 */
function num(str) { let s = String(str == null ? '' : str).trim().replace(/[\\s$%]/g, ''); if (!s) return NaN;
  const c = s.lastIndexOf(','), p = s.lastIndexOf('.');
  if (c >= 0 && p >= 0) s = c > p ? s.replace(/\\./g, '').replace(',', '.') : s.replace(/,/g, '');
  else if (c >= 0) s = (s.match(/,/g).length > 1) ? s.replace(/,/g, '') : s.replace(',', '.');
  else if (p >= 0 && /^-?\\d{1,3}(\\.\\d{3})+$/.test(s)) s = s.replace(/\\./g, '');
  return /^-?\\d*\\.?\\d+$/.test(s) ? parseFloat(s) : NaN; }
function errores(lista) { const e = $('err'); e.hidden = !lista.length; e.textContent = lista.join(' '); }
function marcar(id, mal) { mal ? $(id).setAttribute('aria-invalid', 'true') : $(id).removeAttribute('aria-invalid'); }
'''
JS_FIN = r'''
/* Barra "Ver resultado" en celular: muestra el dato principal y se esconde cuando el resultado ya está a la vista */
(function () { const bar = document.getElementById('irres'), res = document.getElementById('res'); if (!bar || !res) return;
  let visible = false;
  const pintar = () => { const k = res.querySelector('[data-resumen]') || res.querySelector('.kpi');
    if (!k) { bar.classList.add('oculto'); return; }
    const par = (k.dataset.resumen || '').split('|'), lbl = k.querySelector('span'), val = k.querySelector('b');
    document.getElementById('irresLbl').textContent = par[1] ? par[0] : lbl ? lbl.textContent : 'Ver resultado';
    document.getElementById('irresTxt').textContent = par[1] ? par[1] : val ? val.textContent : '';
    bar.classList.toggle('oculto', visible); };
  new MutationObserver(pintar).observe(res, { childList: true, subtree: true, characterData: true });
  /* se esconde si el resultado o el bloque de contacto están en pantalla */
  const vistos = new Set();
  const io = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? vistos.add(e.target) : vistos.delete(e.target)); visible = vistos.size > 0; pintar(); }, { threshold: 0.15 });
  [res, document.querySelector('.fcl-contacto'), document.querySelector('footer')].forEach(x => x && io.observe(x));
  pintar(); })();
/* Tablas anchas: avisa que se puede deslizar */
(function () { const marcar = () => document.querySelectorAll('.scroll').forEach(s => s.classList.toggle('desborda', s.scrollWidth > s.clientWidth + 2));
  new ResizeObserver(marcar).observe(document.body); marcar(); })();
'''
def pagina(carpeta, titulo, sub, desc, lead, form, salida, js, tipo='inv'):
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{desc}">
<title>{titulo} · Finanzas con Lucas</title>
{FAV}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}{CSS_C}</style>
</head>
<body>
<header class="top"><div class="top-inner">
  <a class="brand" href="../"><div class="brand-mark">{MARK}</div><div><h1>{titulo}</h1><p>{sub}</p></div></a>
  {IG}
</div></header>
<main>
  <a class="volver" href="../">← Todas las herramientas</a>
  <h2>{titulo}</h2>
  <p class="lead">{lead}</p>
  <div class="layout">
    <div class="card"><h3>Tus datos</h3>{form}<div id="err" class="err" role="alert" hidden></div></div>
    <div class="card" id="res"><h3>Resultado</h3>{salida}</div>
  </div>
  <a class="irres oculto" id="irres" href="#res"><span id="irresLbl">Ver resultado</span><b id="irresTxt"></b></a>
  {contacto_bloque(titulo, tipo)}
</main>
<footer>Finanzas con Lucas, @LucasBergia.Fin. Herramienta educativa: no es una recomendación de inversión ni reemplaza el asesoramiento profesional.</footer>
<script>{JS}{js}{JS_FIN}</script>
</body>
</html>
'''
    os.makedirs(f'{REPO}/{carpeta}', exist_ok=True); open(f'{REPO}/{carpeta}/index.html', 'w', encoding='utf-8', newline='').write(html)
def campo(id, etiqueta, valor, ayuda='', modo='decimal'):
    return f'<label class="f" for="{id}">{etiqueta}{"<small>" + ayuda + "</small>" if ayuda else ""}</label><input id="{id}" type="text" inputmode="{modo}" autocomplete="off" value="{valor}">'

# ───────── 1 · Pago mínimo de la tarjeta ─────────
CSS_PM = '''<style>.layout>div{min-width:0}.seg3{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.seg3 button{min-height:44px;padding:8px 14px;border-radius:10px;border:1px solid var(--border);background:var(--surface-2);color:var(--text);font:700 13px Manrope,sans-serif;cursor:pointer}.seg3 button[aria-pressed=true]{background:#1730F5;border-color:#1730F5;color:#fff}
.bloque{margin-top:22px;padding-top:18px;border-top:1px solid var(--border)}.bloque h4{font:800 17px 'Bricolage Grotesque',sans-serif;margin:0 0 8px}.bloque p{font-size:14px;line-height:1.6;margin:0 0 10px}
td.g,th.g{text-align:left}tr.sel td{font-weight:800;background:var(--soft)}
.prop{margin-top:20px;padding:18px;border-radius:14px;background:#070B2E;border:1px solid #23307A;color:#fff}.prop h4{font:800 19px/1.2 'Bricolage Grotesque',sans-serif;margin:0 0 6px;color:#fff}.prop p{margin:0 0 10px;font-size:14px;line-height:1.55;color:#DCE6FF}.prop ul{margin:0 0 14px;padding-left:18px;font-size:14px;line-height:1.6;color:#DCE6FF}
.prop .acc{display:flex;gap:10px;flex-wrap:wrap}.prop a,.prop button{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:12px 18px;border-radius:11px;font:800 15px Manrope,sans-serif;text-decoration:none;cursor:pointer;border:0}.prop a{background:#0E7A41;color:#fff}.prop a:hover{background:#0B6636}.prop button{background:#fff;color:#070B2E}
#planPrint{display:none}
@media print{body>*:not(#planPrint){display:none!important}body{background:#fff!important;background-image:none!important;animation:none!important}#planPrint{display:block;color:#070B2E;font:13px/1.55 Manrope,sans-serif}
#planPrint h1{font:800 24px 'Bricolage Grotesque',sans-serif;margin:8px 0 4px}#planPrint table{width:100%;border-collapse:collapse;margin:10px 0}#planPrint td,#planPrint th{border-bottom:1px solid #D3DCF7;padding:6px;text-align:right}#planPrint td:first-child,#planPrint th:first-child{text-align:left}}</style>'''
pagina('pago-minimo-tarjeta', 'Pago mínimo de la tarjeta', 'Cuánto cuesta y cómo salir de la deuda', 'Calculá cuánto te cuesta pagar el mínimo de la tarjeta, armá tu plan para salir de la deuda y compará con refinanciarla con un préstamo.',
 'Pagar el mínimo evita la mora, pero el resto del saldo sigue generando intereses. Cargá los datos de tu resumen: te mostramos cuánto te cuesta de verdad, cuánto tenés que pagar por mes para salir en el plazo que elijas y si refinanciar con un préstamo sale más barato.',
 CSS_PM + campo('saldo', 'Saldo del resumen', '500.000') + campo('tna', 'Tasa de financiación (TNA %)', '85', 'Figura en tu resumen como TNA de financiación. El 85 es sólo un ejemplo: poné la tuya') + campo('min', 'Pago mínimo (% del saldo)', '10', 'Cada banco lo calcula a su manera; revisá tu resumen') + campo('piso', 'Pago mínimo en pesos', '10.000', 'Lo menos que se paga por mes mientras quede saldo') + campo('iva', 'IVA sobre los intereses (%)', '21') +
 '<label class="f">¿En cuántos meses querés salir de la deuda?</label><div class="seg3" role="group" aria-label="Plazo del plan" id="plazo"><button type="button" data-v="3" aria-pressed="false">3 meses</button><button type="button" data-v="6" aria-pressed="true">6 meses</button><button type="button" data-v="12" aria-pressed="false">12 meses</button><button type="button" data-v="18" aria-pressed="false">18 meses</button></div>' +
 campo('tpp', 'Tasa de un préstamo personal (TNA %)', '62,7', 'Arranca con el promedio que informa el Banco Central; si tenés una oferta de tu banco, poné esa'),
 '<div class="kpis" id="k"></div><div class="verd" id="v"></div>'
 '<div class="bloque"><h4>Tu plan para salir</h4><p id="planTxt"></p><div class="scroll"><table><thead><tr><th class="g">Plan</th><th>Pago por mes</th><th>Intereses e IVA</th><th id="thAh">Ahorro frente al mínimo</th></tr></thead><tbody id="tp"></tbody></table></div></div>'
 '<div class="bloque"><h4>¿Y si la pasás a un préstamo personal?</h4><p id="ppTxt"></p></div>'
 '<div class="prop"><h4>Armemos juntos tu plan</h4><p><b style="color:#fff">La primera revisión de tu deuda es sin cargo.</b> Con tus números te ayudo a:</p><ul><li>Decidir qué deuda cancelar primero si tenés más de una tarjeta o préstamo.</li><li>Ver si refinanciar te sale más barato y con qué condiciones.</li><li>Ordenar el presupuesto del mes para que la deuda no vuelva a crecer.</li></ul><div class="acc"><a id="waPlan" href="#" target="_blank" rel="noopener noreferrer"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-5.1A8.5 8.5 0 1 1 21 11.5Z"/></svg>Quiero mi revisión sin cargo</a><button type="button" id="bPrint">Descargar mi plan en PDF</button></div></div>'
 '<details class="mes" style="margin-top:18px"><summary style="cursor:pointer;font-weight:700;font-size:13.5px;color:var(--accent);min-height:44px;display:flex;align-items:center">Ver mes a mes pagando sólo el mínimo</summary><div class="scroll"><table><thead><tr><th>Mes</th><th>Interés + IVA</th><th>Pago</th><th>Saldo</th></tr></thead><tbody id="t"></tbody></table></div></details>'
 '<div class="nota" id="nota">Supuestos: no hacés compras nuevas, el interés mensual es la TNA dividida 12 y el IVA se aplica sobre el interés. El banco puede sumar otros cargos (seguro, sellos, mantenimiento). Los ahorros en pesos de hoy descuentan la inflación esperada del Banco Central (REM): un peso que pagás dentro de un año vale menos que uno de hoy.</div>'
 '<div id="planPrint"></div>',
 r'''
const plan = (s, i, n) => { const c = i > 0 ? s * i / (1 - Math.pow(1 + i, -n)) : s / n; return { cuota: c, total: c * n, int: c * n - s }; };
let REM = null, tppTocada = false;
/* Valor en pesos de hoy de una lista de pagos mensuales, descontando la inflación esperada */
const hoyPesos = (pagos, pi) => pagos.reduce((t, x, k) => t + x / Math.pow(1 + pi, k + 1), 0);
function simular(saldo, tna, minPct, piso, iva, fijo) {
  const i = tna / 12, filas = []; let s = saldo, pagado = 0, cargos = 0, m = 0;
  while (s > 0.5 && m < 600) { m++;
    const cargo = s * i * (1 + iva), deuda = s + cargo;
    let pago = fijo != null ? fijo : Math.max(deuda * minPct, piso); pago = Math.min(pago, deuda);
    if (pago <= cargo && deuda > pago) { return { nunca: true, mes: m, filas, pagado, cargos }; }
    s = deuda - pago; pagado += pago; cargos += cargo; filas.push({ m, cargo, pago, saldo: s });
  }
  return { meses: m, pagado, cargos, filas, tope: s > 0.5 };
}
function plazoSel() { return +document.querySelector('#plazo [aria-pressed=true]').dataset.v; }
function calc() {
  const saldo = num($('saldo').value), tna = num($('tna').value) / 100, mn = num($('min').value) / 100, piso = num($('piso').value), iva = num($('iva').value) / 100, tpp = num($('tpp').value) / 100, n = plazoSel(), e = [];
  marcar('saldo', !(saldo > 0)); marcar('tna', !(tna >= 0 && tna <= 10)); marcar('min', !(mn > 0 && mn <= 1)); marcar('piso', !(piso >= 0)); marcar('iva', !(iva >= 0 && iva <= 1)); marcar('tpp', !(tpp >= 0 && tpp <= 10));
  if (!(saldo > 0)) e.push('Ingresá el saldo del resumen.'); if (!(tna >= 0 && tna <= 10)) e.push('La tasa va en porcentaje anual, por ejemplo 85.'); if (!(mn > 0 && mn <= 1)) e.push('El pago mínimo va entre 1 y 100%.'); if (!(piso >= 0)) e.push('Revisá el pago mínimo en pesos.'); if (!(iva >= 0 && iva <= 1)) e.push('El IVA va entre 0 y 100%.'); if (!(tpp >= 0 && tpp <= 10)) e.push('Revisá la tasa del préstamo personal.');
  errores(e); if (e.length) { $('k').innerHTML = ''; $('v').textContent = 'Completá los datos para ver el resultado.'; $('t').innerHTML = $('tp').innerHTML = $('planPrint').innerHTML = ''; $('planTxt').textContent = $('ppTxt').textContent = 'Completá los datos de arriba para verlo.'; return; }
  const im = tna / 12 * (1 + iva), cft = Math.pow(1 + im, 12) - 1, a = simular(saldo, tna, mn, piso, iva, null), txt = r => r.nunca ? 'No se cancela' : r.tope ? 'Más de 50 años' : r.meses + (r.meses === 1 ? ' mes' : ' meses');
  const real = REM != null ? (1 + cft) / (1 + REM) - 1 : null, p = plan(saldo, im, n);
  /* P1: los ahorros se comparan en pesos de hoy (sin REM, en pesos corrientes y se aclara) */
  const pi = REM != null ? Math.pow(1 + REM, 1 / 12) - 1 : 0, pvMin = a.nunca ? null : hoyPesos(a.filas.map(r => r.pago), pi);
  const pvPlan = k => { const q = plan(saldo, im, k); return hoyPesos(Array(k).fill(q.cuota), pi); };
  const ahorro = k => pvMin - pvPlan(k), ya = !a.nunca && a.meses <= n; /* P3: el mínimo ya cancela antes que el plan */
  const enHoy = REM != null ? ' en pesos de hoy' : '';
  $('thAh').textContent = 'Ahorro frente al mínimo' + (REM != null ? ' (pesos de hoy)' : '');
  $('k').innerHTML = `<div class="kpi bad"><span>Pagando el mínimo</span><b>${txt(a)}</b><small>${a.nunca ? 'la deuda no baja' : 'pagás ' + plata(a.pagado) + ' en total'}</small></div>
    <div class="kpi bad"><span>Te cuesta por año</span><b>${pc(cft, 0)}</b><small>${real != null ? pc(Math.abs(real), 0) + (real >= 0 ? ' por encima' : ' por debajo') + ' de la inflación esperada' : 'con intereses e IVA'}</small></div>
    ${ya ? `<div class="kpi ok"><span>Pagando el mínimo ya salís</span><b>${txt(a)}</b><small>antes que con un plan de ${n} meses</small></div>`
      : `<div class="kpi ok"><span>Para salir en ${n} meses</span><b>${plata(p.cuota)}</b><small>por mes${a.nunca ? '' : ', ahorrás ' + plata(Math.max(ahorro(n), 0)) + enHoy}</small></div>`}`;
  $('v').innerHTML = (a.nunca ? 'Con estos datos el pago mínimo no alcanza a cubrir los intereses: <b>la deuda crece todos los meses</b>.' :
    `Pagando sólo el mínimo tardás <b>${txt(a)}</b> y terminás pagando <b>${plata(a.pagado)}</b> por una deuda de ${plata(saldo)}: <b>${plata(a.cargos)}</b> son intereses e IVA` +
    (REM != null && a.meses > 1 ? ` (esos pagos, llevados a pesos de hoy, suman ${plata(pvMin)})` : '') + `. Este mes la deuda te cuesta ${plata(saldo * im)}, unos ${plata(saldo * im / 30)} por día.`) +
    (REM != null && !a.nunca ? ` Para comparar: se espera que los precios suban ${pc(REM, 0)} en el próximo año, y la tarjeta te cobra ${pc(cft, 0)}. ${cft > REM ? 'Tu deuda crece más rápido que los precios: la inflación no alcanza a achicarla.' : 'Con estos datos la deuda crece menos que los precios.'}` : '');
  const filas = [3, 6, 12, 18].map(k => { const q = plan(saldo, im, k), ah = a.nunca ? null : ahorro(k);
    return `<tr${k === n ? ' class="sel"' : ''}><td class="g">En ${k} meses</td><td>${plata(q.cuota)}</td><td>${plata(q.int)}</td><td>${ah == null ? 'Todo: con el mínimo no se cancela' : ah > 0 ? plata(ah) : 'Nada: el mínimo sale más barato'}</td></tr>`; });
  $('tp').innerHTML = filas.join('');
  $('planTxt').innerHTML = ya ? `Con estos datos, pagando el mínimo ya cancelás en <b>${txt(a)}</b> y pagás ${plata(a.cargos)} de intereses e IVA. Un plan de ${n} meses te haría pagar más intereses (${plata(p.int)}), así que no hace falta estirarlo.`
    : `Si pagás <b>${plata(p.cuota)}</b> por mes y no usás la tarjeta mientras tanto, en <b>${n} meses</b> no debés nada. Pagás ${plata(p.int)} de intereses en lugar de ${a.nunca ? 'una deuda que no termina nunca' : plata(a.cargos)}.`;
  const ipp = tpp / 12 * (1 + iva), q = plan(saldo, ipp, n), dif = p.total - q.total;
  $('ppTxt').innerHTML = `Con un préstamo personal al ${pc(tpp, 1)} anual a ${n} meses, la cuota sería de <b>${plata(q.cuota)}</b> y pagarías ${plata(q.int)} de intereses. ` +
    (dif > 0 ? `Frente a pagar la tarjeta en el mismo plazo, <b>ahorrarías ${plata(dif)}</b>. Antes de decidir, pedí el CFT del préstamo: incluye seguros y gastos que pueden cambiar la cuenta.` : dif < 0 ? `Con esta tasa el préstamo sale más caro: pagás ${plata(-dif)} más que cancelando la tarjeta en el mismo plazo.` : 'Con esta tasa el préstamo cuesta lo mismo que cancelar la tarjeta en el mismo plazo.');
  const msg = a.nunca ? `Hola Lucas, usé la calculadora de pago mínimo. Debo ${plata(saldo)} en la tarjeta (TNA ${pc(tna, 0)}) y el mínimo no alcanza a cubrir los intereses. Quiero la primera revisión sin cargo para armar un plan y salir de la deuda.`
    : `Hola Lucas, usé la calculadora de pago mínimo. Debo ${plata(saldo)} en la tarjeta (TNA ${pc(tna, 0)}). Pagando el mínimo tardaría ${txt(a)} y pagaría ${plata(a.pagado)}. Quiero la primera revisión sin cargo para armar un plan y salir en ${n} meses.`;
  $('waPlan').href = fclWA(msg);
  const f = a.filas; const ver = f.length > 14 ? f.slice(0, 12).concat([null], f.slice(-1)) : f;
  $('t').innerHTML = ver.map(r => r ? `<tr><td>${r.m}</td><td>${plata(r.cargo)}</td><td>${plata(r.pago)}</td><td>${plata(r.saldo)}</td></tr>` : '<tr><td colspan="4" style="text-align:center">…</td></tr>').join('');
  const hoy = new Date().toLocaleDateString('es-AR');
  $('planPrint').innerHTML = `<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #1730F5;padding-bottom:8px"><b style="font:800 18px 'Bricolage Grotesque',sans-serif">Finanzas con Lucas</b><span>${hoy}</span></div>
    <h1>Mi plan para salir de la tarjeta</h1><p>Deuda: <b>${plata(saldo)}</b>. Tasa de financiación: ${pc(tna, 1)} anual (${pc(cft, 0)} por año con IVA).</p>
    <p>Pagando sólo el mínimo: ${a.nunca ? 'la deuda no baja nunca' : txt(a) + ', ' + plata(a.pagado) + ' en total (' + plata(a.cargos) + ' de intereses e IVA)'}.</p>
    <table><thead><tr><th>Plan</th><th>Pago por mes</th><th>Intereses e IVA</th><th>Ahorro contra el mínimo (pesos de hoy)</th></tr></thead><tbody>${filas.join('')}</tbody></table>
    <p><b>Mi plan:</b> ${ya ? 'seguir pagando el mínimo, que cancela la deuda en ' + txt(a) : 'pagar ' + plata(p.cuota) + ' por mes durante ' + n + ' meses'}, sin usar la tarjeta mientras tanto.</p>
    <p>Refinanciar con un préstamo personal al ${pc(tpp, 1)} anual: cuota de ${plata(q.cuota)} a ${n} meses (${dif > 0 ? 'ahorro de ' + plata(dif) : 'sale más caro con esa tasa'}).</p>
    <p style="margin-top:18px;padding:12px;border:1px solid #D3DCF7;border-radius:8px"><b>¿Querés que lo revisemos juntos? La primera revisión es sin cargo.</b> Escribime por WhatsApp al +54 9 362 468-9882 o por Instagram a @LucasBergia.Fin.<br>lucasbergia.github.io/Finanzas-con-Lucas</p>
    <p style="font-size:11px;color:#4B5680">Cálculo educativo con los datos cargados; el banco puede sumar otros cargos. No es una recomendación ni reemplaza el asesoramiento profesional.</p>`;
}
document.querySelectorAll('#plazo button').forEach(b => b.addEventListener('click', () => { document.querySelectorAll('#plazo button').forEach(x => x.setAttribute('aria-pressed', String(x === b))); calc(); }));
$('tpp').addEventListener('input', () => tppTocada = true);
document.body.appendChild($('planPrint'));
$('bPrint').addEventListener('click', () => { calc(); window.print(); });
document.querySelectorAll('input').forEach(i => i.addEventListener('input', calc)); calc();
/* Datos del Banco Central: tasa promedio de préstamos personales (variable 14) e inflación esperada (REM, variable 29) */
(async () => { const desde = new Date(Date.now() - 200 * 864e5).toISOString().slice(0, 10), ult = async v => { const j = await fclJSON('https://api.bcra.gob.ar/estadisticas/v4.0/monetarias/' + v + '?desde=' + desde + '&limit=400', 12); return j.results[0].detalle.slice().sort((a, b) => a.fecha < b.fecha ? 1 : -1)[0]; };
  try { REM = (await fclREM()).anual; calc(); } catch (e) {}
  try { const t = await ult(14); if (t && t.valor > 0 && !tppTocada) { $('tpp').value = nf(t.valor, 1); calc(); } } catch (e) {} })();
''', 'deuda')


# ───────── 2 · Meta de ahorro ─────────
pagina('meta-de-ahorro', 'Meta de ahorro', 'Cuánto apartar por mes', 'Calculá cuánto tenés que ahorrar por mes para llegar a un objetivo, con y sin rendimiento.',
 'Poné cuánto necesitás y para cuándo, en pesos o en dólares. La calculadora te dice cuánto apartar por mes si la plata queda quieta y cuánto si genera un rendimiento.',
 '<label class="f">¿En qué moneda es tu meta?<small>Un viaje o un auto suelen tener precio en dólares</small></label><div class="seg3" role="group" aria-label="Moneda de la meta" id="mon"><button type="button" data-v="ars" aria-pressed="true">En pesos</button><button type="button" data-v="usd" aria-pressed="false">En dólares</button></div>' +
 campo('obj', 'Cuánto necesitás juntar', '3.000.000', 'En pesos de hoy') + campo('mes', 'En cuántos meses', '12', '', 'numeric') + campo('ini', 'Cuánto tenés ahorrado hoy', '0', 'En la misma moneda que la meta') + campo('tna', 'Rendimiento de tus ahorros (TNA %)', '25', 'Si tus ahorros generan un rendimiento, ponelo acá. El valor inicial es una referencia de lo que paga hoy el mercado por pesos disponibles en el día, no una recomendación. Poné 0 si la plata queda quieta') +
 '<div id="bInf">' + campo('inf', 'Inflación mensual esperada (%)', '2', 'Arranca con la inflación esperada del Banco Central para los próximos 12 meses. Si lo que querés comprar sube de precio, la meta sube con ella') + '</div>',
 '<div class="kpis" id="k"></div><div class="verd" id="v"></div><div class="scroll"><table><thead><tr><th>Mes</th><th>Aporte</th><th>Rendimiento</th><th>Acumulado</th></tr></thead><tbody id="t"></tbody></table></div><div class="nota" id="nota">Supuestos: aportás a fin de cada mes y el rendimiento mensual es la TNA dividida 12, constante. Las tasas reales cambian: revisá el plan cada tanto. Esta calculadora no recomienda dónde poner tu plata: si querés aprender a invertir, escribime y te ayudo.</div>',
 r'''
function cuota(meta, n, ini, i) { const fv = ini * Math.pow(1 + i, n); return i > 0 ? (meta - fv) * i / (Math.pow(1 + i, n) - 1) : (meta - ini) / n; }
let MEP = null, REMm = null; const tocado = {}; const val = { ars: { obj: '3.000.000', ini: '0', tna: '25' }, usd: { obj: '5.000', ini: '0', tna: '0' } };
const moneda = () => document.querySelector('#mon [aria-pressed=true]').dataset.v;
const ayuda = (id, t) => { const s = document.querySelector('label[for=' + id + '] small'); if (s) s.textContent = t; };
const enMon = (v, u) => u ? enUSD(v) : plata(v);
function calc() {
  const u = moneda() === 'usd', obj = num($('obj').value), n = num($('mes').value), ini = num($('ini').value), tna = num($('tna').value) / 100, inf = u ? 0 : num($('inf').value) / 100, e = [];
  marcar('obj', !(obj > 0)); marcar('mes', !(Number.isInteger(n) && n >= 1 && n <= 600)); marcar('ini', !(ini >= 0)); marcar('tna', !(tna >= 0 && tna <= 10)); marcar('inf', !(inf >= 0 && inf <= 0.5));
  if (!(obj > 0)) e.push('Ingresá cuánto necesitás juntar.'); if (!(Number.isInteger(n) && n >= 1 && n <= 600)) e.push('Los meses van en números enteros, de 1 a 600.'); if (!(ini >= 0)) e.push('Revisá lo que tenés ahorrado.'); if (!(tna >= 0 && tna <= 10)) e.push('La tasa va en porcentaje anual, por ejemplo 25.'); if (!(inf >= 0 && inf <= 0.5)) e.push('La inflación mensual va entre 0 y 50%.');
  errores(e); if (e.length) { $('k').innerHTML = ''; $('v').textContent = 'Completá los datos para ver el resultado.'; $('t').innerHTML = ''; return; }
  const meta = obj * Math.pow(1 + inf, n), i = tna / 12, sin = cuota(meta, n, ini, 0), con = cuota(meta, n, ini, i);
  if (con < 0.5) { $('k').innerHTML = ''; $('v').innerHTML = `Con lo que ya tenés ahorrado y ese rendimiento llegás a la meta sin aportar más: en ${nMeses(n)} tendrías <b>${enMon(ini * Math.pow(1 + i, n), u)}</b>.`; $('t').innerHTML = ''; return; }
  /* G4: equivalencia al dólar MEP de hoy */
  const eq = !MEP ? '' : u ? `, unos ${plata(con * MEP.v)} al dólar MEP de hoy` : `, unos ${enUSD(con / MEP.v)} al dólar MEP de hoy`;
  $('k').innerHTML = `<div class="kpi ok"><span>Con rendimiento</span><b>${enMon(con, u)}</b><small>por mes, a ${pc(tna, 1)} anual${eq}</small></div>
    <div class="kpi"><span>Sin invertir</span><b>${enMon(Math.max(sin, 0), u)}</b><small>por mes, con la plata quieta</small></div>
    <div class="kpi"><span>Meta al final</span><b>${enMon(meta, u)}</b><small>${u ? 'en dólares, no sube con la inflación argentina' : inf > 0 ? 'ajustada por inflación de ' + pc(inf, 1) + ' mensual' : 'sin ajuste por inflación'}</small></div>`;
  const dif = Math.max(sin, 0) - con;
  $('v').innerHTML = `Para juntar <b>${enMon(meta, u)}</b> en ${nMeses(n)} tenés que apartar <b>${enMon(con, u)}</b> por mes${eq}. ` +
    (tna > 0 && meta - ini - con * n < meta * 0.005 ? 'En un plazo tan corto el rendimiento casi no cambia la cuenta.' : tna > 0 ? `El rendimiento aporta <b>${enMon(meta - ini - con * n, u)}</b>: son ${enMon(dif, u)} menos por mes que con la plata quieta.` : 'Con la plata quieta no hay rendimiento: todo sale de tus aportes.') +
    (u && MEP ? ' Si el dólar sube, vas a necesitar más pesos para comprar los mismos dólares.' : '');
  fclWA(`Hola Lucas, estuve usando la aplicación Meta de ahorro. Quiero juntar ${enMon(meta, u)} en ${nMeses(n)} y me da que tengo que apartar ${enMon(con, u)} por mes. Necesito aprender a invertir.`);
  let ac = ini, f = []; for (let m = 1; m <= n; m++) { const r = ac * i; ac += r + con; f.push([m, con, r, ac]); }
  const ver = f.length > 14 ? f.slice(0, 12).concat([null], f.slice(-1)) : f;
  $('t').innerHTML = ver.map(r => r ? `<tr><td>${r[0]}</td><td>${enMon(r[1], u)}</td><td>${enMon(r[2], u)}</td><td>${enMon(r[3], u)}</td></tr>` : '<tr><td colspan="4" style="text-align:center">…</td></tr>').join('');
}
/* Cambio de moneda: cada moneda guarda sus propios valores */
document.querySelectorAll('#mon button').forEach(b => b.addEventListener('click', () => {
  const antes = moneda(); if (b.dataset.v === antes) return;
  ['obj', 'ini', 'tna'].forEach(id => val[antes][id] = $(id).value);
  document.querySelectorAll('#mon button').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  const u = b.dataset.v === 'usd'; ['obj', 'ini', 'tna'].forEach(id => $(id).value = val[b.dataset.v][id]);
  ayuda('obj', u ? 'En dólares' : 'En pesos de hoy');
  ayuda('tna', u ? 'Si tus dólares generan un rendimiento, ponelo acá. Poné 0 si los guardás sin invertir' : 'Si tus ahorros generan un rendimiento, ponelo acá. El valor inicial es una referencia de lo que paga hoy el mercado por pesos disponibles en el día, no una recomendación. Poné 0 si la plata queda quieta');
  $('bInf').hidden = u; calc(); }));
document.querySelectorAll('input').forEach(i => i.addEventListener('input', () => { tocado[moneda() + i.id] = true; calc(); })); calc();
/* Valores iniciales que se actualizan solos: rendimiento de los money market, inflación esperada (REM) y dólar MEP */
''' + __import__('vivo').TASAS_JS + r'''
fclTasasHoy().then(t => { if (isFinite(t.mm)) { val.ars.tna = String(Math.round(t.mm * 100)); if (!tocado.arstna && moneda() === 'ars') { $('tna').value = val.ars.tna; calc(); } } }).catch(() => {});
fclREM().then(r => { REMm = Math.pow(1 + r.anual, 1 / 12) - 1; if (!tocado.arsinf) { $('inf').value = nf(REMm * 100, 1); calc(); }
  ayuda('inf', 'Arranca con la inflación esperada del Banco Central (REM): ' + pc(r.anual, 1) + ' para los próximos 12 meses, ' + pc(REMm, 1) + ' por mes. Si lo que querés comprar sube de precio, la meta sube con ella'); })
  .catch(() => fclInflacionHoy().then(x => { if (!tocado.arsinf) { $('inf').value = nf(x.mensual * 100, 1); calc(); } ayuda('inf', 'Arranca con la última inflación mensual de INDEC. Si lo que querés comprar sube de precio, la meta sube con ella'); })
    .catch(() => ayuda('inf', 'No pudimos traer la inflación esperada: el 2% es sólo una referencia, poné la tuya')));
fclMEP().then(m => { MEP = m; calc(); }).catch(() => {});
''', 'ahorro')

# ───────── 3 · Préstamo: cuota fija o UVA ─────────
CSS_P = '<style>.layout>div{min-width:0}.kpis{grid-template-columns:repeat(auto-fit,minmax(190px,1fr))}.kpi b{font-size:21px;white-space:nowrap}.seg3{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.seg3 button{min-height:44px;padding:8px 14px;border-radius:10px;border:1px solid var(--border);background:var(--surface-2);color:var(--text);font:700 13px Manrope,sans-serif;cursor:pointer;text-align:left}.seg3 button small{display:block;font-weight:500;font-size:12px;color:var(--muted)}.seg3 button[aria-pressed=true]{background:#1730F5;border-color:#1730F5;color:#fff}.seg3 button[aria-pressed=true] small{color:#DCE6FF}.sub{font:800 16px "Bricolage Grotesque",sans-serif;color:var(--text);margin:22px 0 0;padding-top:16px;border-top:1px solid var(--border)}.dos{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}@media (max-width:420px){.dos{grid-template-columns:1fr}}.pedi{margin-top:12px;padding:12px 14px;border-radius:12px;background:var(--soft);font-size:13.5px;line-height:1.5}.pedi b{font-weight:800}.aviso{margin-bottom:16px;padding:12px 14px;border-radius:12px;background:var(--bad-soft);color:var(--bad);font-size:13.5px;font-weight:600;line-height:1.5}.dato{margin-top:10px;font-size:13.5px;line-height:1.55;color:var(--text)}.dato b{font-weight:800}.dato small{display:block;color:var(--muted);font-size:12px;margin-top:4px}.tit{font:800 20px "Bricolage Grotesque",sans-serif;line-height:1.2;margin-bottom:6px}.tit.ok{color:var(--ok)}details.mes{margin-top:16px}details.mes summary{cursor:pointer;font-weight:700;font-size:13.5px;color:var(--accent);min-height:44px;display:flex;align-items:center}td.g,th.g{text-align:left}.bk{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px}@media (max-width:520px){.bk{grid-template-columns:1fr}}.bk h4{margin:0 0 6px;font:800 14px Manrope,sans-serif;color:var(--text)}.bk button{display:block;width:100%;min-height:44px;margin-top:6px;padding:8px 12px;border-radius:10px;border:1px solid var(--border);background:var(--surface-2);color:var(--text);font:600 13px Manrope,sans-serif;text-align:left;cursor:pointer}.bk button b{font-weight:800}.bk button small{display:block;color:var(--muted);font-size:12px;font-weight:500;margin-top:2px}.bk button:hover{border-color:var(--accent)}.bk p{margin:6px 0 0;font-size:12.5px;color:var(--muted)}</style>'
pagina('prestamo-fijo-vs-uva', 'Préstamo: cuota fija o UVA', 'Cuál sale más barato con la inflación esperada', 'Compará un préstamo a cuota fija con uno UVA usando el CFT del banco y la inflación de INDEC.',
 'Cargá el monto, el plazo y el costo que te informó el banco. La inflación no hay que adivinarla: la calculadora toma el último dato de INDEC y lo que espera el mercado, y te muestra cuál de los dos sale más barato.',
 CSS_P + '<div class="sub" style="margin-top:0;padding-top:0;border-top:0">¿Para qué es el préstamo?</div><div class="seg3" role="group" aria-label="Tipo de préstamo"><button type="button" data-tipo="auto" aria-pressed="true">Auto</button><button type="button" data-tipo="moto" aria-pressed="false">Moto</button><button type="button" data-tipo="casa" aria-pressed="false">Vivienda</button><button type="button" data-tipo="personal" aria-pressed="false">Personal</button></div><div class="dato" id="tipoNota"></div>' + campo('monto', 'Monto del préstamo', '15.000.000') + campo('n', 'Plazo en meses', '48', '', 'numeric') +
 '<div class="sub">El costo que te informó el banco</div><div class="seg3" role="group" aria-label="Qué dato tenés"><button type="button" data-modo="cft" aria-pressed="true">Tengo el CFT<small>es el dato correcto para comparar</small></button><button type="button" data-modo="tna" aria-pressed="false">Sólo tengo la tasa (TNA)<small>el resultado va a ser aproximado</small></button></div>' +
 '<div class="dos"><div>' + campo('tf', '<span id="lTf">CFT del préstamo a cuota fija (%)</span>', '43') + '</div><div>' + campo('tu', '<span id="lTu">CFT del préstamo UVA (%)</span>', '13', 'Sin contar el ajuste por UVA') + '</div></div>' +
 '<div class="pedi"><b>Pedile siempre el CFT al banco.</b> El Costo Financiero Total (CFT o CFTEA) suma a la tasa el IVA, los seguros y las comisiones. El banco tiene que informártelo antes de firmar, y es el número que sirve para comparar un préstamo con otro. La TNA sola siempre muestra un costo menor al real. </div>' +
 '<div class="sub">Lo que informan los bancos</div><div class="dato" id="bancos">Buscando las tasas que los bancos informan al Banco Central…</div>' +
 '<div class="sub">Inflación</div><div class="dato" id="infDato">Buscando el último dato de INDEC…</div>',
 '<div class="aviso" id="aviso" hidden></div><div class="verd" id="v"></div><div class="kpis" id="k"></div><h3 style="margin-top:6px">¿Y si la inflación es otra?</h3><div class="scroll"><table><thead><tr><th class="g">Si la inflación…</th><th>Por mes</th><th class="g">Sale más barato</th><th>Fija, sobre inflación</th><th>UVA, sobre inflación</th><th>UVA pasa a la fija</th></tr></thead><tbody id="esc"></tbody></table></div><details class="mes"><summary>Ver las cuotas mes a mes</summary><div class="scroll"><table><thead><tr><th>Mes</th><th>Inflación</th><th>Cuota fija</th><th>Cuota UVA</th><th>Diferencia</th></tr></thead><tbody id="t"></tbody></table></div></details><div class="nota" id="nota"></div>',
 r"""
/* Datos de referencia. La inflación mensual se actualiza sola desde la serie de INDEC; estos valores quedan de respaldo.
   La expectativa del mercado (REM) se trae de la API del Banco Central (variable 29); estos valores quedan de respaldo. */
const RESPALDO = { hasta: '2026-11-30', serie: [2.8, 2.9, 2.9, 3.4, 2.6, 2.1, 1.9, 2.1, 1.7, 1.9, 2.2, 1.5] };
let REM = { anual12: 23.5, relevamiento: 'noviembre de 2026', enVivo: false };
const MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
let INDEC = { mensual: RESPALDO.serie[11] / 100, anual: RESPALDO.serie.reduce((a, v) => a * (1 + v / 100), 1) - 1, mes: 'noviembre de 2026', enVivo: false };
const aMensual = anual => Math.pow(1 + anual, 1 / 12) - 1;
const frances = (p, i, n) => i > 0 ? p * i / (1 - Math.pow(1 + i, -n)) : p / n;
/* Pagos en la unidad del préstamo (pesos o UVA). ivaInt sólo se usa cuando falta el CFT. */
function pagos(p, i, n, ivaInt) { const c = frances(p, i, n), out = []; let s = p; for (let m = 1; m <= n; m++) { const int = s * i; out.push(c + int * ivaInt); s -= (c - int); } return out; }
function comparar(p, n, iF, iU, ivaInt, inflMensual) {
  const pf = pagos(p, iF, n, ivaInt), pu = pagos(p, iU, n, ivaInt), filas = []; let idx = 1, hoyF = 0, hoyU = 0, totF = 0, totU = 0, cruce = null;
  for (let m = 0; m < n; m++) { idx *= 1 + inflMensual; const u = pu[m] * idx; hoyF += pf[m] / idx; hoyU += pu[m]; totF += pf[m]; totU += u; if (cruce == null && u > pf[m]) cruce = m + 1; filas.push({ m: m + 1, f: pf[m], u }); }
  /* Se decide por el costo anual por encima de la inflación (lo que de verdad cuesta el préstamo), no por la suma de cuotas */
  const cF = Math.pow(1 + tir(p, pf), 12) - 1, cU = Math.pow(1 + tir(p, pu), 12) - 1, inflAnual = Math.pow(1 + inflMensual, 12) - 1, realF = (1 + cF) / (1 + inflAnual) - 1;
  return { filas, hoyF, hoyU, totF, totU, cruce, cF, cU, realF, conviene: cU < realF ? 'UVA' : 'Cuota fija', dif: Math.abs(hoyF - hoyU), coincide: (cU < realF) === (hoyU < hoyF) };
}
/* Tasa mensual que iguala el monto recibido con las cuotas (bisección) */
function tir(recibido, flujos) { const vp = r => flujos.reduce((s, f, k) => s + f / Math.pow(1 + r, k + 1), 0) - recibido;
  let a = 0, b = 5; if (vp(a) < 0) return 0; for (let k = 0; k < 80; k++) { const m = (a + b) / 2; vp(m) > 0 ? a = m : b = m; } return (a + b) / 2; }
/* Inflación mensual a partir de la cual deja de convenir el UVA (bisección) */
function inflacionDeCorte(p, n, iF, iU, ivaInt) { const r = comparar(p, n, iF, iU, ivaInt, 0), x = (1 + r.cF) / (1 + r.cU) - 1; return x <= 0 ? 0 : x > 20 ? null : aMensual(x); }
let MODO = 'cft';
const real = x => (x >= 0 ? '' : '−') + pc(Math.abs(x), 0);
/* Ejemplos por tipo de préstamo, armados con tasas publicadas en noviembre de 2026. Son un punto de partida: se reemplazan por los del banco. */
const TIPOS = {
  auto: { monto: '15.000.000', n: '48', tf: '43', tu: '13', nota: 'Para autos hay las dos opciones y cambian mucho según el banco y la marca. El ejemplo usa las tasas que publica un banco (fija 29,9% y UVA 9,9% de TNA), llevadas a costo total sumando el IVA. Hay líneas UVA desde 0% hasta 25% y fijas desde 0% hasta 47%.' },
  moto: { monto: '3.000.000', n: '36', tf: '61', tu: '20', nota: 'Para motos casi todo lo que se ofrece es a cuota fija. El costo de la fija es el de una línea de banco público (CFT 60,72%). El del UVA es un valor de ejemplo, porque casi no hay líneas: si te ofrecen una, cargá su CFT.' },
  casa: { monto: '80.000.000', n: '240', tf: '60', tu: '10', nota: 'Para vivienda hoy casi todos los créditos son UVA (CFT cerca de 10%). No vas a encontrar uno a cuota fija en pesos a 20 años: el valor de la fija es un ejemplo, para ver cuánto tendría que costar para competir.' },
  personal: { monto: '5.000.000', n: '36', tf: '78', tu: '10', nota: 'Los préstamos personales son casi todos a cuota fija (el ejemplo usa un CFT de 78%, de una línea para quienes cobran el sueldo en el banco). Personales UVA casi no se ofrecen: el valor del UVA es un ejemplo.' }
};
function ponerTipo(t) { const x = TIPOS[t]; ['monto', 'n', 'tf', 'tu'].forEach(k => $(k).value = x[k]); $('tipoNota').innerHTML = x.nota + '<small>Los números cargados son un ejemplo con tasas publicadas en noviembre de 2026. Reemplazalos por los que te informe tu banco.</small>';
  document.querySelectorAll('[data-tipo]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.tipo === t)));
  if (MODO !== 'cft') document.querySelector('[data-modo=cft]').click(); else calc(); }
document.querySelectorAll('[data-tipo]').forEach(b => b.addEventListener('click', () => ponerTipo(b.dataset.tipo)));
function pintarInflacion() {
  $('infDato').innerHTML = `Último dato de INDEC (${INDEC.mes}): <b>${pc(INDEC.mensual, 1)}</b> en el mes y <b>${pc(INDEC.anual, 1)}</b> en los últimos 12 meses.<br>Lo que espera el mercado para los próximos 12 meses: <b>${pc(REM.anual12 / 100, 1)}</b>, que equivale a ${pc(aMensual(REM.anual12 / 100), 1)} por mes.<small>${INDEC.enVivo ? 'Dato de INDEC actualizado automáticamente.' : 'No se pudo actualizar el dato de INDEC: se usa el último guardado.'} La expectativa sale del Relevamiento de Expectativas de Mercado del Banco Central (REM) de ${REM.relevamiento}${REM.enVivo ? ', y se actualiza sola cada mes' : ' (último dato guardado)'}. INDEC mide la inflación pasada; no publica proyecciones.</small>`;
}
function calc() {
  const p = num($('monto').value), n = num($('n').value), tf = num($('tf').value) / 100, tu = num($('tu').value) / 100, e = [], cft = MODO === 'cft';
  const v = [['monto', p > 0, 'Ingresá el monto del préstamo.'], ['n', Number.isInteger(n) && n >= 1 && n <= 480, 'El plazo va en meses enteros, de 1 a 480.'], ['tf', tf > 0 && tf <= 20, 'Cargá ' + (cft ? 'el CFT' : 'la tasa') + ' del préstamo a cuota fija, en porcentaje anual.'], ['tu', tu >= 0 && tu <= 5, 'Cargá ' + (cft ? 'el CFT' : 'la tasa') + ' del préstamo UVA, en porcentaje anual.']];
  v.forEach(x => { marcar(x[0], !x[1]); if (!x[1]) e.push(x[2]); });
  errores(e); $('aviso').hidden = cft || e.length > 0;
  if (e.length) { $('k').innerHTML = ''; $('v').textContent = 'Completá los datos para ver el resultado.'; $('t').innerHTML = ''; $('esc').innerHTML = ''; return; }
  /* Con CFT: tasa mensual equivalente al costo anual informado. Con TNA: TNA / 12 más 21% de IVA sobre el interés. */
  const iF = cft ? aMensual(tf) : tf / 12, iU = cft ? aMensual(tu) : tu / 12, iva = cft ? 0 : 0.21;
  if (!cft) $('aviso').textContent = 'Resultado aproximado: con la TNA sólo se puede sumar el IVA sobre los intereses (21%). Faltan seguros y comisiones, que cambian según el banco. Pedí el CFT de los dos préstamos y cargalo para tener la cuenta correcta.';
  const esp = aMensual(REM.anual12 / 100), r = comparar(p, n, iF, iU, iva, esp), f = r.filas;
  const esc = [['es la que espera el mercado', esp], ['sigue como el último mes', INDEC.mensual], ['sigue como el último año', aMensual(INDEC.anual)], ['sube al doble de la esperada', esp * 2], ['llega a 100% anual', aMensual(1)]].map(x => ({ t: x[0], i: x[1], r: comparar(p, n, iF, iU, iva, x[1]) }));
  const corte = inflacionDeCorte(p, n, iF, iU, iva);
  const uva = r.conviene === 'UVA';
  /* L3: un costo negativo se dice "por debajo de la inflación", sin signo menos */
  const sobre = x => x >= 0 ? `<b>${pc(x, 0)}</b> por año por encima de la inflación` : `<b>${pc(-x, 0)}</b> por año por debajo de la inflación`;
  $('v').innerHTML = `<div class="tit ok" data-resumen="Más barato|${uva ? 'UVA' : 'Cuota fija'}">Sale más barato ${uva ? 'el préstamo UVA' : 'el préstamo a cuota fija'}</div>Con la inflación que espera el mercado (${pc(REM.anual12 / 100, 1)} anual), la cuota fija te cuesta ${sobre(r.realF)} y el UVA ${sobre(r.cU)}.${r.coincide ? ' Sumando todas las cuotas en pesos de hoy, ' + (uva ? 'con el UVA' : 'con la cuota fija') + ' pagás <b>' + plata(r.dif) + '</b> menos.' : ''}
    ${r.cruce ? ' La cuota UVA arranca más baja, pero desde el mes <b>' + r.cruce + '</b> pasa a ser más alta que la fija.' : ' La cuota UVA queda por debajo de la fija durante todo el plazo.'}
    <br><br>${corte == null ? 'Con estos costos el UVA sale más barato aunque la inflación sea muy alta.' : corte === 0 ? 'Con estos costos la cuota fija sale más barata aunque no haya inflación.' : 'El punto de quiebre: la cuota fija pasa a ser más barata si la inflación promedia más de <b>' + pc(corte, 1) + ' por mes</b> (' + pc(Math.pow(1 + corte, 12) - 1, 0) + ' anual) durante todo el préstamo. El último dato fue ' + pc(INDEC.mensual, 1) + '.'}
    <br><br>Dicho de otra forma: con este UVA y la inflación esperada, la cuota fija recién sale más barata si su ${cft ? 'CFT' : 'costo anual'} es menor a <b>${pc((1 + r.cU) * (1 + REM.anual12 / 100) - 1, 0)}</b>. El que cargaste ${cft ? 'es' : 'equivale a'} ${pc(r.cF, 0)}.
    <br><br>Tené en cuenta el riesgo del UVA: la cuota sube todos los meses con la inflación. Sirve si tu ingreso también se actualiza.`;
  const d1 = 1 - f[0].u / f[0].f;
  /* L1: en lugar del total en pesos de hoy (que en plazos largos puede contradecir el veredicto) se muestra el costo por año sobre la inflación, que es lo que decide */
  $('k').innerHTML = `<div class="kpi"><span>Cuota fija</span><b>${plata(f[0].f)}</b><small>${iva ? 'la primera; baja un poco porque baja el IVA' : n === 1 ? 'una sola cuota' : 'igual los ' + n + ' meses'}</small></div>
    <div class="kpi"><span>Primera cuota UVA</span><b>${plata(f[0].u)}</b><small>${d1 > 0.005 ? pc(d1, 0) + ' más baja que la fija' : d1 < -0.005 ? pc(-d1, 0) + ' más alta que la fija' : 'casi igual a la fija'}</small></div>
    ${n > 1 ? `<div class="kpi"><span>Última cuota UVA</span><b>${plata(f[n - 1].u)}</b><small>estimada con la inflación esperada</small></div>` : ''}
    <div class="kpi ok"><span>Costo por año sobre la inflación</span><b>${real(uva ? r.cU : r.realF)}</b><small>con ${uva ? 'el UVA' : 'la cuota fija'}; con ${uva ? 'la fija' : 'el UVA'}: ${real(uva ? r.realF : r.cU)}</small></div>`;
  fclWA(`Hola Lucas, estuve usando la aplicación Préstamo: cuota fija o UVA. Comparé un préstamo ${({ auto: 'para auto', moto: 'para moto', casa: 'para vivienda', personal: 'personal' })[document.querySelector('[data-tipo][aria-pressed=true]').dataset.tipo]} de ${plata(p)} a ${nMeses(n)} y con la inflación esperada me sale más barato ${uva ? 'el UVA' : 'el de cuota fija'}. Quiero que me brindes asesoramiento.`);
  $('esc').innerHTML = esc.map(x => `<tr><td class="g">${x.t}</td><td>${pc(x.i, 1)}</td><td class="g"><b>${x.r.conviene}</b></td><td>${real(x.r.realF)}</td><td>${real(x.r.cU)}</td><td>${x.r.cruce ? 'mes ' + x.r.cruce : 'nunca'}</td></tr>`).join('');
  const ver = f.length > 14 ? f.slice(0, 12).concat([null], f.slice(-1)) : f;
  $('t').innerHTML = ver.map(x => x ? `<tr><td>${x.m}</td><td>${pc(esp, 1)}</td><td>${plata(x.f)}</td><td>${plata(x.u)}</td><td>${plata(x.u - x.f)}</td></tr>` : '<tr><td colspan="5" style="text-align:center">…</td></tr>').join('');
  $('nota').textContent = 'Cómo se calcula: cuotas por sistema francés. ' + (cft ? 'La tasa de cada mes es la equivalente al CFT anual que cargaste, así la cuota ya incluye IVA, seguros y comisiones.' : 'La tasa mensual es la TNA dividida 12, más 21% de IVA sobre el interés.') + ' La cuota UVA se ajusta todos los meses por la inflación. Para decidir se compara cuánto cuesta cada préstamo por año por encima de la inflación: en la cuota fija es el costo anual menos la inflación; en el UVA es su costo anual tal cual. Un valor con signo menos quiere decir que el préstamo cuesta menos que la inflación. La inflación futura no se conoce: por eso la tabla muestra qué pasa en otros casos.';
}
document.querySelectorAll('[data-modo]').forEach(b => b.addEventListener('click', () => { MODO = b.dataset.modo; document.querySelectorAll('[data-modo]').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  $('lTf').textContent = MODO === 'cft' ? 'CFT del préstamo a cuota fija (%)' : 'Tasa del préstamo a cuota fija (TNA %)'; $('lTu').textContent = MODO === 'cft' ? 'CFT del préstamo UVA (%)' : 'Tasa del préstamo UVA (TNA %)'; calc(); }));
document.querySelectorAll('input').forEach(i => i.addEventListener('input', calc));
pintarInflacion(); ponerTipo('auto');
/* Serie mensual de inflación de INDEC, publicada por el Banco Central (variable 27). Si falla, queda el dato guardado. */
(async () => { try {
  const d = await fclIPC();
  const ult = d.slice(-12); if (ult.length < 12 || ult.some(x => !(typeof x.valor === 'number' && x.valor > -5 && x.valor < 60))) return;
  const f = ult[11].fecha.split('-'); if (ult[11].fecha < RESPALDO.hasta) return;
  INDEC = { mensual: ult[11].valor / 100, anual: ult.reduce((a, x) => a * (1 + x.valor / 100), 1) - 1, mes: MESES[+f[1] - 1] + ' de ' + f[0], enVivo: true }; pintarInflacion(); calc();
} catch (e) {} })();
/* Expectativa de inflación a 12 meses (mediana del REM), API del Banco Central */
(async () => { try { const c = new AbortController(); setTimeout(() => c.abort(), 9000); const desde = new Date(Date.now() - 200 * 864e5).toISOString().slice(0, 10);
  const j = await (await fetch('https://api.bcra.gob.ar/estadisticas/v4.0/monetarias/29?desde=' + desde + '&limit=20', { signal: c.signal })).json();
  const d = j.results[0].detalle.slice().sort((a, b) => a.fecha < b.fecha ? 1 : -1)[0]; if (!(d && d.valor > 0 && d.valor < 500)) return;
  const f = d.fecha.split('-'); REM = { anual12: d.valor, relevamiento: MESES[+f[1] - 1] + ' de ' + f[0], enVivo: true }; pintarInflacion(); calc();
} catch (e) {} })();

/* Tasas y CFT de cada banco: Régimen de Transparencia del Banco Central (api.bcra.gob.ar/transparencia).
   Por banco se queda la línea con menor CFT. Se guardan resumidas 12 horas para no bajar todo cada vez. */
const FUENTE = { auto: ['Prendarios', x => /automotor/i.test(x.destinoFondos || '')], moto: ['Prendarios', x => /motocic/i.test(x.destinoFondos || '')],
  casa: ['Hipotecarios', x => /única y permanente/i.test(x.destinoFondos || '') && !/financiaci/i.test(x.destinoFondos || '')], personal: ['Personales', () => true] };
const corto = b => b.replace(/\s+(S\.?\s?A\.?\s?U?\.?|SAU|SOCIEDAD AN[OÓ]NIMA|COOPERATIVO LIMITADO)\s*$/i, '').toLowerCase().replace(/(^|[\s(])\S/g, c => c.toUpperCase()).replace(/\bDe(l?)\b/g, 'de$1').replace(/\bLa\b/g, 'la').replace(/\bY\b/g, 'y');
async function lineas(t) {
  const [ruta, filtro] = FUENTE[t], clave = 'fcl-bcra-tr-' + t, guardado = JSON.parse(localStorage.getItem(clave) || 'null');
  if (guardado && Date.now() - guardado.t < 12 * 36e5) return guardado.d;
  const bajar = async () => { const c = new AbortController(); setTimeout(() => c.abort(), 25000); return (await fetch('https://api.bcra.gob.ar/transparencia/v1.0/Prestamos/' + ruta, { signal: c.signal })).json(); };
  let j; try { j = await bajar(); } catch (e) { await new Promise(ok => setTimeout(ok, 1500)); j = await bajar(); } /* un reintento si se corta la conexión */
  const limite = new Date(Date.now() - 365 * 864e5).toISOString().slice(0, 10), mejor = {};
  j.results.forEach(x => { const b = x.descripcionEntidad || '', cft = x.costoFinancieroEfectivoTotalMaximo, nom = x.nombreCompleto || '';
    if (!/BANCO/i.test(b) || !(cft > 0.5 && cft < 400) || (x.fechaInformacion || '') < limite || !filtro(x) || /REPROGRAM|REFINANC/i.test(nom)) return;
    const uva = x.denominacion === 'UVA' || /\bUVA\b/i.test(nom); if (!uva && x.denominacion !== 'Pesos') return;
    const k = (uva ? 'u' : 'f') + b; if (!mejor[k] || cft < mejor[k].c) mejor[k] = { u: uva, b: corto(b), c: cft, p: x.plazoMaximoOtorgable || 0, q: x.beneficiario || '', v: x.tipoTasa === 'Variable', f: x.fechaInformacion }; });
  const d = Object.values(mejor).sort((a, b) => a.c - b.c);
  try { localStorage.setItem(clave, JSON.stringify({ t: Date.now(), d })); } catch (e) {}
  return d;
}
let BANCOS = null;
function pintarBancos() {
  if (!BANCOS) return; const n = num($('n').value), t = BANCOS.tipo, med = a => { const v = a.map(x => x.c).sort((x, y) => x - y), m = v.length >> 1; return v.length % 2 ? v[m] : (v[m - 1] + v[m]) / 2; };
  const col = (uva, tit) => { const todas = BANCOS.d.filter(x => x.u === uva), sirven = todas.filter(x => !(n > 0) || x.p >= n);
    if (!todas.length) return `<div><h4>${tit}</h4><p>Ningún banco informa líneas de este tipo.</p></div>`;
    const ver = sirven.slice(0, 5);
    return `<div><h4>${tit}</h4>${ver.map(x => `<button type="button" data-cft="${x.c}" data-uva="${uva ? 1 : 0}" data-banco="${x.b}"><b>${x.b}</b>: CFT ${pc(x.c / 100, 1)}<small>hasta ${nMeses(x.p)}${x.v ? ', tasa variable' : ''}${/todos/i.test(x.q) ? '' : ', ' + x.q.toLowerCase()}</small></button>`).join('')}
      <p>${!ver.length ? (n > 0 ? 'Ningún banco presta a ' + nMeses(n) + ' en esta línea.' : '') : sirven.length === 1 ? 'Es el único banco' + (n > 0 ? ' que presta a ' + nMeses(n) : '') + '.' : sirven.length <= 5 ? 'Son todos los bancos' + (n > 0 ? ' que prestan a ' + nMeses(n) : '') + '.' : 'Los 5 más baratos de ' + sirven.length + ' bancos' + (n > 0 ? ' que prestan a ' + nMeses(n) : '') + '.'} ${todas.length > 2 ? 'La mitad de los ' + todas.length + ' bancos cobra más de ' + pc(med(todas) / 100, 0) + '.' : ''}</p></div>`; };
  const ult = BANCOS.d.reduce((m, x) => x.f > m ? x.f : m, '');
  $('bancos').innerHTML = `Tocá un banco para cargar su CFT en la cuenta.<div class="bk">${col(false, 'Cuota fija en pesos')}${col(true, 'UVA')}</div><small>Fuente: Régimen de Transparencia del Banco Central, con lo que cada banco informa (dato más reciente: ${ult.split('-').reverse().join('/')}). Es el CFT máximo de cada línea: el que te ofrezcan puede ser menor según tu sueldo, si cobrás en ese banco o la marca del auto. Algunas líneas son sólo para clientes o empleados. Antes de firmar, pedí el CFT de tu caso.</small>`;
  $('bancos').querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    if (MODO !== 'cft') document.querySelector('[data-modo=cft]').click();
    $(b.dataset.uva === '1' ? 'tu' : 'tf').value = nf(+b.dataset.cft, 2); calc(); }));
}
function traerBancos(t) {
  $('bancos').textContent = 'Buscando las tasas que los bancos informan al Banco Central…';
  lineas(t).then(d => { if (document.querySelector('[data-tipo][aria-pressed=true]').dataset.tipo !== t) return; BANCOS = { tipo: t, d }; pintarBancos(); })
    .catch(() => { BANCOS = null; $('bancos').innerHTML = 'No pudimos traer las tasas de los bancos en este momento. Podés consultarlas en el <a href="https://www.bcra.gob.ar/regimen-de-transparencia/" target="_blank" rel="noopener">Régimen de Transparencia del Banco Central</a>.'; });
}
document.querySelectorAll('[data-tipo]').forEach(b => b.addEventListener('click', () => traerBancos(b.dataset.tipo)));
$('n').addEventListener('input', pintarBancos);
traerBancos('auto');
""", 'prestamo')

# ───────── Página de herramientas ─────────
def tarjeta(href, t, d): return f'''      <a class="tool-card" href="./{href}/">
        <div class="tool-icon">{MARK.replace('width="26" height="26"', 'width="24" height="24"')}</div>
        <div class="tool-info">
          <h3>{t}</h3>
          <p>{d}</p>
        </div>
        <div class="tool-arrow">→</div>
      </a>
'''
if 'pago-minimo-tarjeta' not in hub:
    a = hub.index('      <div class="tool-card soon">'); b = hub.index('</div>', hub.index('Acá va a aparecer')) ; b = hub.index('</div>', b + 6) + 6
    nuevas = tarjeta('pago-minimo-tarjeta', 'Pago mínimo de la tarjeta', 'Cuánto terminás pagando y en cuántos meses si pagás sólo el mínimo.') + tarjeta('meta-de-ahorro', 'Meta de ahorro', 'Cuánto apartar por mes para llegar a un objetivo, con y sin rendimiento.') + tarjeta('prestamo-fijo-vs-uva', 'Préstamo: cuota fija o UVA', 'Cómo queda cada cuota mes a mes según la inflación que supongas.')
    hub = hub[:a] + nuevas + hub[b:].lstrip('\n')
    open(REPO + '/index.html', 'w', encoding='utf-8', newline='').write(hub)
print('ok')

# Capa de marca común (encabezado, pie, Bianca pregunta, imágenes para compartir)
import marca_apps
for _c, _a in marca_apps.APPS.items(): marca_apps.aplicar(_c, _a)
