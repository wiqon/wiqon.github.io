"""
Página de instalación de Vigilancia WIQON: vigilancia/instalar/?t=TOKEN  (noindex, fuera del sitemap)
El cliente abre el enlace que le manda WIQON; la página consulta el estado del enlace (webhook n8n «vigilancia»,
servicio vigilancia_servicio.py de la Pi) y le ofrece el instalador para su sistema. Cada PC recibe su propia llave.
Reutiliza BASE y pie de construir_legales.py.
Uso:  python scripts/construir_vigilancia.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from construir_legales import BASE, RAIZ, pie

API = "https://n8n.wiqonlab.com/webhook/vigilancia"

ESTILO = """<style>
.vg-caja{border:1px solid var(--borde);border-radius:16px;padding:18px 20px;margin:18px 0}
.vg-caja h2{margin-top:0 !important}
.vg-estado b{color:var(--texto)}
.vg-ok{color:var(--sube) !important;font-weight:600}
.vg-mal{color:#e5484d !important;font-weight:600}
.vg-barra{height:10px;border-radius:6px;background:var(--borde);overflow:hidden;margin:10px 0 4px}
.vg-barra i{display:block;height:100%;width:0;background:var(--cian);transition:width .6s}
.vg-pasos{counter-reset:p;list-style:none;padding:0 !important}
.vg-pasos li{counter-increment:p;position:relative;padding-left:40px !important;margin:12px 0}
.vg-pasos li::before{content:counter(p);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;
  display:grid;place-items:center;font-weight:800;background:var(--cian);color:#00131c;font-size:.9rem}
.vg-cmd{display:flex;gap:8px;align-items:stretch;margin:8px 0}
.vg-cmd code{flex:1;min-width:0;overflow-x:auto;white-space:nowrap;padding:10px 12px;border-radius:10px;
  background:var(--fondo2);border:1px solid var(--borde);font-size:.85rem}
.vg-tabs{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 10px}
.vg-tabs button{font:inherit;padding:8px 14px;border-radius:10px;border:1px solid var(--borde2);background:transparent;color:inherit;cursor:pointer}
.vg-tabs button[aria-selected=true]{border-color:var(--cian);color:var(--cian);font-weight:600}
.vg-panel[hidden]{display:none}
.vg-eq{list-style:none;padding:0 !important;margin:8px 0 0 !important}
.vg-eq li{margin:4px 0}
#vg-desc{display:inline-block;margin-top:6px}
</style>"""

ES = f"""{ESTILO}<h1>Activar Vigilancia WIQON</h1>
<p>Con este enlace activás la vigilancia de seguridad en cada computadora de tu empresa. Son unos 2 minutos por equipo.</p>

<div class="vg-caja vg-estado" id="vg-estado" role="status" aria-live="polite"><p>Verificando el enlace…</p></div>

<div id="vg-pasos-caja" hidden>
<div class="vg-tabs" role="tablist" aria-label="Sistema operativo">
  <button role="tab" id="tab-win" aria-controls="p-win" aria-selected="true">Windows</button>
  <button role="tab" id="tab-lin" aria-controls="p-lin" aria-selected="false">Linux</button>
  <button role="tab" id="tab-mac" aria-controls="p-mac" aria-selected="false">Mac</button>
</div>

<section class="vg-panel vg-caja" id="p-win" role="tabpanel" aria-labelledby="tab-win">
<h2>Windows 10 y 11</h2>
<ol class="vg-pasos">
<li><a class="btn p" id="vg-desc" href="#">Descargar instalador</a><br>Si el navegador pregunta, elegí <b>Conservar</b>.</li>
<li>Abrí la carpeta <b>Descargas</b>, hacé <b>clic derecho</b> sobre <code>instalar-vigilancia-wiqon.bat</code> y elegí <b>Ejecutar como administrador</b>.
Si aparece «Windows protegió su PC», tocá <b>Más información</b> y luego <b>Ejecutar de todas formas</b>.</li>
<li>Esperá el mensaje verde <b>«Listo: … ya está protegido por Vigilancia WIQON»</b>. Esta página se actualiza sola y vas a ver el equipo conectado.</li>
<li>Repetí en cada computadora, con este mismo enlace.</li>
</ol>
</section>

<section class="vg-panel vg-caja" id="p-lin" role="tabpanel" aria-labelledby="tab-lin" hidden>
<h2>Linux (Debian, Ubuntu, Fedora, RHEL)</h2>
<p>Abrí una terminal y pegá este comando (pide la contraseña de administrador):</p>
<div class="vg-cmd"><code id="vg-sh">…</code><button class="btn ch" id="vg-copiar" type="button">Copiar</button></div>
<p>Al terminar dice <b>«Listo: … ya está protegido por Vigilancia WIQON»</b>.</p>
</section>

<section class="vg-panel vg-caja" id="p-mac" role="tabpanel" aria-labelledby="tab-mac" hidden>
<h2>Mac</h2>
<p>Para Mac hacemos la instalación con vos. Escribinos a <a href="mailto:contacto@wiqonlab.com">contacto@wiqonlab.com</a> o por WhatsApp y lo coordinamos.</p>
</section>
</div>

<h2>Qué se instala</h2>
<ul>
<li>El agente oficial de <strong>Wazuh</strong>, un sistema de seguridad de código abierto usado por miles de empresas. El instalador verifica la firma digital de Wazuh antes de instalar y cancela si no coincide.</li>
<li>Cada computadora recibe <strong>su propia llave</strong> de conexión, cifrada, hacia el centro de monitoreo de WIQON.</li>
<li>Vigila <strong>eventos de seguridad</strong>: intentos de acceso, cambios en archivos del sistema, programas con fallas conocidas y configuraciones débiles.</li>
<li><strong>No</strong> lee tus documentos, correos ni contraseñas, y no permite controlar la computadora a distancia.</li>
<li>Se puede desinstalar cuando quieras desde <em>Configuración → Aplicaciones</em> («Wazuh Agent»).</li>
</ul>
<p>¿Dudas? Escribinos a <a href="mailto:contacto@wiqonlab.com">contacto@wiqonlab.com</a>. Más sobre el servicio en <a href="../../ciberseguridad/">WIQON Ciberseguridad</a>.</p>

<script>
(function () {{
  var API = {API!r};
  var t = new URLSearchParams(location.search).get('t') || '';
  var caja = document.getElementById('vg-estado'), pasos = document.getElementById('vg-pasos-caja');
  function el(tag, cls, txt) {{ var x = document.createElement(tag); if (cls) x.className = cls; if (txt != null) x.textContent = txt; return x; }}
  function fecha(v) {{ return v ? v.slice(8, 10) + '/' + v.slice(5, 7) : ''; }}
  var tabs = ['win', 'lin', 'mac'];
  function elegir(k) {{
    tabs.forEach(function (x) {{
      document.getElementById('tab-' + x).setAttribute('aria-selected', x === k ? 'true' : 'false');
      document.getElementById('p-' + x).hidden = x !== k;
    }});
  }}
  tabs.forEach(function (x) {{ document.getElementById('tab-' + x).addEventListener('click', function () {{ elegir(x); }}); }});
  var ua = navigator.userAgent;
  elegir(/Windows/i.test(ua) ? 'win' : /Mac OS X/i.test(ua) && !/iPhone|iPad/i.test(ua) ? 'mac' : /Linux|X11/i.test(ua) && !/Android/i.test(ua) ? 'lin' : 'win');
  document.getElementById('vg-desc').href = API + '?accion=bat&t=' + encodeURIComponent(t);
  var cmd = "curl -fsSL '" + API + '?accion=sh&t=' + encodeURIComponent(t) + "' | sudo sh";
  document.getElementById('vg-sh').textContent = cmd;
  document.getElementById('vg-copiar').addEventListener('click', function (ev) {{
    navigator.clipboard && navigator.clipboard.writeText(cmd).then(function () {{ ev.target.textContent = 'Copiado'; }});
  }});
  function pintar(d) {{
    caja.textContent = '';
    if (!d || !d.ok) {{
      caja.appendChild(el('p', 'vg-mal', (d && d.mensaje) || 'No pudimos verificar el enlace. Probá de nuevo en unos minutos.'));
      pasos.hidden = true; return false;
    }}
    caja.appendChild(el('h2', '', d.cliente));
    var p = el('p'); p.appendChild(document.createTextNode('Equipos conectados: '));
    p.appendChild(el('b', '', d.activos + ' de ' + d.equipos)); p.appendChild(document.createTextNode(' · el enlace vence el ' + fecha(d.vence)));
    caja.appendChild(p);
    var b = el('div', 'vg-barra'), i = el('i'); i.style.width = Math.min(100, 100 * d.activos / Math.max(1, d.equipos)) + '%'; b.appendChild(i); caja.appendChild(b);
    if (d.conectados && d.conectados.length) {{
      var ul = el('ul', 'vg-eq'); d.conectados.forEach(function (n) {{ ul.appendChild(el('li', 'vg-ok', '✓ ' + n)); }}); caja.appendChild(ul);
    }}
    if (d.usados >= d.equipos) caja.appendChild(el('p', '', 'Ya se usaron todos los equipos de este enlace. Para sumar más, escribinos.'));
    pasos.hidden = false; return true;
  }}
  function consultar() {{
    if (!/^[A-Za-z0-9_-]{{16,40}}$/.test(t)) {{ pintar({{ ok: false, mensaje: 'Falta el código del enlace. Abrí el enlace completo que te mandó WIQON.' }}); return; }}
    fetch(API + '?accion=estado&t=' + encodeURIComponent(t), {{ cache: 'no-store' }})
      .then(function (r) {{ return r.json(); }})
      .then(function (d) {{ if (pintar(d)) setTimeout(consultar, 15000); }})
      .catch(function () {{ pintar(null); }});
  }}
  consultar();
}})();
</script>
"""

PAGINAS = [("vigilancia/instalar", "es", "Activar la Vigilancia",
            "Instalación de la Vigilancia WIQON en las computadoras de tu empresa.", ES)]

if __name__ == "__main__":
    for ruta, lang, titulo, desc, cuerpo in PAGINAS:
        r = "../" * (ruta.count("/") + 1)
        destino = RAIZ / ruta / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        html = BASE.format(lang="es", titulo=titulo, desc=desc, ruta=ruta + "/", r=r, inicio=r,
                           volver="Volver a WIQON", cuerpo=cuerpo,
                           # pie() asume páginas a un nivel ("../terminos/"); esta está a dos
                           pie=pie(lang).replace('href="../', f'href="{r}'))
        html = html.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex,nofollow">')
        destino.write_text(html, encoding="utf-8")
        print("ok", destino.relative_to(RAIZ))
