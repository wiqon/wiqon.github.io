"""
Recursos interactivos de la sección Ciberseguridad (los importa construir_ciberseguridad.py):
  calculadora(lang)  → «¿Qué plan te conviene?»: computadoras + sitio web → plan, precio mensual, resalta la tarjeta
                        y completa el formulario de pedido.
  flujo(lang)        → diagrama animado de cómo funciona la Vigilancia pyme (respeta prefers-reduced-motion).
Precios: Vigilancia del sitio US$ 30; Vigilancia pyme US$ 45 hasta 5 computadoras + US$ 7 cada extra.
"""

SITIO, PYME, INCLUIDAS, EXTRA = 30, 45, 5, 7

CSS = """<style>
.legal-p .tit.plan{transition:border-color .25s,box-shadow .25s}
.legal-p .tit.plan.elegido{border-color:var(--cian);box-shadow:0 0 0 1px var(--cian),0 8px 30px rgba(42,212,255,.12)}
.cv{border:1px solid var(--borde);border-radius:16px;padding:20px 22px;margin:14px 0 22px;
  background:linear-gradient(160deg,rgba(42,212,255,.07),transparent 60%)}
.cv h3{margin:0 0 4px;font-size:1.1rem}
.cv-fila{display:grid;grid-template-columns:1fr auto;gap:14px;align-items:center;margin-top:14px}
.cv label{font-weight:600;font-size:.95rem;color:var(--texto)}
.cv input[type=range]{width:100%;accent-color:var(--cian);height:28px;cursor:pointer}
.cv-n{font:800 1.6rem/1 var(--sans);min-width:2.2ch;text-align:right;color:var(--cian)}
.cv-sw{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.cv-sw button{font:inherit;font-size:.92rem;padding:8px 14px;border-radius:10px;border:1px solid var(--borde2);
  background:transparent;color:inherit;cursor:pointer;transition:border-color .2s,color .2s}
.cv-sw button[aria-pressed=true]{border-color:var(--cian);color:var(--cian);font-weight:600}
.cv-sw button:focus-visible,.cv input:focus-visible,.cv-pedir:focus-visible{outline:2px solid var(--cian);outline-offset:2px}
.cv-res{margin-top:16px;padding-top:14px;border-top:1px solid var(--borde);display:grid;grid-template-columns:1fr auto;gap:6px 18px;align-items:end}
.cv-plan{font-weight:700;color:var(--texto);font-size:1.05rem}
.cv-precio{font:800 2rem/1 var(--sans);color:var(--texto);text-align:right;white-space:nowrap}
.cv-precio small{font-size:.9rem;font-weight:600;color:var(--suave)}
.cv-det{grid-column:1/-1;margin:0 !important;font-size:.9rem}
.cv-pedir{margin-top:12px}
@media (max-width:560px){.cv-res{grid-template-columns:1fr}.cv-precio{text-align:left}}
.cv-flujo{display:grid;grid-template-columns:1fr 46px 1fr 46px 1fr;align-items:center;margin:16px 0 6px}
.cv-nodo{border:1px solid var(--borde);border-radius:12px;padding:12px 10px;text-align:center;background:var(--fondo2)}
.cv-nodo svg{width:30px;height:30px;color:var(--cian);display:block;margin:0 auto 6px}
.cv-nodo b{display:block;font-size:.88rem;color:var(--texto);line-height:1.3}
.cv-nodo span{display:block;font-size:.78rem;color:var(--suave);line-height:1.35;margin-top:2px}
.cv-nodo.c{border-color:var(--cian)}
.cv-linea{height:2px;background:var(--borde);position:relative;overflow:hidden}
.cv-linea i{position:absolute;top:-2px;left:0;width:6px;height:6px;border-radius:50%;background:var(--cian);
  box-shadow:0 0 8px var(--cian);animation:cv-x 1.6s linear infinite}
.cv-linea.b i{animation-delay:.8s}
@keyframes cv-x{from{transform:translateX(-8px)}to{transform:translateX(52px)}}
@keyframes cv-y{from{transform:translateY(-8px)}to{transform:translateY(30px)}}
@media (max-width:560px){
  .cv-flujo{grid-template-columns:1fr;justify-items:stretch}
  .cv-flujo>.cv-nodo{width:100%;box-sizing:border-box}
  .cv-linea{width:2px;height:24px;margin:0 auto}
  .cv-linea i{top:0;left:-2px;animation-name:cv-y}
}
@media (max-width:560px){.legal-p .tit.plan{background-size:46px}.legal-p .tit.plan>p:first-child{padding-right:54px}.legal-p .tit.plan strong{padding-right:0}}
@media (prefers-reduced-motion:reduce){.cv-linea i{animation:none;display:none}.legal-p .tit.plan{transition:none}}
</style>"""

T = {
    "es": dict(
        titulo="¿Qué plan te conviene?", sub="Mové el control y te decimos el plan y el precio. Sin compromiso.",
        pcs="Computadoras de tu empresa", web="¿Tenés sitio web?", si="Sí", no="No", mes="/ mes",
        p_sitio="Vigilancia del sitio web", p_pyme="Vigilancia pyme", p_nada="Contanos qué querés proteger",
        d_sitio="Vigilamos tu sitio desde afuera: caídas, certificado, cambios en la portada, phishing y fallas nuevas.",
        d_pyme_in="Incluye hasta 5 computadoras{w}. Te alcanza con el paquete base.",
        d_pyme_ex="US$ 45 por las primeras 5 computadoras + {x} × US$ 7{w}. Sale ≈ US$ {u} por computadora.",
        d_web=" y la vigilancia de tu sitio web", d_nada="Escribinos y vemos juntos qué conviene vigilar.",
        consejo=" ¿Tu sitio nunca fue revisado? Conviene empezar con la Revisión externa (US$ 120 de lanzamiento).",
        pedir="Pedir este plan", msg="Me interesa: {p}, {n} computadora(s){w} — US$ {t} por mes.", msg_w=", con sitio web",
        f1="Tus computadoras", f1s="con el agente de seguridad", f2="Centro de monitoreo WIQON", f2s="analiza los eventos día y noche",
        f3="Te avisamos", f3s="por WhatsApp o correo si pasa algo grave", flujo="Cómo funciona"),
    "pt": dict(
        titulo="Qual plano é para você?", sub="Mova o controle e mostramos o plano e o preço. Sem compromisso.",
        pcs="Computadores da sua empresa", web="Você tem site?", si="Sim", no="Não", mes="/ mês",
        p_sitio="Monitoramento do site", p_pyme="Monitoramento PME", p_nada="Conte o que você quer proteger",
        d_sitio="Monitoramos seu site de fora: quedas, certificado, mudanças na página inicial, phishing e falhas novas.",
        d_pyme_in="Inclui até 5 computadores{w}. O pacote base é suficiente.",
        d_pyme_ex="US$ 45 pelos primeiros 5 computadores + {x} × US$ 7{w}. Fica ≈ US$ {u} por computador.",
        d_web=" e o monitoramento do seu site", d_nada="Escreva para nós e vemos juntos o que vale monitorar.",
        consejo=" Seu site nunca foi revisado? Vale começar pela Revisão externa (US$ 120 de lançamento).",
        pedir="Pedir este plano", msg="Tenho interesse: {p}, {n} computador(es){w} — US$ {t} por mês.", msg_w=", com site",
        f1="Seus computadores", f1s="com o agente de segurança", f2="Central de monitoramento WIQON", f2s="analisa os eventos dia e noite",
        f3="Avisamos você", f3s="por WhatsApp ou e-mail se algo grave acontecer", flujo="Como funciona"),
}

ICONO_PC = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
            '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>')
ICONO_CENTRO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
                '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>')
ICONO_AVISO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
               '<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/><circle cx="16.5" cy="6" r="2.6" fill="currentColor" stroke="none"/></svg>')


def flujo(lang):
    t = T[lang]
    return (f'<p style="margin:14px 0 0;font-weight:600">{t["flujo"]}</p>'
            f'<div class="cv-flujo" role="img" aria-label="{t["f1"]} → {t["f2"]} → {t["f3"]}">'
            f'<div class="cv-nodo">{ICONO_PC}<b>{t["f1"]}</b><span>{t["f1s"]}</span></div>'
            f'<div class="cv-linea" aria-hidden="true"><i></i></div>'
            f'<div class="cv-nodo c">{ICONO_CENTRO}<b>{t["f2"]}</b><span>{t["f2s"]}</span></div>'
            f'<div class="cv-linea b" aria-hidden="true"><i></i></div>'
            f'<div class="cv-nodo">{ICONO_AVISO}<b>{t["f3"]}</b><span>{t["f3s"]}</span></div></div>')


def calculadora(lang):
    t = T[lang]
    import json
    js_t = json.dumps({k: t[k] for k in ("si", "no", "p_sitio", "p_pyme", "p_nada", "d_sitio", "d_pyme_in", "d_pyme_ex",
                                         "d_web", "d_nada", "consejo", "msg", "msg_w")}, ensure_ascii=False)
    return f"""<div class="cv" id="cv">
<h3>{t['titulo']}</h3>
<p style="margin:0">{t['sub']}</p>
<div class="cv-fila"><label for="cv-n">{t['pcs']}</label><output class="cv-n" id="cv-salida" for="cv-n">5</output></div>
<input type="range" id="cv-n" min="0" max="30" step="1" value="5">
<p style="margin:12px 0 0;font-weight:600;color:var(--texto)" id="cv-web-l">{t['web']}</p>
<div class="cv-sw" role="group" aria-labelledby="cv-web-l">
  <button type="button" id="cv-si" aria-pressed="true">{t['si']}</button>
  <button type="button" id="cv-no" aria-pressed="false">{t['no']}</button>
</div>
<div class="cv-res" aria-live="polite">
  <div class="cv-plan" id="cv-plan"></div>
  <div class="cv-precio" id="cv-precio"></div>
  <p class="cv-det" id="cv-det"></p>
</div>
<button class="btn p cv-pedir" type="button" id="cv-pedir">{t['pedir']}</button>
</div>
<script>
(function () {{
  var T = {js_t}, SITIO = {SITIO}, PYME = {PYME}, INC = {INCLUIDAS}, EXTRA = {EXTRA}, MES = {t['mes']!r};
  var r = document.getElementById('cv-n'), sal = document.getElementById('cv-salida'),
      bSi = document.getElementById('cv-si'), bNo = document.getElementById('cv-no'), web = true, actual = null;
  function dec(x) {{ return (Math.round(x * 100) / 100).toFixed(2).replace('.', ','); }}
  function marcar(id) {{
    document.querySelectorAll('.tit.plan').forEach(function (p) {{ p.classList.toggle('elegido', p.id === id); }});
  }}
  function calc() {{
    var n = +r.value, plan, precio = null, det, id = null;
    sal.textContent = n; r.setAttribute('aria-valuetext', n);
    var w = web ? T.d_web : '';
    if (n === 0 && web) {{ plan = T.p_sitio; precio = SITIO; det = T.d_sitio + T.consejo; id = 'plan-sitio'; }}
    else if (n === 0) {{ plan = T.p_nada; det = T.d_nada; }}
    else {{
      plan = T.p_pyme; id = 'plan-pyme';
      precio = PYME + EXTRA * Math.max(0, n - INC);
      det = n <= INC ? T.d_pyme_in.replace('{{w}}', w)
                     : T.d_pyme_ex.replace('{{x}}', n - INC).replace('{{w}}', w).replace('{{u}}', dec(precio / n));
      if (web) det += T.consejo;
    }}
    document.getElementById('cv-plan').textContent = plan;
    var pr = document.getElementById('cv-precio'); pr.textContent = '';
    if (precio !== null) {{ pr.appendChild(document.createTextNode('US$ ' + precio + ' ')); var s = document.createElement('small'); s.textContent = MES; pr.appendChild(s); }}
    document.getElementById('cv-det').textContent = det;
    marcar(id);
    actual = {{ plan: plan, n: n, precio: precio }};
  }}
  function poner(v) {{ web = v; bSi.setAttribute('aria-pressed', v); bNo.setAttribute('aria-pressed', !v); calc(); }}
  r.addEventListener('input', calc);
  bSi.addEventListener('click', function () {{ poner(true); }});
  bNo.addEventListener('click', function () {{ poner(false); }});
  document.getElementById('cv-pedir').addEventListener('click', function () {{
    var m = document.getElementById('fc-mensaje'), f = document.getElementById('form-c');
    if (m && actual) {{
      m.value = actual.precio === null ? actual.plan
        : T.msg.replace('{{p}}', actual.plan).replace('{{n}}', actual.n).replace('{{w}}', web ? T.msg_w : '').replace('{{t}}', actual.precio);
    }}
    if (f) f.scrollIntoView({{ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }});
    var nom = document.getElementById('fc-nombre'); if (nom) setTimeout(function () {{ nom.focus({{ preventScroll: true }}); }}, 400);
  }});
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', calc); else calc();
}})();
</script>"""
