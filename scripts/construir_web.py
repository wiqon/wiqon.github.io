"""
Genera index.html (español) y br/index.html (português) desde UNA plantilla.
Jerarquía "producto primero": header, portada de producto, pruebas, tres pilares,
metodología, snapshot de mercado, News Radar, bloque humano, footer.

Uso:  python scripts/construir_web.py
Datos dinámicos (los completa el navegador con assets/v4.js y assets/vivo.js):
noticias.json, cambio.json, videos.json, estado.json. Fotos: assets/fotos/creditos.json.
"""
import json
import math
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FOTOS = json.loads((RAIZ / "assets" / "fotos" / "creditos.json").read_text(encoding="utf-8"))

TV = "https://www.tradingview.com/?aff_id=1171961&aff_sub=web&source=wiqonlab"
BINANCE = "https://www.binance.com/register?ref=WDAVWR75"
WA = "https://wa.me/595987685651"
LAB = "https://github.com/wiqon/wiqon-lab"
DNIT_RG47 = "https://www.dnit.gov.py/web/portal-institucional/w/la-dnit-establece-obligaci%C3%B3n-de-informar-las-transacciones-con-criptoactivos"
BCB_RES = "https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero={n}"

# Íconos propios (trazo fino, se colorean con currentColor)
IC = {
    "matraz": '<path d="M9 3h6M10 3v6L4.5 18.5A1.6 1.6 0 0 0 5.9 21h12.2a1.6 1.6 0 0 0 1.4-2.5L14 9V3"/><path d="M7.5 15h9"/>',
    "escudo": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6L12 3Z"/><path d="m8.8 12.2 2.2 2.2 4.4-4.6"/>',
    "datos": '<ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v6c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-6"/><path d="M5 11.5v6c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-6"/>',
    "costos": '<path d="M4 7h16M4 12h16M4 17h10"/><circle cx="18" cy="17" r="2.5"/>',
    "muestra": '<path d="M4 19V5"/><path d="M4 19h16"/><path d="M8 15v-3M12 15V9M16 15v-6"/><path d="M14 5h5v5" />',
    "codigo": '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
    "regla": '<path d="M3 17 9 11l4 4 8-8"/><path d="M15 7h6v6"/>',
    "flecha": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "bot": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16h5"/>',
    "panel": '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M7 15v-3M11 15V9M15 15v-5M3.5 8h17"/>',
    "api": '<path d="M7 8 3 12l4 4M17 8l4 4-4 4"/><circle cx="12" cy="12" r="1.5"/>',
    "lupa": '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/><path d="M8.5 11h5"/>',
}


def ic(nombre, extra=""):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"{extra}>{IC[nombre]}</svg>'


def credito(clave, txt):
    f = FOTOS[clave]
    return (f'{txt}: <a href="{f["fuente"]}" target="_blank" rel="noopener">{f["autor"]}</a>, '
            f'<a href="{f["licencia_url"]}" target="_blank" rel="noopener">{f["licencia"]}</a>')


PLANTILLA = """<!doctype html>
<html lang="{{lang}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{titulo}}</title>
<meta name="description" content="{{descripcion}}">
<meta property="og:title" content="{{titulo}}">
<meta property="og:description" content="{{descripcion}}">
<meta property="og:image" content="https://wiqonlab.com/assets/og.png">
<meta property="og:url" content="{{url}}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{{og_locale}}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://wiqonlab.com/assets/og.png">
<meta name="theme-color" content="#060b14">
<link rel="canonical" href="{{url}}">
<link rel="alternate" hreflang="es" href="https://wiqonlab.com/">
<link rel="alternate" hreflang="pt-BR" href="https://wiqonlab.com/br/">
<link rel="alternate" hreflang="en" href="https://wiqonlab.com/en/">
<link rel="alternate" hreflang="x-default" href="https://wiqonlab.com/">
<link rel="icon" href="{{r}}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&family=Geist:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{r}}assets/v4.css">
<script>try{var t=localStorage.getItem("wiqon-tema");if(t)document.documentElement.dataset.tema=t;if(localStorage.getItem("wiqon-sesion")==="1")document.documentElement.classList.add("logueado");}catch(e){}</script>
{{ficha_marca}}
</head>
<body data-estado="{{r}}estado.json" data-raiz="{{r}}">
<a class="oculto" href="#productos">{{saltar}}</a>

<header class="nav">
  <div class="c">
    <a class="marca" href="{{inicio}}"><span class="corona s"><img src="{{r}}assets/logo.png" alt="" width="34" height="34"></span><span>WIQON</span></a>
    <nav class="nav-l" aria-label="{{nav_aria}}">
      <a href="#servicios">{{n_serv}}</a><a href="#productos">{{n_prod}}</a><a href="#laboratorio">{{n_lab}}</a>
      <a href="#mercado">{{n_datos}}</a><a href="#radar">{{n_noticias}}</a>
    </nav>
    <div class="nav-d">
      <div class="idioma" aria-label="{{idioma_aria}}"><a {{es_on}} href="{{r}}" lang="es">ES</a><a {{br_on}} href="{{r}}br/" lang="pt-BR">PT-BR</a><a {{en_on}} href="{{r}}en/" lang="en">EN</a></div>
      <button class="tema-btn" type="button" aria-label="{{tema_aria}}" aria-pressed="false" title="{{tema_aria}}"><svg class="luna" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/></svg><svg class="sol" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
      <button class="btn ch solo-visitante" type="button" data-acceso>{{ingresar}}</button>
      <button class="btn p ch solo-visitante" type="button" data-acceso>{{crear_cuenta}}</button>
      <div class="usuario solo-usuario" id="usuario"><span class="ini" aria-hidden="true">W</span><button type="button" id="salir">{{salir}}</button></div>
    </div>
  </div>
</header>

<div class="franja" role="region" aria-label="{{franja_aria}}"><div class="fr-in" id="franja" data-destino="#mercado"></div></div>

<main>
<section class="hero rio" aria-labelledby="h1">
  <canvas id="rio" aria-hidden="true"></canvas>
  <div class="c">
    <div class="rio-copia">
      <h1 id="h1">{{h1a}}</h1>
      <p class="sub">{{sub}}</p>
      <div class="acc">
        <a class="btn p" href="#laboratorio">{{cta_lab}}</a>
        <a class="btn" href="#mercado">{{cta_mercado}}</a>
        <a class="enl hero-otro" href="{{escaneo_href}}">{{cta_escaneo}} →</a>
      </div>
      <div class="rio-lectura" aria-live="polite">
        <div class="rio-dato"><b id="rio-precio">—</b><span>{{rio_precio}}</span></div>
        <div class="rio-dato"><b id="rio-ritmo">—</b><span>{{rio_ritmo}}</span></div>
        <div class="rio-presion"><div class="tira"><i id="rio-tira"></i></div><div class="rotulos"><span id="rio-compra">{{rio_compras}}</span><span id="rio-venta">{{rio_ventas}}</span></div></div>
      </div>
      <a class="rio-regla" href="#laboratorio" aria-label="{{regla_t}}">
        <span class="est est-regla">…</span>
        <span class="rr-escala" aria-hidden="true"><i class="rr-cero"></i><i class="rr-aguja" id="rr-aguja"></i></span>
        <span class="rr-txt"><b id="h-dist">—</b> {{rr_txt}} · {{h_desde}} <b id="h-desde">—</b></span>
      </a>
      <p class="rio-leyenda">{{rio_leyenda}} <span id="rio-estado"></span></p>
    </div>
  </div>
</section>

{{prueba_sec}}
{{servicios_sec}}

<section class="s" id="mercado" aria-labelledby="mv-t" style="padding-top:44px">
  <div class="c">
    <div class="cab"><div><span class="vol">{{mv_vol}}</span><h2 class="t" id="mv-t">{{mv_h2}}</h2></div><p class="der">{{mv_p}}</p></div>
    <div class="pestanas" role="tablist" aria-label="{{mv_vol}}">
      <button role="tab" id="t-cripto" aria-controls="p-cripto" aria-selected="true">{{tab_cripto}}</button>
      <button role="tab" id="t-acciones" aria-controls="p-acciones" aria-selected="false" tabindex="-1">{{tab_acciones}}</button>
      <button role="tab" id="t-b3" aria-controls="p-b3" aria-selected="false" tabindex="-1">{{tab_b3}}</button>
      <button role="tab" id="t-futuros" aria-controls="p-futuros" aria-selected="false" tabindex="-1">{{tab_futuros}}</button>
      <button role="tab" id="t-forex" aria-controls="p-forex" aria-selected="false" tabindex="-1">Forex</button>
      <button role="tab" id="t-economia" aria-controls="p-economia" aria-selected="false" tabindex="-1">{{tab_economia}}</button>
    </div>
    <div class="panel-m" id="p-cripto" role="tabpanel" aria-labelledby="t-cripto">
    <div class="envivo">
      <div class="mercados">
        <table aria-describedby="mv-t">
          <thead><tr><th>{{mv_activo}}</th><th class="r">{{mv_precio}}</th><th class="r">24 h</th><th class="r om">{{mv_tend}}</th></tr></thead>
          <tbody id="mercados-vivo"><tr><td colspan="4" class="meta">{{cargando}}</td></tr></tbody>
        </table>
        <p class="meta" style="padding:8px 12px"><span class="vivo-b" id="mv-estado" data-estado="conectando">{{en_vivo}}</span> {{mv_fuente}}</p>
        <div class="mv-ficha" id="mv-ficha" aria-live="polite"></div>
      </div>
      <div class="tv" id="tv">
        <div class="tv-cab"><b>{{tv_t}} · <span id="tv-sim">BTC/USDT</span></b><span class="meta">{{tv_nota}} <a href="{{tv_link}}" target="_blank" rel="sponsored noopener" style="color:var(--suave)">TradingView</a> ({{tv_af}})</span></div>
        <div class="tv-ctl" id="tv-ctl"></div>
        <div class="tv-cuerpo" id="tv-cuerpo" data-locale="{{tv_locale}}"><div class="tv-espera">{{cargando}}</div></div>
      </div>
    </div>
    <div class="favs" id="favoritos" aria-labelledby="favs-t">
      <div class="favs-cab"><h3 id="favs-t">{{favs_t}} <span class="nuevo">{{nuevo}}</span></h3><p class="meta">{{favs_p}}</p></div>
      <div id="favs-cuerpo"><p class="meta">{{cargando}}</p></div>
    </div>
    </div>
    <div class="panel-m" id="p-acciones" role="tabpanel" aria-labelledby="t-acciones" hidden data-cargar="acciones">
      <div class="widget" id="w-acciones"></div><p class="nota-w">{{nota_acciones}} {{nota_tv}}</p>
    </div>
    <div class="panel-m" id="p-b3" role="tabpanel" aria-labelledby="t-b3" hidden data-cargar="b3">
      <div class="widget" id="w-b3"></div><p class="nota-w">{{nota_b3}} {{nota_tv}}</p>
    </div>
    <div class="panel-m" id="p-futuros" role="tabpanel" aria-labelledby="t-futuros" hidden data-cargar="futuros">
      <div class="widget" id="w-futuros"></div><p class="nota-w">{{nota_futuros}} {{nota_tv}}</p>
    </div>
    <div class="panel-m" id="p-forex" role="tabpanel" aria-labelledby="t-forex" hidden data-cargar="forex">
      <div class="widget" id="w-forex"></div><p class="nota-w">{{nota_forex}} {{nota_tv}}</p>
    </div>
    <div class="panel-m" id="p-economia" role="tabpanel" aria-labelledby="t-economia" hidden data-cargar="mapa calendario">
      <div class="bloqueo solo-visitante"><div class="txt"><span class="candado"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></span><div><b>{{bl_eco_t}}</b><span>{{bl_eco}}</span></div></div><button class="btn p ch" type="button" data-acceso>{{crear_cuenta}}</button></div>
      <div class="dos privado">
        <div class="mapa" id="mapa-inflacion">
          <h3>{{mapa_t}}</h3><p class="meta">{{mapa_p}}</p>
          <svg id="mapa-svg" role="img" aria-label="{{mapa_t}}"></svg>
          <div class="tip" id="mapa-tip" hidden></div>
          <div class="escala" id="mapa-escala"></div>
          <ul class="ranking" id="mapa-ranking"></ul>
          <p class="nota-w" id="mapa-fuente">{{cargando}}</p>
          <p class="est-l"><span data-salud="inflacion"></span></p>
        </div>
        <div><div class="widget" id="w-calendario"></div><p class="nota-w">{{nota_cal}} {{nota_tv}}</p></div>
      </div>
    </div>
  </div>
</section>

<section class="s" id="defi" aria-labelledby="defi-t">
  <div class="c">
    <div class="cab"><div><span class="vol">{{df_vol}}</span><h2 class="t" id="defi-t">{{df_h2}}</h2></div><p class="der">{{df_p}}</p></div>
    <div class="defi-top">
      <div class="defi-total">
        <span class="defi-lbl">{{df_total_t}}</span>
        <div class="defi-cifra"><b id="df-total">—</b><span id="df-var" class="defi-var"></span></div>
        <svg id="df-serie" class="defi-serie" viewBox="0 0 600 140" preserveAspectRatio="none" aria-hidden="true"></svg>
        <span class="defi-nota">{{df_total_n}}</span>
      </div>
      <div class="defi-monedas"><span class="defi-lbl">{{df_monedas_t}}</span><ul id="df-monedas"></ul></div>
    </div>
    <div class="bloqueo solo-visitante"><div class="txt"><span class="candado"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></span><div><b>{{bl_defi_t}}</b><span>{{bl_defi}}</span></div></div><button class="btn p ch" type="button" data-acceso>{{crear_cuenta}}</button></div>
    <div class="defi-bajo vista-previa">
      <div class="defi-rend">
        <h3 class="defi-h3">{{df_rend_t}}</h3>
        <table class="tabla defi-tabla"><thead><tr><th>{{df_c_prot}}</th><th>{{df_c_mon}}</th><th class="om">{{df_c_red}}</th><th class="r">{{df_c_apy}}</th><th class="r om">{{df_c_tvl}}</th></tr></thead><tbody id="df-rend"><tr><td colspan="5" class="meta">{{cargando}}</td></tr></tbody></table>
        <p class="nota">{{df_riesgo}}</p>
      </div>
      <div class="defi-cadenas"><h3 class="defi-h3">{{df_cad_t}}</h3><ul id="df-cadenas"></ul></div>
    </div>
    <p class="meta defi-fuente" id="df-fuente">{{df_fuente}}</p>
    <p class="est-l"><span data-salud="defi"></span></p>
  </div>
</section>

<div class="prueba" aria-label="{{prueba_aria}}">
  <div class="c">
    <div class="pr">{{ic_datos}}<div><b>{{p1}}</b><span>{{p1s}}</span></div></div>
    <div class="pr">{{ic_costos}}<div><b>{{p2}}</b><span>{{p2s}}</span></div></div>
    <div class="pr">{{ic_muestra}}<div><b>{{p3}}</b><span>{{p3s}}</span></div></div>
    <div class="pr">{{ic_codigo}}<div><b>{{p4}}</b><span>{{p4s}}</span></div></div>
    <div class="region-foto"><img src="{{r}}assets/frontera.svg" alt="{{foto_alt}}" width="1600" height="560" loading="lazy"><span>{{ciudades}}</span></div>
  </div>
</div>

<section class="s" id="productos" aria-labelledby="prod-t">
  <div class="c">
    <div class="cab"><div><span class="vol">{{prod_vol}}</span><h2 class="t" id="prod-t">{{prod_h2}}</h2></div><p class="der">{{prod_p}}</p></div>
    <div class="pilares">
      <article class="pilar ap">
        <figure class="p-img"><a href="{{r}}assets/productos/laboratorio_{{img_idi}}.webp" target="_blank" rel="noopener"><img src="{{r}}assets/productos/laboratorio_{{img_idi}}.webp" width="1200" height="675" alt="{{img_a_alt}}" loading="lazy" decoding="async"></a><figcaption>{{img_a}}</figcaption></figure>
        <div class="p-cab"><span class="p-ic">{{ic_matraz}}</span><h3>{{a_t}}</h3><span class="chip-e ok">{{a_chip}}</span></div>
        <p class="que">{{a_que}}</p>
        <p class="problema"><b>{{problema}}</b> {{a_prob}}</p>
        <div class="evid">{{a_evid}}</div>
        <div class="pie-p"><a class="enl" href="#laboratorio">{{a_cta}} {{ic_flecha}}</a><span class="limite">{{a_lim}}</span></div>
      </article>
      <article class="pilar dest ap" id="shield">
        <figure class="p-img"><a href="{{r}}assets/productos/shield.webp" target="_blank" rel="noopener"><img src="{{r}}assets/productos/shield.webp" width="1200" height="675" alt="{{img_b_alt}}" loading="lazy" decoding="async"></a><figcaption>{{img_b}}</figcaption></figure>
        <div class="p-cab"><span class="p-ic">{{ic_escudo}}</span><h3>WIQON Shield</h3><span class="chip-e {{b_chip_cls}}">{{b_chip}}</span></div>
        <p class="que">{{b_que}}</p>
        <p class="problema"><b>{{problema}}</b> {{b_prob}}</p>
        <div class="evid mt5">{{b_evid}}</div>
        <div class="pie-p"><a class="btn p ch" href="{{b_href}}">{{b_cta}}</a><span class="limite">{{b_lim}}</span></div>
      </article>
      <article class="pilar ap" id="automatizacion">
        <figure class="p-img"><a href="{{r}}assets/productos/datos_{{img_idi}}.webp" target="_blank" rel="noopener"><img src="{{r}}assets/productos/datos_{{img_idi}}.webp" width="1200" height="675" alt="{{img_c_alt}}" loading="lazy" decoding="async"></a><figcaption>{{img_c}}</figcaption></figure>
        <div class="p-cab"><span class="p-ic">{{ic_datos}}</span><h3>{{c_t}}</h3><span class="chip-e ok">{{c_chip}}</span></div>
        <p class="que">{{c_que}}</p>
        <p class="problema"><b>{{problema}}</b> {{c_prob}}</p>
        <ul class="servs">{{c_lista}}</ul>
        <div class="pie-p"><a class="btn wa ch" href="{{c_href}}" target="_blank" rel="noopener">{{c_cta}}</a><a class="enl" href="mailto:contacto@wiqonlab.com">contacto@wiqonlab.com</a></div>
      </article>
    </div>
  </div>
</section>

<section class="s" id="laboratorio" aria-labelledby="met-t">
  <div class="c">
    <div class="cab"><div><span class="vol">{{met_vol}}</span><h2 class="t" id="met-t">{{met_h2}}</h2></div><p class="der">{{met_p}}</p></div>
    <ol class="metodo">{{pasos}}</ol>
    <div class="principios">{{principios}}</div>
    <div class="bloqueo solo-visitante"><div class="txt"><span class="candado"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></span><div><b>{{bl_lab_t}}</b><span>{{bl_lab}}</span></div></div><button class="btn p ch" type="button" data-acceso>{{crear_cuenta}}</button></div>
    <div class="lab-g vista-previa">
      <div class="ap">
        <table class="tabla">
          <caption class="oculto">{{tabla_cap}}</caption>
          <thead><tr><th>{{lx_hip}}</th><th>{{lx_tipo}}</th><th class="om">{{lx_res}}</th><th>{{lx_ver}}</th></tr></thead>
          <tbody>{{experimentos}}</tbody>
        </table>
        <p class="nota">{{lab_ley}}</p>
      </div>
      <aside class="vivo ap" aria-label="{{vivo_aria}}">
        <div class="et"><span><span class="tipo real">REAL</span> {{vivo_nombre}}</span><span id="vela">—</span></div>
        <div class="senal" id="senal">{{cargando}}</div>
        <div class="meta" id="desde"></div>
        <div class="datos-v"><div><b id="cierre">—</b><span>{{d_cierre}}</span></div><div><b id="sma">—</b><span>{{d_media}}</span></div><div><b id="dist">—</b><span>{{d_dist}}</span></div></div>
        <p class="actualizado" id="actualizado"></p>
        <p class="est-l"><span data-salud="estrategia"></span></p>
        <p class="nota">{{vivo_nota}}</p>
      </aside>
    </div>
  </div>
</section>

<section class="s privado" id="contexto" aria-labelledby="snap-t">
  <div class="c">
    <div class="snap">
      <div class="intro"><span class="vol">{{snap_vol}}</span><h2 id="snap-t">{{snap_h2}}</h2><p>{{snap_p}}</p><p class="est-l"><span data-salud="cambio"></span></p></div>
      <div class="dato-m"><span class="q">Bitcoin · BTC/USDT</span><span class="v" id="snap-btc">—</span><span class="f" id="snap-btc-f">{{cargando}}</span></div>
      <div class="dato-m"><span class="q"><i>PY</i> USD/PYG</span><span class="v" id="snap-pyg">—</span><span class="f" id="snap-pyg-f">{{cargando}}</span></div>
      <div class="dato-m"><span class="q"><i>BR</i> USD/BRL</span><span class="v" id="snap-brl">—</span><span class="f" id="snap-brl-f">{{cargando}}</span></div>
      <div class="dato-m"><span class="q"><i>PY·BR</i> BRL/PYG</span><span class="v" id="snap-brlpyg">—</span><span class="f" id="snap-brlpyg-f">{{cargando}}</span></div>
    </div>
    <details class="mas">
      <summary>{{snap_mas}}</summary>
      <table class="tabla" id="tabla-cambio">
        <thead><tr><th>{{tc_moneda}}</th><th class="v">{{tc_valor}}</th><th class="om">{{tc_fuente}}</th><th>{{tc_fecha}}</th></tr></thead>
        <tbody><tr><td colspan="4" class="u">{{cargando}}</td></tr></tbody>
      </table>
      <p class="nota" id="cambio-act"></p>
      <p class="nota">{{cambio_nota}}</p>
    </details>
  </div>
</section>

<section class="s" id="radar" data-prioridad="{{prioridad}}" aria-labelledby="radar-t">
  <div class="c">
    <div class="radar-cab">
      <div><span class="vol">{{radar_vol}}</span><h2 id="radar-t">{{radar_h2}}</h2><p>{{radar_p}}</p></div>
      <div class="meta" id="radar-info" aria-live="polite">{{cargando}}</div>
    </div>
    <div class="privado">
    <div class="filtros" role="group" aria-label="{{filtros_aria}}">
      <div class="grupo"><span>{{f_region}}</span>
        <button class="chip" data-f="region:todas" aria-pressed="true">{{f_todas}}</button>
        <button class="chip" data-f="region:PY" aria-pressed="false">Paraguay</button>
        <button class="chip" data-f="region:BR" aria-pressed="false">Brasil</button>
        <button class="chip" data-f="region:LATAM" aria-pressed="false">{{f_la}}</button>
      </div>
      <div class="grupo"><span>{{f_periodo}}</span>
        <button class="chip" data-f="horas:24" aria-pressed="false">24 h</button>
        <button class="chip" data-f="horas:72" aria-pressed="true">{{f_3d}}</button>
        <button class="chip" data-f="horas:168" aria-pressed="false">{{f_7d}}</button>
      </div>
      <div class="grupo"><label for="f-idioma"><span>{{f_idioma}}</span></label>
        <select class="sel" id="f-idioma" data-s="idioma"><option value="todos">{{f_todos}}</option><option value="es">Español</option><option value="pt">Português</option></select></div>
      <div class="grupo"><label for="f-cat"><span>{{f_cat}}</span></label><select class="sel" id="f-cat" data-s="cat">{{opciones_cat}}</select></div>
    </div>
    </div>
    <p class="est-l"><span data-salud="radar"></span></p>
    <p class="aviso-r" id="radar-aviso" aria-live="polite"></p>
    <ul class="notas" id="radar-lista" aria-live="polite"></ul>
    <div class="privado">
    <div class="radar-pie">
      <p class="meta">{{radar_nota}}</p>
      <div style="display:flex;gap:10px"><button class="btn ch" id="radar-mas" hidden>{{ver_mas}}</button><button class="btn ch" id="radar-btn" aria-expanded="false" aria-controls="radar-lista">{{ver_completo}}</button></div>
    </div>
    <div class="historias">{{historias}}</div>
    </div>
    <div class="solo-visitante radar-mas-v"><div class="bloqueo solo-visitante"><div class="txt"><span class="candado"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></span><div><b>{{bl_radar_t}}</b><span>{{bl_radar}}</span></div></div><button class="btn p ch" type="button" data-acceso>{{crear_cuenta}}</button></div></div>
  </div>
</section>

<section class="s solo-usuario" id="descargas" aria-labelledby="desc-t">
  <div class="c">
    <div class="cab"><div><span class="vol">{{desc_vol}}</span><h2 class="t" id="desc-t">{{desc_h2}}</h2></div><p class="der">{{desc_p}}</p></div>
    <div class="pilares">{{descargas}}</div>
  </div>
</section>

<section class="s" id="nosotros" aria-labelledby="nos-t">
  <div class="c humano">
    <div class="ap">
      <span class="vol">{{nos_vol}}</span>
      <blockquote id="nos-t">{{cita}}</blockquote>
      {{nos_texto}}
      <div class="redes">{{redes}}</div>
      <div class="faq">{{faq}}</div>
    </div>
    <div class="ap">
      <span class="vol">{{vid_vol}}</span>
      <div class="videos" id="videos" data-canal="{{canal}}">
        <div id="vid-principal"><p class="meta">{{cargando}}</p></div>
        <ul class="vid-l" id="vid-lista"></ul>
      </div>
      <p style="margin-top:14px"><a class="enl" href="https://www.youtube.com/@{{canal}}?sub_confirmation=1" target="_blank" rel="noopener">{{vid_sub}} {{ic_flecha}}</a></p>
      <img class="ilus" src="{{r}}assets/frontera.svg" alt="{{foto_alt}}" width="1600" height="560" loading="lazy" style="margin-top:26px">
    </div>
  </div>
</section>
<section class="s solo-visitante" id="registro" aria-labelledby="reg-t">
  <div class="c"><div class="registro">
    <div><span class="vol">{{reg_vol}}</span><h2 id="reg-t">{{reg_h2}}</h2><p>{{reg_p}}</p>
      <div class="acc" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><button class="btn p" type="button" data-acceso>{{crear_cuenta}} {{ic_flecha}}</button></div></div>
    <ul>{{reg_lista}}</ul>
    <div class="reg-informes" aria-hidden="true">{{reg_informes}}</div>
  </div></div>
</section>
</main>

<footer>
  <div class="c">
    <div class="pie">
      <div><a class="marca" href="{{inicio}}"><span class="corona m"><img src="{{r}}assets/logo.png" alt="" width="50" height="50"></span><span>WIQON</span></a><p>{{pie_desc}}</p>
        <p><a href="{{r}}" lang="es" style="display:inline">Español</a> · <a href="{{r}}br/" lang="pt-BR" style="display:inline">Português (Brasil)</a> · <a href="{{r}}en/" lang="en" style="display:inline">English</a></p></div>
      <div><h5>{{n_prod}}</h5><a href="#laboratorio">{{a_t}}</a><a href="{{b_href}}">WIQON Shield</a><a href="{{au_href}}">{{au_txt}}</a><a href="#servicios">{{c_t}}</a><a href="#radar">News Radar</a></div>
      <div><h5>{{pie_fuentes}}</h5>{{pie_fuentes_links}}</div>
      <div><h5>{{pie_her}}</h5>{{pie_her_links}}</div>
      <div><h5>{{pie_cont}}</h5><a href="{{cont_url}}">{{cont_txt}}</a><a href="{{colab_url}}">{{colab_txt}}</a><a href="mailto:contacto@wiqonlab.com">contacto@wiqonlab.com</a><a href="{{wa_hola}}" target="_blank" rel="noopener">WhatsApp +595 987 685 651</a><a href="{{term_url}}">{{term_txt}}</a><a href="{{dev_url}}">{{dev_txt}}</a><a href="{{priv_url}}">{{priv_txt}}</a></div>
    </div>
    <div class="legal">
      <p><b>{{pie_act_t}}</b> {{pie_act}}</p>
      <p><b>{{pie_met_t}}</b> {{pie_met}}</p>
      <p><b>{{pie_priv_t}}</b> {{pie_priv}}</p>
      <p><b>{{pie_riesgo_t}}</b> {{pie_riesgo}}</p>
      <div class="pie-fund"><span><b style="color:var(--suave)">Ing. Avelino González</b> · {{fundador_rol}}</span></div>
      <p class="redes-pie"><b>{{pie_redes_t}}</b> {{pie_redes}}</p>
      <p><b>{{pie_tit_t}}</b> Avelino González Melgarejo · {{pie_tit}}</p>
      <p>© <span id="anio">2026</span> WIQON · Asunción · Ciudad del Este · Foz do Iguaçu</p>
    </div>
  </div>
</footer>

<dialog class="acceso" id="acceso" aria-labelledby="acc-t">
  <form class="cuerpo" id="acc-form" novalidate>
    <div class="cab-d"><h3 id="acc-t">{{acc_t}}</h3><button class="cerrar" type="button" aria-label="{{cerrar}}">×</button></div>
    <p>{{acc_p}}</p>
    <label class="campo" for="acc-email">Email</label>
    <input type="email" id="acc-email" name="email" autocomplete="email" required placeholder="{{acc_ph}}">
    <label class="check"><input type="checkbox" id="acc-priv" required> <span>{{acc_priv}}</span></label>
    <label class="check"><input type="checkbox" id="acc-nov"> <span>{{acc_nov}}</span></label>
    <button class="btn p" type="submit">{{acc_btn}}</button>
    <p class="msg" id="acc-msg" role="status" aria-live="polite"></p>
    <p class="pie-d">{{acc_pie}}</p>
  </form>
</dialog>
<script src="{{r}}assets/vendor/supabase-2.119.0.js"></script>
<script src="{{r}}assets/cuenta.js"></script>
<script src="{{r}}assets/vivo.js"></script>
<script src="{{r}}assets/v4.js"></script>
<script src="{{r}}assets/favoritos.js"></script>
<script src="{{r}}assets/mercados.js"></script>
<script src="{{r}}assets/rio.js"></script>
<script src="{{r}}assets/franja.js"></script>
<script src="{{r}}assets/carrera.js" defer></script>
<script src="{{r}}assets/defi.js"></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "c394b4ca4e5144b19a861d3203511d84"}'></script>
<script src="{{r}}assets/asistente.js" defer></script>
</body>
</html>
"""

CATS = ["regulacion", "impuestos", "criptoactivos", "stablecoins", "pagos", "fintech", "finanzas", "mercados", "macroeconomia", "empresas", "seguridad"]
CAT_ES = ["Regulación", "Impuestos", "Criptoactivos", "Stablecoins", "Pagos", "Fintech", "Finanzas", "Mercados", "Macroeconomía", "Empresas", "Seguridad"]
CAT_PT = ["Regulação", "Impostos", "Criptoativos", "Stablecoins", "Pagamentos", "Fintech", "Finanças", "Mercados", "Macroeconomia", "Empresas", "Segurança"]
ICONOS = {f"ic_{k}": ic(k) for k in IC}


def opciones(todas, nombres):
    return f'<option value="todas">{todas}</option>' + "".join(f'<option value="{c}">{n}</option>' for c, n in zip(CATS, nombres))


def exp(hip, tipo, tipo_txt, res, ver, cls, href):
    afuera = ' target="_blank" rel="noopener"' if href.startswith("http") else ""  # las páginas propias se abren en la misma pestaña
    return (f'<tr><td><a href="{href}"{afuera}>{hip}</a></td><td><span class="tipo {tipo}">{tipo_txt}</span></td>'
            f'<td class="om">{res}</td><td class="ver {cls}">{ver}</td></tr>')


ALT_PASOS = {
    "es": ["Gráfico diario de BTC con su media de 100 días", "La regla escrita en nuestra terminal: estado, nivel de salida y regla",
           "Curva del backtest 2018–2026 con costos: filtro contra comprar y mantener",
           "Saldo de la misma regla en un broker real con spreads y swaps, cuenta demo 2022–2026",
           "MetaTrader 5 con WIQON Shield operando en una cuenta demo"],
    "pt": ["Gráfico diário do BTC com a média de 100 dias", "A regra escrita no nosso terminal: estado, nível de saída e regra",
           "Curva do backtest 2018–2026 com custos: filtro contra comprar e segurar",
           "Saldo da mesma regra numa corretora real com spreads e swaps, conta demo 2022–2026",
           "MetaTrader 5 com o WIQON Shield operando numa conta demo"],
    "en": ["BTC daily chart with its 100-day average", "The rule written in our terminal: status, exit level and rule",
           "Backtest curve 2018–2026 with costs: filter against buy and hold",
           "Balance of the same rule at a real broker with spreads and swaps, demo account 2022–2026",
           "MetaTrader 5 with WIQON Shield running on a demo account"],
}


def pasos(items, idioma="es"):
    img = "pt" if idioma == "pt" else "es"
    return "".join(f'<li class="paso ap"><img class="paso-img" src="{{{{r}}}}assets/pasos/{i}_{img}.webp" width="640" height="360" '
                   f'alt="{ALT_PASOS[idioma][i - 1]}" loading="lazy" decoding="async"><span class="n">{i}</span><h3>{t}</h3><p>{d}</p></li>'
                   for i, (t, d) in enumerate(items, 1))


# Sellos de producto (assets/distintivos, ver construir_distintivos.py): franja destacada arriba de «Qué ofrecemos».
SELLOS = {
    "es": ("Nuestros sellos", [("shield", "WIQON Shield", "Riesgo automático en MT5", "shield/", ""),
                               ("ciberseguridad", "Ciberseguridad", "Escaneo gratis de tu web", "ciberseguridad/", "Nuevo"),
                               ("tokenizacion", "Tokenización", "Vales y saldo en blockchain", "laboratorio/vale-agm/", ""),
                               ("auditoria", "Auditoría", "De estrategias y bots", "auditoria-bots/", ""),
                               ("libro", "Libro", "¿Ventaja o suerte?", "libro/", ""),
                               ("laboratorio", "Laboratorio", "20+ estrategias probadas", "#laboratorio", "")]),
    "pt": ("Nossos selos", [("shield", "WIQON Shield", "Risco automático no MT5", "#shield", ""),
                            ("ciberseguridad", "Cibersegurança", "Escaneamento grátis do seu site", "ciberseguranca/", "Novo"),
                            ("tokenizacion", "Tokenização", "Vales e saldo em blockchain", "../laboratorio/vale-agm/", ""),
                            ("auditoria", "Auditoria", "De estratégias e robôs", "auditoria-robos/", ""),
                            ("libro", "Livro", "Vantagem ou sorte?", "livro/", ""),
                            ("laboratorio", "Laboratório", "20+ estratégias testadas", "#laboratorio", "")]),
    "en": ("Our seals", [("shield", "WIQON Shield", "Automatic risk control in MT5", "shield/", ""),
                         ("ciberseguridad", "Cybersecurity", "Free website scan", "../escaneo/", "New"),
                         ("tokenizacion", "Tokenization", "Vouchers and balance on blockchain", "../laboratorio/vale-agm/", ""),
                         ("auditoria", "Audit", "Strategies and bots", "bot-audit/", ""),
                         ("libro", "Book", "Edge or luck?", "book/", ""),
                         ("laboratorio", "Laboratory", "20+ strategies tested", "#laboratorio", "")]),
}
ACENTOS = {"shield": "#2ad4ff", "ciberseguridad": "#3be08a", "tokenizacion": "#ffd76a", "auditoria": "#a78bfa", "libro": "#ff9f43", "laboratorio": "#17c3e6"}
SELLOS_CSS = ("<style>.sellos{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:6px 0 30px}"
              ".sello-p{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;padding:18px 10px 16px;"
              "border-radius:18px;border:1px solid rgba(127,127,127,.22);text-decoration:none;color:inherit;transition:transform .2s ease,border-color .2s ease}"
              ".sello-p img{width:112px;height:112px;margin-bottom:6px;transition:transform .4s cubic-bezier(.2,.8,.2,1)}"
              ".sello-p b{font-size:1rem}.sello-p small{font-size:.86rem;opacity:.78;line-height:1.3}"
              ".sello-p:hover,.sello-p:focus-visible{transform:translateY(-3px);border-color:var(--ac)}"
              ".sello-p:hover img,.sello-p:focus-visible img{transform:rotate(-8deg) scale(1.05)}"
              ".sello-p .nv{position:absolute;top:10px;right:10px;font-size:.7rem;font-weight:800;padding:3px 8px;border-radius:99px;background:var(--ac);color:#06142e}"
              "@media (prefers-reduced-motion:reduce){.sello-p,.sello-p img{transition:none}}</style>")


def sellos(lang, r=""):
    titulo, items = SELLOS[lang]
    suf = "" if lang == "es" else f"_{lang}"
    tarjetas = "".join(
        f'<a class="sello-p" href="{href}" style="--ac:{ACENTOS[k]}">{f"<span class=nv>{nv}</span>" if nv else ""}'
        f'<img src="{r}assets/distintivos/{k}{suf}.svg" width="112" height="112" alt="" loading="lazy" decoding="async">'
        f'<b>{nombre}</b><small>{desc}</small></a>' for k, nombre, desc, href, nv in items)
    return f'{SELLOS_CSS}<nav class="sellos" aria-label="{titulo}">{tarjetas}</nav>'


# «Qué hacemos» (dic-2026): los servicios en primer plano, justo después del río. Precios = los publicados en cada página;
# donde no hay precio publicado se dice «presupuesto sin costo» (nunca inventar uno).
WA_SERV = {"es": f"{WA}?text=Hola%20WIQON%2C%20quiero%20automatizar%20algo%20en%20mi%20negocio.",
           "pt": f"{WA}?text=Ol%C3%A1%20WIQON%2C%20quero%20automatizar%20algo%20no%20meu%20neg%C3%B3cio.",
           "en": f"{WA}?text=Hi%20WIQON%2C%20I%27d%20like%20to%20automate%20something%20in%20my%20business."}
QUE_HACEMOS = {
    "es": ("Qué hacemos", "Seguridad, automatización y finanzas medidas. Cada servicio con su precio a la vista: documentamos, no prometemos.", "Ver más", [
        ("ciberseguridad", "Ciberseguridad", "Vemos tu sitio como lo ve un atacante, antes que él.", "Escaneo gratis · revisión US$ 120 · vigilancia US$ 30/mes", "escaneo/", ""),
        ("postcuantico", "Cifrado postcuántico", "Lo que hoy cifrás sigue secreto cuando lleguen las computadoras cuánticas (ML-KEM, NIST).", "US$ 190 por servidor o sitio", "postcuantico/", "Nuevo"),
        ("automatizacion", "Automatización y datos", "Bots, paneles y flujos que trabajan solos y se pueden medir.", "Presupuesto gratis", "automatizacion/", ""),
        ("auditoria", "Auditoría de bots", "Antes de pagarle a un bot, medimos si de verdad gana.", "Desde US$ 80", "auditoria-bots/", ""),
        ("tokenizacion", "Tokenización", "Vales, garantías y puntos de tu comercio en blockchain (Ley 7572).", "Presupuesto gratis", "laboratorio/vale-agm/", ""),
        ("shield", "WIQON Shield", "Corta el riesgo de forma automática en MetaTrader 5.", "Demo gratis · licencia desde US$ 59/año", "shield/", ""),
        ("laboratorio", "Laboratorio", "Más de 20 estrategias probadas con costos reales y resultados abiertos.", "Gratis con tu cuenta", "#laboratorio", ""),
        ("libro", "Libro", "«¿Ventaja o suerte?»: cómo distinguir una estrategia real de una racha.", "US$ 9,99", "libro/", "")]),
    "pt": ("O que fazemos", "Segurança, automação e finanças medidas. Cada serviço com o preço à vista: documentamos, não prometemos.", "Ver mais", [
        ("ciberseguridad", "Cibersegurança", "Vemos o seu site como um atacante vê, antes dele.", "Escaneamento grátis · revisão US$ 120 · vigilância US$ 30/mês", "escaneo/", ""),
        ("postcuantico", "Criptografia pós-quântica", "O que você cifra hoje continua secreto quando chegarem os computadores quânticos (ML-KEM, NIST).", "US$ 190 por servidor ou site", "pos-quantico/", "Novo"),
        ("automatizacion", "Automação e dados", "Robôs, painéis e fluxos que trabalham sozinhos e podem ser medidos.", "Orçamento sem custo", "automacao/", ""),
        ("auditoria", "Auditoria de robôs", "Antes de pagar um robô, medimos se ele ganha de verdade.", "A partir de US$ 80", "auditoria-robos/", ""),
        ("tokenizacion", "Tokenização", "Vales, garantias e pontos do seu comércio em blockchain.", "Orçamento sem custo", "../laboratorio/vale-agm/", ""),
        ("shield", "WIQON Shield", "Corta o risco automaticamente no MetaTrader 5.", "Demo grátis · licença a partir de US$ 59/ano", "#shield", ""),
        ("laboratorio", "Laboratório", "Mais de 20 estratégias testadas com custos reais e resultados abertos.", "Grátis com a sua conta", "#laboratorio", ""),
        ("libro", "Livro", "«Vantagem ou sorte?»: como distinguir uma estratégia real de uma sequência de sorte.", "US$ 9,99", "livro/", "")]),
    "en": ("What we do", "Security, automation and measured finance. Every service with its price in plain sight: we document, we don't promise.", "Learn more", [
        ("ciberseguridad", "Cybersecurity", "We look at your website the way an attacker does, before they do.", "Free scan · review US$ 120 · monitoring US$ 30/month", "../escaneo/", ""),
        ("postcuantico", "Post-quantum encryption", "What you encrypt today stays secret when quantum computers arrive (ML-KEM, NIST).", "US$ 190 per server or site", "post-quantum/", "New"),
        ("automatizacion", "Automation and data", "Bots, dashboards and workflows that run on their own and can be measured.", "Free quote", "automation/", ""),
        ("auditoria", "Bot audit", "Before you pay for a bot, we measure whether it really wins.", "From US$ 80", "bot-audit/", ""),
        ("tokenizacion", "Tokenization", "Vouchers, warranties and loyalty points for your business on blockchain.", "Free quote", "../laboratorio/vale-agm/", ""),
        ("shield", "WIQON Shield", "Cuts risk automatically in MetaTrader 5.", "Free demo · license from US$ 59/year", "shield/", ""),
        ("laboratorio", "Laboratory", "20+ strategies tested with real costs and open results.", "Free with your account", "#laboratorio", ""),
        ("libro", "Book", "“Edge or luck?”: how to tell a real strategy from a lucky streak.", "US$ 9.99", "book/", "")]),
}
ACENTOS.update({"postcuantico": "#5eead4", "automatizacion": "#f472b6"})
QH_CSS = ("<style>.qh{padding:56px 0 40px}.qh .cab p{max-width:620px}"
          ".qh-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin-top:22px;list-style:none;padding:0}"
          ".qh-t{position:relative;display:flex;flex-direction:column;height:100%;padding:18px 18px 16px;border-radius:16px;border:1px solid var(--borde2);"
          "background:var(--sup);color:inherit;text-decoration:none;transition:transform .2s ease,border-color .2s ease}"
          ".qh-t:hover,.qh-t:focus-visible{transform:translateY(-3px);border-color:var(--ac)}"
          ".qh-c{display:flex;align-items:center;gap:12px;margin-bottom:10px}.qh-c img{width:60px;height:60px;flex:none}"
          ".qh-c h3{font-size:1.02rem;line-height:1.25;margin:0}.qh-t:has(.nv) .qh-c{padding-right:46px}"
          ".qh-t p{font-size:.92rem;color:var(--suave);line-height:1.45;margin:0 0 14px;flex:1}"
          ".qh-pr{font-weight:700;font-size:.9rem;line-height:1.35;padding-top:12px;border-top:1px solid var(--borde)}"
          ".qh-v{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-size:.86rem;color:var(--texto);font-weight:600}.qh-v i{font-style:normal;color:var(--ac)}"
          ".qh-t .nv{position:absolute;top:12px;right:12px;font-size:.7rem;font-weight:800;padding:3px 8px;border-radius:99px;background:var(--ac);color:#06142e}"
          "@media (max-width:560px){.qh{padding:40px 0 28px}.qh-g{grid-template-columns:1fr}.qh-c img{width:52px;height:52px}}"
          "@media (prefers-reduced-motion:reduce){.qh-t{transition:none}}</style>")


# ---------- la carrera: cuatro estrategias con la misma largada ----------
# Curvas de scripts/datos_lab/comparador_serie.json (laboratorio/comparador) y dinero real de
# wiqon-lab/resultados/bot_real.json. Los textos citan solo cifras de esos dos archivos y de robustez.
CARRERA = {
    "es": dict(
        h2="Cuatro estrategias salieron con US$\u00a010.000. Mirá dónde terminó cada una.",
        sub="Mismo día de salida, mismos precios de Binance, misma comisión. Movete por el gráfico para ver cualquier fecha.",
        nombres=dict(tendencia="Filtro de tendencia", hold="Comprar y mantener BTC", dca_bot="Bot DCA típico", grid="Grid bot típico"),
        caida="peor caída", fecha="Fecha", aria="Evolución de US$ 10.000 en cuatro estrategias entre 2018 y 2026, escala logarítmica",
        nota="Simulación con datos pasados de un solo activo (BTC), con 0,1 % de comisión por orden y sin intereses sobre los USDT. No garantiza ganancias futuras. "
             "En otra prueba, con intereses y otra fecha de salida, el mismo filtro dio 56,6 % anual; acá da 42,7 %.",
        ver="Ver la comparación completa", ver_h="laboratorio/comparador/",
        hechos=[("Con dinero real perdió 9,84 %", "Es el único ciclo cerrado del bot (26/09 al 05/11/2026). La simulación daba −10,06 %: el bot hizo lo que el método decía, también en la pérdida.", "Ver la operación", "laboratorio/robustez/"),
                ("Antes descartamos 84 variantes", "Eran 22 familias de ideas para un bot de corto plazo. Las que tuvieron miles de operaciones perdieron todas.", "Ver los experimentos", "laboratorio/"),
                ("Todavía no la damos por probada", "Son 56 operaciones en casi 9 años, y desde 2025 la ventaja frente al azar no es concluyente. Lo publicamos igual.", "Ver las pruebas", "laboratorio/robustez/")]),
    "pt": dict(
        h2="Quatro estratégias saíram com US$\u00a010.000. Veja onde cada uma terminou.",
        sub="Mesmo dia de saída, mesmos preços da Binance, mesma comissão. Mova-se pelo gráfico para ver qualquer data.",
        nombres=dict(tendencia="Filtro de tendência", hold="Comprar e segurar BTC", dca_bot="Robô DCA típico", grid="Robô de grid típico"),
        caida="pior queda", fecha="Data", aria="Evolução de US$ 10.000 em quatro estratégias entre 2018 e 2026, escala logarítmica",
        nota="Simulação com dados passados de um só ativo (BTC), com 0,1 % de comissão por ordem e sem juros sobre os USDT. Não garante ganhos futuros. "
             "Em outro teste, com juros e outra data de saída, o mesmo filtro deu 56,6 % ao ano; aqui dá 42,7 %.",
        ver="Ver a comparação completa", ver_h="laboratorio/comparador/",
        hechos=[("Com dinheiro real perdeu 9,84 %", "É o único ciclo fechado do robô (26/09 a 05/11/2026). A simulação dava −10,06 %: o robô fez o que o método dizia, também na perda.", "Ver a operação", "laboratorio/robustez/"),
                ("Antes descartamos 84 variantes", "Eram 22 famílias de ideias para um robô de curto prazo. As que tiveram milhares de operações perderam todas.", "Ver os experimentos", "laboratorio/"),
                ("Ainda não a damos por provada", "São 56 operações em quase 9 anos, e desde 2025 a vantagem sobre o acaso não é conclusiva. Publicamos mesmo assim.", "Ver os testes", "laboratorio/robustez/")]),
    "en": dict(
        h2="Four strategies started with US$\u00a010,000. See where each one ended.",
        sub="Same starting day, same Binance prices, same fee. Move across the chart to see any date.",
        nombres=dict(tendencia="Trend filter", hold="Buy and hold BTC", dca_bot="Typical DCA bot", grid="Typical grid bot"),
        caida="worst drop", fecha="Date", aria="Growth of US$ 10,000 in four strategies from 2018 to 2026, log scale",
        nota="Simulation on past data for a single asset (BTC), with a 0.1% fee per order and no interest on USDT. It does not guarantee future gains. "
             "In another test, with interest and a different start date, the same filter returned 56.6% a year; here it returns 42.7%.",
        ver="See the full comparison", ver_h="lab/compare/",
        hechos=[("With real money it lost 9.84%", "That is the bot's only closed cycle (26 Sep to 5 Nov 2026). The simulation gave −10.06%: the bot did what the method said, losses included.", "See the trade", "lab/robustness/"),
                ("We discarded 84 variants first", "They were 22 families of ideas for a short-term bot. Every one with thousands of trades lost money.", "See the experiments", "lab/"),
                ("We do not call it proven yet", "It is 56 trades in almost 9 years, and since 2025 the edge over chance is not conclusive. We publish that too.", "See the tests", "lab/robustness/")]),
}
CARRERA_ORDEN = ("tendencia", "hold", "dca_bot", "grid")


def prueba_lab(lang):
    """Gráfico de la carrera: SVG armado en el build (se ve sin JS); assets/carrera.js agrega el recorrido por fecha."""
    t = CARRERA[lang]
    lab = Path(__file__).resolve().parent / "datos_lab"
    serie = json.loads((lab / "comparador_serie.json").read_text(encoding="utf-8"))
    met = json.loads((lab / "comparador.json").read_text(encoding="utf-8"))["estrategias"]
    fechas = serie["fechas"]
    datos = {k: [round(v * 100) for v in serie["base100"][k]] for k in CARRERA_ORDEN}   # base 100 -> US$ 10.000
    lo, hi = math.log10(1000), math.log10(max(max(v) for v in datos.values()) * 1.25)
    y = lambda v: round((1 - (math.log10(max(v, 1000)) - lo) / (hi - lo)) * 100, 2)
    n = len(fechas) - 1
    sep = "," if lang == "en" else "."
    dinero = lambda v: "US$ " + f"{v:,}".replace(",", sep)
    dec = lambda v: f"{v:.1f}".replace(".", "." if lang == "en" else ",")
    lineas = "".join(f'<polyline class="ca-l ca-{k}" vector-effect="non-scaling-stroke" points="{" ".join(f"{i / n * 1000:.1f},{y(v) * 4:.1f}" for i, v in enumerate(datos[k]))}"/>'
                     for k in reversed(CARRERA_ORDEN))
    marcas = "".join(f'<span class="ca-y" style="top:{y(v)}%"><b>{dinero(v)[4:]}</b></span>' for v in (1000, 10000, 100000))
    anios = "".join(f'<span class="ca-x" style="left:{next(i for i, f in enumerate(fechas) if f.startswith(str(a))) / n * 100:.2f}%">{a}</span>' for a in range(2018, 2027, 2))
    filas = "".join(f'<li class="ca-{k}"><i aria-hidden="true"></i><span>{t["nombres"][k]}</span><b data-k="{k}">{dinero(datos[k][-1])}</b>'
                    f'<small>{t["caida"]} −{dec(abs(met[k]["metricas"]["completo"]["max_drawdown_pct"]))} %</small></li>' for k in CARRERA_ORDEN)
    if lang == "en":
        filas = filas.replace(" %</small>", "%</small>")
    hechos = "".join(f'<li><h3>{h}</h3><p>{p}</p><a href="{u}">{a}</a></li>' for h, p, a, u in t["hechos"])
    f0 = fechas[-1] if lang == "en" else "/".join(reversed(fechas[-1].split("-")))
    crudo = json.dumps({"f": fechas, "s": datos, "min": lo, "max": hi}, separators=(",", ":"))
    return (f'<section class="s carrera" id="evidencia" aria-labelledby="ca-t"><div class="c"><h2 class="t" id="ca-t">{t["h2"]}</h2><p class="ca-sub">{t["sub"]}</p>'
            f'<div class="ca-cuerpo"><div class="ca-graf" id="carrera"><div class="ca-lienzo">{marcas}<svg viewBox="0 0 1000 400" preserveAspectRatio="none" role="img" aria-label="{t["aria"]}">{lineas}</svg>'
            f'<div class="ca-cursor" hidden></div><input class="ca-rango" type="range" min="0" max="{n}" value="{n}" aria-label="{t["fecha"]}" aria-valuetext="{f0}"></div><div class="ca-ejex">{anios}</div></div>'
            f'<div class="ca-lado"><p class="ca-fecha" id="ca-fecha">{f0}</p><ul class="ca-filas">{filas}</ul></div></div>'
            f'<p class="ca-nota">{t["nota"]} <a href="{t["ver_h"]}">{t["ver"]}</a></p><ul class="ca-hechos">{hechos}</ul></div>'
            f'<script type="application/json" id="carrera-datos">{crudo}</script></section>')


def que_hacemos(lang, r=""):
    titulo, bajada, ver, items = QUE_HACEMOS[lang]
    suf = "" if lang == "es" else f"_{lang}"
    tarjetas = []
    for k, nombre, resuelve, precio, href, nv in items:
        afuera = ""
        if href == "wa":
            href, afuera = WA_SERV[lang], ' target="_blank" rel="noopener"'
        tarjetas.append(
            f'<li><a class="qh-t" href="{href}"{afuera} style="--ac:{ACENTOS[k]}">{f"<span class=nv>{nv}</span>" if nv else ""}'
            f'<span class="qh-c"><img src="{r}assets/distintivos/{k}{suf}.svg" width="60" height="60" alt="" loading="lazy" decoding="async"><h3>{nombre}</h3></span>'
            f'<p>{resuelve}</p><span class="qh-pr">{precio}</span><span class="qh-v">{ver} <i aria-hidden="true">→</i></span></a></li>')
    return (f'{QH_CSS}<section class="s qh" id="servicios" aria-labelledby="qh-t"><div class="c">'
            f'<div class="cab"><div><h2 class="t" id="qh-t">{titulo}</h2></div><p class="der">{bajada}</p></div>'
            f'<ul class="qh-g">{"".join(tarjetas)}</ul></div></section>')


def serv(icono, texto, chip, cls):
    return f'<li>{ic(icono)}<span>{texto}</span><span class="chip-e {cls}">{chip}</span></li>'


def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)


def historia(etq, titulo, texto, firma, lang=""):
    l = f' lang="{lang}"' if lang else ""
    return f'<article class="ap"><span class="etq">{etq}</span><h3{l}>{titulo}</h3><p>{texto}</p><p class="firma">{firma}</p></article>'


FUENTES_PIE = "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in [
    ("Banco Central del Paraguay", "https://www.bcp.gov.py/webapps/web/cotizacion/monedas"),
    ("Banco Central do Brasil", "https://www.bcb.gov.br/estabilidadefinanceira/historicocotacoes"),
    ("BCRA · TRM Colombia", "https://www.bcra.gob.ar/PublicacionesEstadisticas/Tipos_de_cambios.asp"),
    ("DNIT · CVM", "https://www.dnit.gov.py/"), ("Binance (datos públicos)", "https://data-api.binance.vision")])


def herr(af_txt, ref_txt):
    return (f'<a href="{TV}" target="_blank" rel="sponsored noopener">TradingView<span class="af">{af_txt}</span></a>'
            f'<a href="{BINANCE}" target="_blank" rel="sponsored noopener">Binance<span class="af">{ref_txt}</span></a>'
            '<a href="https://www.metatrader5.com/" target="_blank" rel="noopener">MetaTrader 5</a>'
            f'<a href="{LAB}" target="_blank" rel="noopener">WIQON Lab (GitHub)</a>')


ICONOS_REDES = json.loads((Path(__file__).parent / "iconos_redes.json").read_text(encoding="utf-8"))   # Simple Icons (CC0)


def icono_red(nombre):
    d = ICONOS_REDES.get(nombre.lower())
    return f'<svg class="ic-red" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>' if d else ""


def redes(lista):
    """Redes con ícono y nombre (sección «Quiénes somos»)."""
    return "".join(f'<a class="red red-{n.lower()}" href="{u}" target="_blank" rel="noopener" aria-label="{n}">{icono_red(n)}<span aria-hidden="true">{n}</span></a>' for n, u in lista)


def redes_pie(lista):
    """Solo íconos (pie de página); el nombre queda para lectores de pantalla y al pasar el mouse."""
    return "".join(f'<a class="red red-{n.lower()}" href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{icono_red(n)}</a>' for n, u in lista)


# ============================================ ESPAÑOL ============================================
ES = dict(ICONOS,
    ingresar="Ingresar", crear_cuenta="Crear cuenta gratis", salir="Salir", ver_mercados="Ver mercados", cerrar="Cerrar",
    bl_lab_t="Resultados completos y estrategia en vivo", bl_lab="Con tu cuenta gratis ves la tabla de experimentos y nuestra regla operando en vivo.",
    bl_radar_t="Radar completo y tipo de cambio oficial", bl_radar="Todas las noticias con filtros por país, período y tema, cada 30 minutos, y las cotizaciones del BCP, BCB, BCRA y TRM.",
    bl_eco_t="Mapa de inflación y calendario económico", bl_eco="La inflación de cada país (datos del FMI) y los próximos indicadores, con tu cuenta gratis.",
    reg_vol="Cuenta gratuita", reg_h2="Creá tu cuenta y <span>mirá todo el laboratorio</span>",
    reg_p="Solo tu email: te enviamos un enlace para entrar, sin contraseñas. Gratis y sin compromiso.",
    reg_informes='<img src="{{r}}assets/informes/20-ideas-probadas.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><img src="{{r}}assets/informes/informe-swaps.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><img src="{{r}}assets/informes/guia-dnit-47-2026.webp" width="640" height="400" alt="" loading="lazy" decoding="async">',
    reg_lista="<li>Resultados completos del laboratorio y la estrategia en vivo</li><li>Radar de noticias de la región, cada 30 minutos</li><li>Tipo de cambio oficial (BCP, BCB, BCRA, TRM)</li><li>Mapa de inflación mundial y calendario económico</li><li>3 informes en PDF: 20+ ideas probadas, costo de los swaps y guía DNIT 47/2026</li><li>Alertas de precio por email y monedas favoritas</li>",
    acc_t="Entrá a WIQON", acc_p="Escribí tu email y te mandamos un enlace para entrar. No usamos contraseñas.", acc_ph="tu@email.com",
    acc_priv='Acepto la <a href="privacidad/" target="_blank">política de privacidad</a>.', acc_nov="Quiero recibir novedades de WIQON (opcional, me puedo dar de baja cuando quiera).",
    acc_btn="Enviar enlace de acceso", acc_pie="Si ya tenés cuenta, el mismo enlace te hace entrar.", priv_url="privacidad/", priv_txt="Política de privacidad", cont_url="contacto/", cont_txt="Formulario de contacto", colab_url="colaboraciones/", colab_txt="Colaboraciones con marcas", term_url="terminos/", term_txt="Términos y condiciones", dev_url="devoluciones/", dev_txt="Entregas y devoluciones",
    pie_redes_t="Redes.", pie_redes=redes_pie([("Facebook", "https://www.facebook.com/wiqonlab/"), ("Instagram", "https://www.instagram.com/wiqonlab/"), ("YouTube", "https://www.youtube.com/@wiqonlab"), ("Telegram", "https://t.me/wiqonlab"), ("TikTok", "https://www.tiktok.com/@wiqonlab"), ("X", "https://x.com/wiqonlab"), ("Discord", "https://discord.gg/8GDqe8H7R7"), ("GitHub", LAB)]),
    pie_tit_t="Titular.", pie_tit="persona física, nombre comercial WIQON, Paraguay.",
    desc_vol="Descargas", desc_h2="Informes del laboratorio", desc_p="Material en PDF para leer con calma, con fuentes y fechas. Exclusivo para cuentas registradas.", desc_btn="Descargar PDF", descargas='<a class="pilar" href="{{r}}descargas/wiqon-shield-demo.zip" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/wiqon-shield-demo.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><h3 style="font-size:1.05rem">WIQON Shield · demo gratis</h3></div><p class="que">El EA completo para MetaTrader 5 + manual. Uso libre en cuentas demo; en cuentas reales pide licencia.</p><span class="enl">Descargar demo (.zip) ↓</span></a><a class="pilar" href="{{r}}descargas/20-ideas-probadas.pdf" target="_blank" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/20-ideas-probadas.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg></span><h3 style="font-size:1.05rem">20+ ideas probadas: cuál sobrevivió</h3></div><p class="que">22 familias de estrategias, 84 variantes y la única regla que pasó todas las pruebas.</p><span class="enl">{{desc_btn}} ↓</span></a><a class="pilar" href="{{r}}descargas/informe-swaps.pdf" target="_blank" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/informe-swaps.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg></span><h3 style="font-size:1.05rem">El costo invisible de un robot de CFD</h3></div><p class="que">Cuánto se llevaron los swaps de un broker real en 4 años, y qué revisar antes de usar un EA.</p><span class="enl">{{desc_btn}} ↓</span></a><a class="pilar" href="{{r}}descargas/guia-dnit-47-2026.pdf" target="_blank" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/guia-dnit-47-2026.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg></span><h3 style="font-size:1.05rem">Guía RG DNIT 47/2026</h3></div><p class="que">Quién tiene que declarar criptoactivos en Paraguay, desde qué monto, y un checklist para prepararte.</p><span class="enl">{{desc_btn}} ↓</span></a>',
    tema_aria="Cambiar entre tema oscuro y claro", tab_cripto="Criptomonedas", tab_acciones="Acciones EE. UU.", tab_b3="Brasil B3", tab_futuros="Futuros", tab_economia="Economía",
    nota_acciones="Las acciones con más movimiento del día en EE. UU.", nota_b3="Ibovespa, acciones y minicontratos de la B3.",
    nota_futuros="Minicontratos de la B3 y, como referencia global, índices y materias primas (incluida la soja) en CFD.", nota_forex="Monedas de la región frente al dólar y los pares principales.",
    nota_cal="Calendario económico: próximos datos e indicadores por país.", nota_tv="Datos de TradingView; algunos mercados se muestran con demora según la bolsa.",
    mapa_t="Inflación en el mundo", mapa_p="Variación anual de los precios al consumidor por país. Pasá el cursor (o tocá) un país.",
    sello_sub="Market Flow Intelligence", at_a="Resultados abiertos", at_b="EA para MetaTrader 5", at_c="Bots, auditorías, paneles",
    en_vivo="EN VIVO", en_vivo_btn="En vivo", ley_vivo="Velas de 1 minuto, en vivo",
    mv_vol="Mercado en vivo", mv_h2="Así se mueve el mercado <span>ahora</span>",
    mv_p="Cripto en tiempo real, acciones de EE. UU. y de la B3, futuros, forex y economía: elegí una pestaña. El gráfico interactivo lo podés usar vos.",
    mv_activo="Activo", mv_precio="Precio", mv_tend="Últimas 24 h", mv_fuente="Precios de Binance en tiempo real. No son recomendaciones.",
    nuevo="Nuevo", favs_t="Mis favoritos y alertas", favs_p="Guardá tus monedas y recibí un email cuando el precio llegue a tu valor.",
    tv_t="Gráfico interactivo", tv_nota="Gráfico de", tv_af="enlace de afiliado", tv_link=TV, tv_locale="es",
    lang="es", r="", inicio="./", url="https://wiqonlab.com/", og_locale="es_LA", prioridad="PY", canal="wiqonlab",
    titulo="WIQON — Probamos estrategias con datos reales",
    descripcion="Laboratorio de trading de Paraguay y Brasil: probamos estrategias con costos reales, publicamos los resultados y construimos herramientas, como WIQON Shield.",
    saltar="Saltar a los productos", nav_aria="Secciones", idioma_aria="Idioma",
    n_prod="Productos", n_lab="Laboratorio", n_datos="Datos", n_serv="Servicios", n_noticias="Noticias",
    es_on='class="on"', br_on="", en_on="", r_1a="1A", cta_nav="Probar Shield gratis", cta_nav_href="shield/",
    kicker="Paraguay · Brasil · Mercados",
    h1a="Probamos estrategias con datos reales.", h1b="Construimos herramientas con lo que sobrevive.",
    au_href="auditoria-bots/", au_txt="Auditoría de bots",
    df_vol="Dólares digitales", df_h2="Dónde están tus <span>dólares digitales</span>",
    df_p="Cuántas stablecoins circulan, quién paga por guardarlas y en qué redes se mueve el dinero. Datos públicos de DefiLlama, cada 30 minutos. Es información, no una recomendación.",
    df_total_t="Stablecoins en dólares en circulación", df_total_n="Últimos 180 días, en miles de millones de dólares.", df_monedas_t="Las más usadas",
    bl_defi_t="Rendimientos de stablecoins y dinero por red", bl_defi="Con tu cuenta gratis ves quién paga por tus dólares digitales, cuánto hay depositado y en qué redes.",
    df_rend_t="Quién paga por tus dólares digitales", df_c_prot="Protocolo", df_c_mon="Moneda", df_c_red="Red", df_c_apy="Rendimiento anual", df_c_tvl="Depositado",
    df_riesgo="Ordenados por dinero depositado, no por rendimiento. Más rendimiento suele significar más riesgo: los protocolos DeFi pueden fallar o ser hackeados y ningún banco central los garantiza. Algunos fondos son solo para inversores calificados, y el rendimiento cambia todos los días.",
    df_cad_t="Dónde está el dinero de DeFi", df_fuente="Fuente: DefiLlama.",
    rio_precio="Precio de BTC ahora", rio_ritmo="Operaciones en el último minuto", rio_compras="Compras", rio_ventas="Ventas", rr_txt="frente a la media de 100 días",
    rio_leyenda="Cada triángulo es una operación real de Bitcoin en Binance, ahora mismo: ▲ cian si alguien compró, ▼ azul si vendió; más grande, más dinero. Recorren los últimos 3 minutos.",
    sub="Investigamos mercados, medimos costos y validamos ideas antes de convertirlas en software, datos o servicios. Si una idea no sobrevive, también lo publicamos.",
    cta1="Explorar WIQON", cta2="Ver laboratorio",
    panel_aria="Bitcoin y el estado de nuestra regla de tendencia", graf_aria="Velas diarias de Bitcoin con su media de 100 días",
    rango_aria="Período del gráfico", ley_velas="Velas diarias cerradas", ley_media="Media 100 días",
    h_cierre="Cierre diario", h_dist="Distancia a la media 100", h_desde="En este estado desde",
    regla_t="Nuestra regla", regla_p="Estar en BTC solo si el cierre diario está sobre la media de 100 días. Si cae debajo, a USDT. La operamos con capital real.",
    regla_link="Ver metodología",
    prueba_aria="Cómo trabajamos", p1="Datos reales", p1s="Precios públicos, años de historia",
    p2="Costos incluidos", p2s="Comisiones, slippage y swaps", p3="Fuera de muestra", p3s="Validamos en períodos no vistos",
    p4="Código abierto", p4s="Cualquiera puede repetirlo",
    foto_alt="Puente de la Amistad entre Ciudad del Este y Foz do Iguaçu", ciudades="Asunción · Ciudad del Este · Foz do Iguaçu",
    prod_vol="Lo que construimos", prod_h2="Qué <span>ofrecemos</span>",
    prod_p="Investigación abierta, un producto para gestionar el riesgo y servicios técnicos. Todo sale del mismo proceso de pruebas.",
    problema="Para qué sirve:",
    a_t="Laboratorio de estrategias", a_chip="Abierto",
    img_idi="es",
    img_a="Captura real de WIQON Estudio: el filtro de tendencia contra comprar y mantener, 2018–2026, con costos.",
    img_a_alt="Gráfico del backtest: el filtro de tendencia termina en x39,8 y comprar y mantener en x13,5; ganancia anual 56,6 % contra 37,3 % y caída máxima −34,7 % contra −76,6 %.",
    img_b="Captura real: WIQON Shield funcionando en MetaTrader 5, cuenta demo, gráfico diario de BTC.",
    img_b_alt="MetaTrader 5 con el gráfico diario de BTC/USD y el panel de WIQON Shield: cuenta demo, media de 100 días, señal comprado.",
    img_c="Captura real de nuestra terminal: precio de BTC en vivo y estado de la regla, con datos públicos de Binance.",
    img_c_alt="Panel de la terminal WIQON con el precio de BTC en vivo, el gráfico de 24 horas y el estado del filtro de tendencia: en BTC.",
    a_que="Probamos ideas de trading populares con años de datos, costos reales y validación fuera de muestra, y publicamos el resultado.",
    a_prob="saber si una estrategia tiene ventaja antes de arriesgar dinero en ella.",
    a_evid=('<div class="comp"><div><span class="lbl">Probadas</span><div class="num">20+</div></div><div><span class="lbl">Sobrevivió</span><div class="num">1</div></div></div>'
            '<div style="margin-top:12px"><span class="lbl"><span class="tipo hist">HISTÓRICO</span> Filtro de tendencia BTC · 2018-2026, con costos</span>'
            '<div class="comp" style="margin-top:6px"><div><span class="lbl">Regla</span><div class="num" style="font-size:1.15rem">56,6%<small>anual</small></div><div class="barra-c"><i style="width:100%;background:var(--cian)"></i></div></div>'
            '<div><span class="lbl">Mantener</span><div class="num" style="font-size:1.15rem">37,3%<small>anual</small></div><div class="barra-c"><i style="width:66%;background:var(--gris2)"></i></div></div></div></div>'
            '<div class="tags"><span>Costos incluidos</span><span>Fuera de muestra</span><span>Histórico + real</span></div>'),
    a_cta="Ver resultados", a_lim="Un solo activo (BTC) y un solo período: de 20+ ideas probadas, sobrevivió 1. Resultados pasados no garantizan los futuros.",
    b_chip="Expert Advisor · disponible", b_chip_cls="ok",
    b_que="Gestión de riesgo automática para MetaTrader 5: mantiene la posición en BTC mientras la tendencia sigue y la cierra cuando se rompe.",
    b_prob="no quedarse comprado durante una caída larga, con una regla clara y sin decisiones impulsivas.",
    b_evid=('<div class="t5"><span>MT5 · BTCUSD · D1</span><span>WIQON Shield</span></div>'
            '<ul><li>Regla: cierre &gt; media 100</li><li>Decide con vela cerrada</li><li>Solo comprado, sin apalancamiento propio</li><li>Panel de estado en el gráfico</li></ul>'
            '<div class="comp" style="margin-top:12px;font-family:var(--sans)"><div><span class="lbl">Caída máx. Shield</span><div class="num" style="font-size:1.15rem">39%</div><div class="barra-c"><i style="width:58%;background:var(--sube)"></i></div></div>'
            '<div><span class="lbl">Caída máx. mantener</span><div class="num" style="font-size:1.15rem">67%</div><div class="barra-c"><i style="width:100%;background:var(--baja)"></i></div></div></div>'
            '<p class="limite" style="margin-top:8px;font-family:var(--sans)">Prueba con costos reales de un broker, 2022-2026: 33 operaciones, solo 21 % ganadoras. Los swaps redujeron un tercio de la ventaja.</p>'),
    b_href="shield/", b_cta="Demo gratis y planes", b_lim="No garantiza ganancias.",
    c_t="Datos y automatización", c_chip="Servicios",
    c_que="Bots, auditorías y paneles hechos con la misma metodología del laboratorio.",
    c_prob="automatizar y medir tu operativa sin depender de promesas.",
    prueba_sec=prueba_lab("es"), servicios_sec=que_hacemos("es", ""), escaneo_href="escaneo/", franja_aria="Mercado cripto en vivo: precio y variación en 24 horas", cta_escaneo="¿Tenés un sitio? Escanealo gratis", cta_serv="Ver servicios", cta_lab="Ver el laboratorio", cta_mercado="Mercado en vivo",
    c_lista="".join([serv("lupa", '<a href="auditoria-bots/">Auditoría de estrategias y bots</a>', "Disponible", "ok"), serv("bot", "Bots para Binance", "Disponible", "ok"),
                     serv("panel", "Dashboards y capacitación", "Disponible", "ok"), serv("codigo", '<a href="laboratorio/vale-agm/">Tokenización de vales y garantías para comercios</a>', "Disponible", "ok"),
                     serv("muestra", '<a href="colaboraciones/">Colaboraciones con marcas (pruebas reales)</a>', "Disponible", "ok"),
                     serv("escudo", '<a href="ciberseguridad/">WIQON Ciberseguridad: revisión de seguridad de sitios web</a>', "Nuevo", "ok"),
                     serv("api", "API de datos del laboratorio", "Próximamente", "pronto")]),
    c_href=f"{WA}?text=Hola%20WIQON%2C%20quiero%20consultar%20por%20un%20servicio.", c_cta="Hablemos",
    met_vol="Metodología", met_h2="Cómo decidimos qué <span>sobrevive</span>",
    met_p="No es suerte, es un proceso. Cada idea pasa por los mismos filtros antes de convertirse en una herramienta o un dato.",
    pasos=pasos([("Hipótesis", "Tomamos una idea concreta de mercado."), ("Reglas exactas", "Entradas, salidas y tamaño, sin ambigüedad."),
                 ("Backtest con costos", "Años de datos, comisiones, slippage y swaps."), ("Fuera de muestra", "La validamos con datos que no usamos para crearla: otros períodos y un broker real con sus costos."),
                 ("Real, si sobrevive", "Recién ahí se convierte en producto o servicio.")], "es"),
    principios="".join(f"<span><b>{a}</b> · {b}</span>" for a, b in [("Fuentes primero", "cada dato con origen y fecha"), ("Costos reales", "sin resultados maquillados"),
                 ("Lo malo también se publica", "la mayoría no funciona"), ("Noticias no son señales", "informamos, no recomendamos"), ("Código abierto", "podés repetirlo")]),
    tabla_cap="Resultados publicados del laboratorio", lx_hip="Hipótesis", lx_tipo="Tipo", lx_res="Resultado", lx_ver="Veredicto",
    experimentos="".join([
        exp("Filtro de tendencia en BTC", "hist", "HISTÓRICO", "56,6% anual vs 37,3% de mantener; caída 34,7% vs 76,6% (2018-2026)", "Sobrevive", "si", f"{LAB}#3-lo-que-sobrevivió-filtro-de-tendencia-en-btc"),
        exp("La misma regla en MT5 (CFD)", "hist", "HISTÓRICO", "x2,02 vs x1,96; caída 39% vs 67%. Swaps: un tercio de la ventaja", "Con reservas", "ojo", f"{LAB}/tree/main/resultados/mt5"),
        exp("Grid bot de spot (64 variantes)", "hist", "HISTÓRICO", "Mediana −9% anual vs +23% de mantener; el panel mostraba +237% de “ganancia del grid” con la cuenta en −56%", "No", "no", "laboratorio/grid-bots/"),
        exp("DCA bot con órdenes de seguridad (36 variantes)", "hist", "HISTÓRICO", "Mediana +19% anual vs +23% de mantener, con caída de −80%; deals atrapados hasta 2,8 años y un panel que nunca muestra pérdida", "No", "no", "laboratorio/dca-bot/"),
        exp("Day trade EMA21 Bounce", "hist", "HISTÓRICO", "+0,71% en 3 años vs +9,3% en Earn", "No", "no", f"{LAB}#1-una-estrategia-validada-que-era-ruido"),
        exp("Rotación de altcoins", "hist", "HISTÓRICO", "33,7% anual con monedas de hoy; 1,0% con las de 2021", "No (sesgo)", "no", f"{LAB}#2-el-sesgo-de-supervivencia-infla-todo"),
        exp("Arbitraje entre 6 exchanges", "med", "MEDICIÓN", "69 oportunidades en 24 h; casi ninguna real", "No", "no", f"{LAB}#4-arbitraje-medido-no-supuesto"),
        exp("Funding carry", "hist", "HISTÓRICO", "7-10% anual, casi todo de 2021; 2-3% en 2025-26", "No", "no", f"{LAB}#5-arbitraje-de-funding-cash-and-carry"),
    ]),
    lab_ley="HISTÓRICO: simulado con datos pasados · MEDICIÓN: observado en vivo, sin operar · REAL: operado con dinero.",
    vivo_aria="Estrategia en vivo", vivo_nombre="Filtro de tendencia en BTC", cargando="Cargando…",
    d_cierre="Cierre", d_media="Media 100", d_dist="Distancia",
    vivo_nota="Se recalcula una vez por día, después del cierre de la vela diaria (21:00 de Paraguay); el servidor automático puede demorarlo unas horas. La hora real está arriba. No es una recomendación.",
    snap_vol="Mercado en contexto", snap_h2="La región también importa",
    snap_p="Datos de Paraguay y Brasil de fuentes oficiales, con su fecha. Sin señales, sin promesas.",
    snap_mas="Ver todas las cotizaciones oficiales", tc_moneda="Moneda", tc_valor="Valor", tc_fuente="Institución", tc_fecha="Fecha",
    cambio_nota="Son referencias oficiales (BCP, BCB, BCRA, TRM). Bancos y casas de cambio aplican su propio precio de compra y venta.",
    radar_vol="News Radar", radar_h2="Contexto de mercado",
    radar_p="Negocios, fintech y cripto de la región, con la fuente original. Primero Paraguay, después Brasil e Hispanoamérica.",
    filtros_aria="Filtros del radar", f_region="País", f_todas="Todos", f_la="Hispanoamérica", f_periodo="Período", f_3d="3 días", f_7d="7 días",
    f_idioma="Idioma", f_todos="Todos", f_cat="Tema", opciones_cat=opciones("Todos", CAT_ES),
    radar_nota="Noticias no son señales. Las notas brasileñas conservan su título en portugués.", ver_mas="Ver más", ver_completo="Ver radar completo",
    historias="".join([
        historia("En Paraguay", "Cripto en la declaración jurada: lo que pide la DNIT",
                 "La RG DNIT N.º 47/2026 obliga a informar operaciones con criptoactivos a quienes superen US$ 5.000 al año y a las plataformas que operan en el país.",
                 f'Equipo WIQON · 07/10/2026 · <a href="{DNIT_RG47}" target="_blank" rel="noopener">fuente oficial</a>'),
        historia("Brasil em foco", "Novas regras do BC para prestadoras de ativos virtuais já valem",
                 "Las resoluciones BCB 519, 520 y 521 rigen desde el 1/10/2026; el envío de datos de supervisión empieza el 1/1/2027.",
                 f'Equipo WIQON · 07/10/2026 · <a href="{BCB_RES.format(n=520)}" target="_blank" rel="noopener">fuente oficial</a>', "pt-BR"),
        historia("Por qué importa", "El costo invisible de un robot de CFD",
                 "Nuestro EA ganó US$ 14.475 por precio y pagó US$ 4.241 en swaps con un broker real. Casi un tercio se fue en financiación.",
                 f'Laboratorio WIQON · <a href="{LAB}/tree/main/resultados/mt5" target="_blank" rel="noopener">informe</a>'),
    ]),
    nos_vol="Quiénes somos", cita="Publicamos lo que encontramos, <span>también cuando el resultado es malo.</span>",
    nos_texto=("<p>WIQON nace en la frontera entre Paraguay y Brasil, donde el guaraní, el real y el dólar conviven todos los días. Lo probamos, lo medimos y, si no sobrevive, lo publicamos igual.</p>"
               "<p>No vendemos señales ni administramos dinero de terceros.</p>"),
    fundador_rol="Fundador e investigador",
    redes=redes([("YouTube", "https://www.youtube.com/@wiqonlab"), ("Instagram", "https://www.instagram.com/wiqonlab/"), ("TikTok", "https://www.tiktok.com/@wiqonlab"),
                 ("X", "https://x.com/wiqonlab"), ("Telegram", "https://t.me/wiqonlab"), ("WhatsApp", f"{WA}?text=Hola%20WIQON"),
                 ("Discord", "https://discord.gg/8GDqe8H7R7"), ("LinkedIn", "https://www.linkedin.com/company/wiqonlab"), ("Facebook", "https://www.facebook.com/wiqonlab/")]),
    faq=faq([("¿Venden señales o manejan dinero de terceros?", "No. Publicamos investigación y ofrecemos software y servicios técnicos."),
             ("¿WIQON Shield garantiza ganancias?", "No. Busca limitar las caídas grandes; en mercados que solo suben rinde menos que mantener."),
             ("¿De dónde salen los datos?", "Precios públicos de Binance, cotizaciones del BCP, BCB, BCRA y TRM, y RSS públicos de medios e instituciones.")]),
    vid_vol="El laboratorio en video", vid_sub="Suscribirme al canal",
    foto2_alt="Centro de Ciudad del Este", foto2_cap="Ciudad del Este, Alto Paraná.", foto2_cred=credito("cde", "Foto"), foto1_cred=credito("puente2", "Puente de la Amistad"),
    pie_desc="Laboratorio de trading y datos de mercado, desde la frontera Paraguay–Brasil.", pie_fuentes="Fuentes de datos", pie_her="Herramientas que usamos",
    pie_her_links=herr("afiliado", "referido"), pie_cont="Contacto", pie_fuentes_links=FUENTES_PIE, wa_hola=f"{WA}?text=Hola%20WIQON", lab=LAB,
    pie_act_t="Actualización.", pie_act="Noticias: cada 30 minutos. Tipo de cambio oficial: cada hora (cada institución publica en su horario). Estrategia: una vez por día, después del cierre de la vela diaria (puede demorarse unas horas). Precio de BTC: al abrir la página.",
    pie_met_t="Metodología.", pie_met="Resultados con costos y código en GitHub. El radar usa solo RSS públicos: título, fuente, fecha y enlace, nunca el texto de los artículos.",
    pie_priv_t="Privacidad.", pie_priv="Sin cookies. Medimos visitas con Cloudflare Web Analytics, que no usa cookies ni identifica personas. Los videos de YouTube se cargan solo al tocar reproducir. El gráfico interactivo lo provee TradingView y se carga al llegar a esa sección. Las tipografías vienen de Google Fonts.",
    pie_riesgo_t="Aviso de riesgo.", pie_riesgo="Contenido informativo y educativo; no es asesoría financiera. Operar implica riesgo de pérdida y los resultados pasados no garantizan los futuros. Los enlaces marcados como afiliado o referido nos dan una comisión sin costo extra para vos.",
)

# ============================================ PORTUGUÊS ============================================
BR = dict(ICONOS,
    ingresar="Entrar", crear_cuenta="Criar conta grátis", salir="Sair", ver_mercados="Ver mercados", cerrar="Fechar",
    bl_lab_t="Resultados completos e estratégia ao vivo", bl_lab="Com a sua conta grátis você vê a tabela de experimentos e a nossa regra operando ao vivo.",
    bl_radar_t="Radar completo e câmbio oficial", bl_radar="Todas as notícias com filtros por país, período e tema, a cada 30 minutos, e as cotações do BCB, BCP, BCRA e TRM.",
    bl_eco_t="Mapa da inflação e calendário econômico", bl_eco="A inflação de cada país (dados do FMI) e os próximos indicadores, com a sua conta grátis.",
    reg_vol="Conta gratuita", reg_h2="Crie a sua conta e <span>veja todo o laboratório</span>",
    reg_p="Só o seu e-mail: enviamos um link para entrar, sem senha. Grátis e sem compromisso.",
    reg_informes='<img src="{{r}}assets/informes/20-ideias-testadas.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><img src="{{r}}assets/informes/relatorio-swaps.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><img src="{{r}}assets/informes/guia-bcb-519-520-521.webp" width="640" height="400" alt="" loading="lazy" decoding="async">',
    reg_lista="<li>Resultados completos do laboratório e a estratégia ao vivo</li><li>Radar de notícias da região, a cada 30 minutos</li><li>Câmbio oficial (BCB, BCP, BCRA, TRM)</li><li>Mapa da inflação mundial e calendário econômico</li><li>3 relatórios em PDF: 20+ ideias testadas, custo dos swaps e guia BCB 519-521</li><li>Alertas de preço por e-mail e moedas favoritas</li>",
    acc_t="Entre na WIQON", acc_p="Digite o seu e-mail e enviamos um link para entrar. Não usamos senha.", acc_ph="voce@email.com",
    acc_priv='Aceito a <a href="privacidade/" target="_blank">política de privacidade</a>.', acc_nov="Quero receber novidades da WIQON (opcional, posso cancelar quando quiser).",
    acc_btn="Enviar link de acesso", acc_pie="Se você já tem conta, o mesmo link faz você entrar.", priv_url="privacidade/", priv_txt="Política de privacidade", cont_url="contato/", cont_txt="Formulário de contato", colab_url="parcerias/", colab_txt="Parcerias com marcas", term_url="termos/", term_txt="Termos e condições", dev_url="devolucoes/", dev_txt="Entregas e devoluções",
    pie_redes_t="Redes.", pie_redes=redes_pie([("Instagram", "https://www.instagram.com/wiqonbr/"), ("YouTube", "https://www.youtube.com/@wiqonbr"), ("TikTok", "https://www.tiktok.com/@wiqonbr"), ("X", "https://x.com/wiqonbr"), ("Telegram", "https://t.me/wiqonlab"), ("Discord", "https://discord.gg/8GDqe8H7R7"), ("Facebook", "https://www.facebook.com/wiqonlab/"), ("GitHub", LAB)]),
    pie_tit_t="Titular.", pie_tit="pessoa física, nome comercial WIQON, Paraguai.",
    desc_vol="Downloads", desc_h2="Relatórios do laboratório", desc_p="Material em PDF para ler com calma, com fontes e datas. Exclusivo para contas cadastradas.", desc_btn="Baixar PDF", descargas='<a class="pilar" href="{{r}}descargas/wiqon-shield-demo-pt.zip" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/wiqon-shield-demo.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><h3 style="font-size:1.05rem">WIQON Shield · demo grátis</h3></div><p class="que">O EA completo para MetaTrader 5 + manual. Uso livre em contas demo; em contas reais pede licença.</p><span class="enl">Baixar demo (.zip) ↓</span></a><a class="pilar" href="{{r}}descargas/20-ideias-testadas.pdf" target="_blank" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/20-ideias-testadas.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg></span><h3 style="font-size:1.05rem">20+ ideias testadas: qual sobreviveu</h3></div><p class="que">22 famílias de estratégias, 84 variações e a única regra que passou em todos os testes.</p><span class="enl">{{desc_btn}} ↓</span></a><a class="pilar" href="{{r}}descargas/relatorio-swaps.pdf" target="_blank" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/relatorio-swaps.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg></span><h3 style="font-size:1.05rem">O custo invisível de um robô de CFD</h3></div><p class="que">Quanto os swaps de uma corretora real levaram em 4 anos, e o que revisar antes de usar um EA.</p><span class="enl">{{desc_btn}} ↓</span></a><a class="pilar" href="{{r}}descargas/guia-bcb-519-520-521.pdf" target="_blank" rel="noopener" style="text-decoration:none"><img class="inf-img" src="{{r}}assets/informes/guia-bcb-519-520-521.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><div class="p-cab"><span class="p-ic"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg></span><h3 style="font-size:1.05rem">Guia Resoluções BCB 519, 520 e 521</h3></div><p class="que">As novas regras do Banco Central para cripto, desde quando valem e o que muda para você.</p><span class="enl">{{desc_btn}} ↓</span></a>',
    tema_aria="Alternar entre tema escuro e claro", tab_cripto="Criptomoedas", tab_acciones="Ações EUA", tab_b3="Brasil B3", tab_futuros="Futuros", tab_economia="Economia",
    nota_acciones="As ações com mais movimento do dia nos EUA.", nota_b3="Ibovespa, ações e minicontratos da B3.",
    nota_futuros="Minicontratos da B3 e, como referência global, índices e commodities (incluindo a soja) em CFD.", nota_forex="Moedas da região frente ao dólar e os pares principais.",
    nota_cal="Calendário econômico: próximos dados e indicadores por país.", nota_tv="Dados da TradingView; alguns mercados aparecem com atraso conforme a bolsa.",
    mapa_t="Inflação no mundo", mapa_p="Variação anual dos preços ao consumidor por país. Passe o cursor (ou toque) em um país.",
    sello_sub="Inteligência de Fluxo de Mercado", at_a="Resultados abertos", at_b="EA para MetaTrader 5", at_c="Robôs, auditorias, painéis",
    en_vivo="AO VIVO", en_vivo_btn="Ao vivo", ley_vivo="Candles de 1 minuto, ao vivo",
    mv_vol="Mercado ao vivo", mv_h2="Assim o mercado se move <span>agora</span>",
    mv_p="Cripto em tempo real, ações dos EUA e da B3, futuros, forex e economia: escolha uma aba. O gráfico interativo é para você usar.",
    mv_activo="Ativo", mv_precio="Preço", mv_tend="Últimas 24 h", mv_fuente="Preços da Binance em tempo real. Não são recomendações.",
    nuevo="Novo", favs_t="Meus favoritos e alertas", favs_p="Guarde suas moedas e receba um e-mail quando o preço chegar ao seu valor.",
    tv_t="Gráfico interativo", tv_nota="Gráfico da", tv_af="link de afiliado", tv_link=TV, tv_locale="br",
    lang="pt-BR", r="../", inicio="./", url="https://wiqonlab.com/br/", og_locale="pt_BR", prioridad="BR", canal="wiqonbr",
    titulo="WIQON Brasil — Testamos estratégias com dados reais",
    descripcion="Laboratório de trading Brasil–Paraguai: testamos estratégias com custos reais, publicamos os resultados e criamos ferramentas, como o WIQON Shield.",
    saltar="Ir para os produtos", nav_aria="Seções", idioma_aria="Idioma",
    n_prod="Produtos", n_lab="Laboratório", n_datos="Dados", n_serv="Serviços", n_noticias="Notícias",
    es_on="", br_on='class="on"', en_on="", r_1a="1A", cta_nav="WIQON Shield", cta_nav_href="#shield",
    kicker="Brasil · Paraguai · Mercados",
    h1a="Testamos estratégias com dados reais.", h1b="Construímos ferramentas com o que sobrevive.",
    au_href="auditoria-robos/", au_txt="Auditoria de robôs",
    df_vol="Dólares digitais", df_h2="Onde estão seus <span>dólares digitais</span>",
    df_p="Quantas stablecoins circulam, quem paga para guardá-las e em quais redes o dinheiro se move. Dados públicos da DefiLlama, a cada 30 minutos. É informação, não recomendação.",
    df_total_t="Stablecoins em dólar em circulação", df_total_n="Últimos 180 dias, em bilhões de dólares.", df_monedas_t="As mais usadas",
    bl_defi_t="Rendimentos de stablecoins e dinheiro por rede", bl_defi="Com a sua conta grátis você vê quem paga pelos seus dólares digitais, quanto está depositado e em quais redes.",
    df_rend_t="Quem paga pelos seus dólares digitais", df_c_prot="Protocolo", df_c_mon="Moeda", df_c_red="Rede", df_c_apy="Rendimento anual", df_c_tvl="Depositado",
    df_riesgo="Ordenados por dinheiro depositado, não por rendimento. Mais rendimento costuma significar mais risco: protocolos DeFi podem falhar ou ser hackeados e nenhum banco central os garante. Alguns fundos são só para investidores qualificados, e o rendimento muda todos os dias.",
    df_cad_t="Onde está o dinheiro do DeFi", df_fuente="Fonte: DefiLlama.",
    rio_precio="Preço do BTC agora", rio_ritmo="Negócios no último minuto", rio_compras="Compras", rio_ventas="Vendas", rr_txt="em relação à média de 100 dias",
    rio_leyenda="Cada triângulo é um negócio real de Bitcoin na Binance, agora mesmo: ▲ ciano quando alguém comprou, ▼ azul quando vendeu; maior, mais dinheiro. Eles percorrem os últimos 3 minutos.",
    sub="Pesquisamos mercados, medimos custos e validamos ideias antes de transformá-las em software, dados ou serviços. Se uma ideia não sobrevive, também publicamos.",
    cta1="Explorar a WIQON", cta2="Ver laboratório",
    panel_aria="Bitcoin e o estado da nossa regra de tendência", graf_aria="Candles diários do Bitcoin com a média de 100 dias",
    rango_aria="Período do gráfico", ley_velas="Candles diários fechados", ley_media="Média de 100 dias",
    h_cierre="Fechamento diário", h_dist="Distância da média 100", h_desde="Neste estado desde",
    regla_t="Nossa regra", regla_p="Ficar em BTC só se o fechamento diário estiver acima da média de 100 dias. Se cair abaixo, USDT. Operamos com capital real.",
    regla_link="Ver metodologia",
    prueba_aria="Como trabalhamos", p1="Dados reais", p1s="Preços públicos, anos de histórico",
    p2="Custos incluídos", p2s="Taxas, slippage e swaps", p3="Fora da amostra", p3s="Validamos em períodos não vistos",
    p4="Código aberto", p4s="Qualquer pessoa pode refazer",
    foto_alt="Ponte da Amizade entre Foz do Iguaçu e Ciudad del Este", ciudades="Foz do Iguaçu · Ciudad del Este · Asunción",
    prod_vol="O que construímos", prod_h2="O que <span>oferecemos</span>",
    prod_p="Pesquisa aberta, um produto para gestão de risco e serviços técnicos. Tudo sai do mesmo processo de testes.",
    problema="Para que serve:",
    a_t="Laboratório de estratégias", a_chip="Aberto",
    img_idi="pt",
    img_a="Captura real do WIQON Estúdio: o filtro de tendência contra comprar e segurar, 2018–2026, com custos.",
    img_a_alt="Gráfico do backtest: o filtro de tendência termina em x39,8 e comprar e segurar em x13,5; ganho anual 56,6 % contra 37,3 % e queda máxima −34,7 % contra −76,6 %.",
    img_b="Captura real: WIQON Shield rodando no MetaTrader 5, conta demo, gráfico diário do BTC.",
    img_b_alt="MetaTrader 5 com o gráfico diário de BTC/USD e o painel do WIQON Shield: conta demo, média de 100 dias, sinal comprado.",
    img_c="Captura real do nosso terminal: preço do BTC ao vivo e estado da regra, com dados públicos da Binance.",
    img_c_alt="Painel do terminal WIQON com o preço do BTC ao vivo, o gráfico de 24 horas e o estado do filtro de tendência: em BTC.",
    a_que="Testamos ideias populares de trading com anos de dados, custos reais e validação fora da amostra, e publicamos o resultado.",
    a_prob="saber se uma estratégia tem vantagem antes de arriscar dinheiro nela.",
    a_evid=('<div class="comp"><div><span class="lbl">Testadas</span><div class="num">20+</div></div><div><span class="lbl">Sobreviveu</span><div class="num">1</div></div></div>'
            '<div style="margin-top:12px"><span class="lbl"><span class="tipo hist">HISTÓRICO</span> Filtro de tendência BTC · 2018-2026, com custos</span>'
            '<div class="comp" style="margin-top:6px"><div><span class="lbl">Regra</span><div class="num" style="font-size:1.15rem">56,6%<small>ao ano</small></div><div class="barra-c"><i style="width:100%;background:var(--cian)"></i></div></div>'
            '<div><span class="lbl">Segurar</span><div class="num" style="font-size:1.15rem">37,3%<small>ao ano</small></div><div class="barra-c"><i style="width:66%;background:var(--gris2)"></i></div></div></div></div>'
            '<div class="tags"><span>Custos incluídos</span><span>Fora da amostra</span><span>Histórico + real</span></div>'),
    a_cta="Ver resultados", a_lim="Um só ativo (BTC) e um só período: de 20+ ideias testadas, sobreviveu 1. Resultados passados não garantem os futuros.",
    b_chip="Expert Advisor · em breve no Brasil", b_chip_cls="pronto",
    b_que="Gestão de risco automática para MetaTrader 5: mantém a posição em BTC enquanto a tendência continua e fecha quando ela quebra.",
    b_prob="não ficar comprado durante uma queda longa, com uma regra clara e sem decisões impulsivas.",
    b_evid=('<div class="t5"><span>MT5 · BTCUSD · D1</span><span>WIQON Shield</span></div>'
            '<ul><li>Regra: fechamento &gt; média 100</li><li>Decide com candle fechado</li><li>Só comprado, sem alavancagem própria</li><li>Painel de estado no gráfico</li></ul>'
            '<div class="comp" style="margin-top:12px;font-family:var(--sans)"><div><span class="lbl">Queda máx. Shield</span><div class="num" style="font-size:1.15rem">39%</div><div class="barra-c"><i style="width:58%;background:var(--sube)"></i></div></div>'
            '<div><span class="lbl">Queda máx. segurar</span><div class="num" style="font-size:1.15rem">67%</div><div class="barra-c"><i style="width:100%;background:var(--baja)"></i></div></div></div>'
            '<p class="limite" style="margin-top:8px;font-family:var(--sans)">Teste com custos reais de uma corretora, 2022-2026: 33 operações, só 21 % vencedoras. Os swaps reduziram um terço da vantagem.</p>'),
    b_href=f"{WA}?text=Ol%C3%A1%20WIQON%2C%20quero%20entrar%20na%20lista%20do%20WIQON%20Shield.", b_cta="Entrar na lista", b_lim='Não garante lucro. <a href="shield/">Ver a evidência →</a>',
    c_t="Dados e automação", c_chip="Serviços",
    c_que="Robôs, auditorias e painéis feitos com a mesma metodologia do laboratório.",
    c_prob="automatizar e medir a sua operação sem depender de promessas.",
    prueba_sec=prueba_lab("pt"), servicios_sec=que_hacemos("pt", "../"), escaneo_href="escaneo/", franja_aria="Mercado cripto ao vivo: preço e variação em 24 horas", cta_escaneo="Tem um site? Escaneie grátis", cta_serv="Ver serviços", cta_lab="Ver o laboratório", cta_mercado="Mercado ao vivo",
    c_lista="".join([serv("lupa", '<a href="auditoria-robos/">Auditoria de estratégias e robôs</a>', "Disponível", "ok"), serv("bot", "Robôs para Binance", "Disponível", "ok"),
                     serv("panel", "Dashboards e capacitação", "Disponível", "ok"), serv("codigo", '<a href="../laboratorio/vale-agm/">Tokenização de vales e garantias para comércios</a>', "Disponível", "ok"),
                     serv("muestra", '<a href="parcerias/">Parcerias com marcas (testes reais)</a>', "Disponível", "ok"),
                     serv("escudo", '<a href="ciberseguranca/">WIQON Cibersegurança: revisão de segurança de sites</a>', "Novo", "ok"),
                     serv("api", "API de dados do laboratório", "Em breve", "pronto")]),
    c_href=f"{WA}?text=Ol%C3%A1%20WIQON%2C%20quero%20saber%20sobre%20um%20servi%C3%A7o.", c_cta="Fale com a gente",
    met_vol="Metodologia", met_h2="Como decidimos o que <span>sobrevive</span>",
    met_p="Não é sorte, é processo. Cada ideia passa pelos mesmos filtros antes de virar ferramenta ou dado.",
    pasos=pasos([("Hipótese", "Pegamos uma ideia concreta de mercado."), ("Regras exatas", "Entradas, saídas e tamanho, sem ambiguidade."),
                 ("Backtest com custos", "Anos de dados, taxas, slippage e swaps."), ("Fora da amostra", "Validamos com dados que não usamos para criá-la: outros períodos e uma corretora real com seus custos."),
                 ("Real, se sobreviver", "Só então vira produto ou serviço.")], "pt"),
    principios="".join(f"<span><b>{a}</b> · {b}</span>" for a, b in [("Fontes primeiro", "cada dado com origem e data"), ("Custos reais", "sem resultado maquiado"),
                 ("O ruim também é publicado", "a maioria não funciona"), ("Notícia não é sinal", "informamos, não recomendamos"), ("Código aberto", "você pode refazer")]),
    tabla_cap="Resultados publicados do laboratório", lx_hip="Hipótese", lx_tipo="Tipo", lx_res="Resultado", lx_ver="Veredito",
    experimentos="".join([
        exp("Filtro de tendência no BTC", "hist", "HISTÓRICO", "56,6% ao ano contra 37,3% de segurar; queda 34,7% contra 76,6% (2018-2026)", "Sobrevive", "si", f"{LAB}#3-lo-que-sobrevivió-filtro-de-tendencia-en-btc"),
        exp("A mesma regra no MT5 (CFD)", "hist", "HISTÓRICO", "x2,02 contra x1,96; queda 39% contra 67%. Swaps: um terço da vantagem", "Com ressalvas", "ojo", f"{LAB}/tree/main/resultados/mt5"),
        exp("Robô de grid em spot (64 variações)", "hist", "HISTÓRICO", "Mediana −9% ao ano contra +23% de segurar; o painel mostrava +237% de “lucro do grid” com a conta em −56%", "Não", "no", "../br/laboratorio/robos-de-grid/"),
        exp("Robô DCA com ordens de segurança (36 variações)", "hist", "HISTÓRICO", "Mediana +19% ao ano contra +23% de segurar, com queda de −80%; ciclos presos por até 2,8 anos e um painel que nunca mostra prejuízo", "Não", "no", "../br/laboratorio/robo-dca/"),
        exp("Day trade EMA21 Bounce", "hist", "HISTÓRICO", "+0,71% em 3 anos contra +9,3% no Earn", "Não", "no", f"{LAB}#1-una-estrategia-validada-que-era-ruido"),
        exp("Rotação de altcoins", "hist", "HISTÓRICO", "33,7% ao ano com as moedas de hoje; 1,0% com as de 2021", "Não (viés)", "no", f"{LAB}#2-el-sesgo-de-supervivencia-infla-todo"),
        exp("Arbitragem entre 6 exchanges", "med", "MEDIÇÃO", "69 oportunidades em 24 h; quase nenhuma real", "Não", "no", f"{LAB}#4-arbitraje-medido-no-supuesto"),
        exp("Funding carry", "hist", "HISTÓRICO", "7-10% ao ano, quase tudo de 2021; 2-3% em 2025-26", "Não", "no", f"{LAB}#5-arbitraje-de-funding-cash-and-carry"),
    ]),
    lab_ley="HISTÓRICO: simulado com dados passados · MEDIÇÃO: observado ao vivo, sem operar · REAL: operado com dinheiro.",
    vivo_aria="Estratégia ao vivo", vivo_nombre="Filtro de tendência no BTC", cargando="Carregando…",
    d_cierre="Fechamento", d_media="Média 100", d_dist="Distância",
    vivo_nota="Recalculada uma vez por dia, depois do fechamento do candle diário (21h de Brasília); o servidor automático pode atrasar algumas horas. O horário real está acima. Não é recomendação de investimento.",
    snap_vol="Mercado em contexto", snap_h2="A região também importa",
    snap_p="Dados do Brasil e do Paraguai de fontes oficiais, com a data. Sem sinais, sem promessas.",
    snap_mas="Ver todas as cotações oficiais", tc_moneda="Moeda", tc_valor="Valor", tc_fuente="Instituição", tc_fecha="Data",
    cambio_nota="São referências oficiais (BCB, BCP, BCRA, TRM). Bancos e casas de câmbio aplicam o próprio preço de compra e venda.",
    radar_vol="News Radar", radar_h2="Contexto de mercado",
    radar_p="Negócios, fintech e cripto da região, com a fonte original. Primeiro o Brasil, depois o Paraguai e a América hispânica.",
    filtros_aria="Filtros do radar", f_region="País", f_todas="Todos", f_la="América hispânica", f_periodo="Período", f_3d="3 dias", f_7d="7 dias",
    f_idioma="Idioma", f_todos="Todos", f_cat="Tema", opciones_cat=opciones("Todos", CAT_PT),
    radar_nota="Notícia não é sinal. As notícias em espanhol mantêm o título original.", ver_mas="Ver mais", ver_completo="Ver radar completo",
    historias="".join([
        historia("Brasil em foco", "Novas regras do BC para prestadoras de ativos virtuais já valem",
                 "As Resoluções BCB 519, 520 e 521 valem desde 1º/10/2026; o envio de dados para supervisão começa em 1º/1/2027.",
                 f'Equipe WIQON · 07/10/2026 · <a href="{BCB_RES.format(n=520)}" target="_blank" rel="noopener">fonte oficial</a>'),
        historia("No Paraguai", "Cripto na declaração: o que pede a DNIT",
                 "A RG DNIT nº 47/2026 exige informar operações com criptoativos de quem passa de US$ 5.000 por ano no Paraguai, e das plataformas que atuam no país.",
                 f'Equipe WIQON · 07/10/2026 · <a href="{DNIT_RG47}" target="_blank" rel="noopener">fonte oficial</a>'),
        historia("Por que importa", "O custo invisível de um robô de CFD",
                 "Nosso EA ganhou US$ 14.475 no preço e pagou US$ 4.241 em swaps com uma corretora real. Quase um terço foi para o financiamento.",
                 f'Laboratório WIQON · <a href="{LAB}/tree/main/resultados/mt5" target="_blank" rel="noopener">relatório</a>'),
    ]),
    nos_vol="Quem somos", cita="Publicamos o que encontramos, <span>inclusive quando o resultado é ruim.</span>",
    nos_texto=("<p>A WIQON nasceu na fronteira entre o Brasil e o Paraguai, onde o real, o guaraní e o dólar convivem todos os dias. A gente testa, mede e, se não sobrevive, publica do mesmo jeito.</p>"
               "<p>Não vendemos sinais nem administramos dinheiro de terceiros.</p>"),
    fundador_rol="Fundador e pesquisador",
    redes=redes([("YouTube", "https://www.youtube.com/@wiqonbr"), ("Instagram", "https://www.instagram.com/wiqonbr/"), ("TikTok", "https://www.tiktok.com/@wiqonbr"),
                 ("X", "https://x.com/wiqonbr"), ("Telegram", "https://t.me/wiqonlab"), ("WhatsApp", f"{WA}?text=Ol%C3%A1%20WIQON"),
                 ("Discord", "https://discord.gg/8GDqe8H7R7"), ("LinkedIn", "https://www.linkedin.com/company/wiqonlab")]),
    faq=faq([("Vocês vendem sinais ou administram dinheiro de terceiros?", "Não. Publicamos pesquisa e oferecemos software e serviços técnicos."),
             ("O WIQON Shield garante lucro?", "Não. Ele busca limitar as grandes quedas; em mercados que só sobem, rende menos que segurar."),
             ("De onde vêm os dados?", "Preços públicos da Binance, cotações do BCB, BCP, BCRA e TRM, e RSS públicos de veículos e instituições.")]),
    vid_vol="O laboratório em vídeo", vid_sub="Inscrever-me no canal",
    foto2_alt="Centro de Ciudad del Este", foto2_cap="Ciudad del Este, Alto Paraná (Paraguai).", foto2_cred=credito("cde", "Foto"), foto1_cred=credito("puente2", "Ponte da Amizade"),
    pie_desc="Laboratório de trading e dados de mercado, direto da fronteira Brasil–Paraguai.", pie_fuentes="Fontes de dados", pie_her="Ferramentas que usamos",
    pie_her_links=herr("afiliado", "indicação"), pie_cont="Contato", pie_fuentes_links=FUENTES_PIE, wa_hola=f"{WA}?text=Ol%C3%A1%20WIQON", lab=LAB,
    pie_act_t="Atualização.", pie_act="Notícias: a cada 30 minutos. Câmbio oficial: a cada hora (cada instituição publica no seu horário). Estratégia: uma vez por dia, depois do fechamento do candle diário (pode atrasar algumas horas). Preço do BTC: ao abrir a página.",
    pie_met_t="Metodologia.", pie_met="Resultados com custos e código no GitHub. O radar usa só RSS públicos: título, fonte, data e link, nunca o texto das matérias.",
    pie_priv_t="Privacidade.", pie_priv="Sem cookies. Medimos visitas com o Cloudflare Web Analytics, que não usa cookies nem identifica pessoas. Os vídeos do YouTube só carregam ao tocar em reproduzir. O gráfico interativo é fornecido pela TradingView e carrega ao chegar nessa seção. As fontes vêm do Google Fonts.",
    pie_riesgo_t="Aviso de risco.", pie_riesgo="Conteúdo informativo e educacional; não é recomendação de investimento. Operar envolve risco de perda e resultados passados não garantem os futuros. Os links marcados como afiliado ou indicação nos dão uma comissão sem custo extra para você.",
)

# ============================================ ENGLISH ============================================
CAT_EN = ["Regulation", "Taxes", "Crypto assets", "Stablecoins", "Payments", "Fintech", "Finance", "Markets", "Macroeconomics", "Companies", "Security"]
EN = dict(ES,
    ingresar="Sign in", crear_cuenta="Create free account", salir="Sign out", ver_mercados="See markets", cerrar="Close",
    bl_lab_t="Full results and live strategy", bl_lab="With your free account you see the experiments table and our rule running live.",
    bl_radar_t="Full news radar and official exchange rates", bl_radar="Every story with filters by country, period and topic, every 30 minutes, plus official rates from the BCP, BCB, BCRA and TRM.",
    bl_eco_t="Inflation map and economic calendar", bl_eco="Inflation in every country (IMF data) and upcoming indicators, with your free account.",
    reg_vol="Free account", reg_h2="Create your account and <span>see the whole lab</span>",
    reg_p="Just your email: we send you a link to sign in, no passwords. Free, no strings attached.",
    reg_lista="<li>Full lab results and the live strategy</li><li>Regional news radar, every 30 minutes</li><li>Official exchange rates (BCP, BCB, BCRA, TRM)</li><li>World inflation map and economic calendar</li><li>3 PDF reports (in Spanish): 20+ tested ideas, the cost of swaps and the DNIT 47/2026 guide</li><li>Price alerts by email and favorite coins</li>",
    acc_t="Sign in to WIQON", acc_p="Enter your email and we will send you a link to sign in. We don't use passwords.", acc_ph="you@email.com",
    acc_priv='I accept the <a href="privacy/" target="_blank">privacy policy</a>.', acc_nov="I want to receive WIQON news (optional, I can unsubscribe anytime).",
    acc_btn="Send sign-in link", acc_pie="If you already have an account, the same link signs you in.", priv_url="privacy/", priv_txt="Privacy policy",
    cont_url="contact/", cont_txt="Contact form", colab_url="partnerships/", colab_txt="Brand partnerships", term_url="terms/", term_txt="Terms and conditions", dev_url="refunds/", dev_txt="Delivery and refunds",
    pie_redes_t="Social.", pie_tit_t="Owner.", pie_tit="individual (sole proprietor), trade name WIQON, Paraguay.",
    desc_vol="Downloads", desc_h2="Lab reports", desc_p="PDF material to read calmly, with sources and dates. For registered accounts only.", desc_btn="Download PDF",
    descargas=ES["descargas"].replace("WIQON Shield · demo gratis", "WIQON Shield · free demo")
        .replace("El EA completo para MetaTrader 5 + manual. Uso libre en cuentas demo; en cuentas reales pide licencia.", "The full EA for MetaTrader 5 + manual (English included). Free on demo accounts; real accounts need a license.")
        .replace("Descargar demo (.zip) ↓", "Download demo (.zip) ↓")
        .replace("20+ ideas probadas: cuál sobrevivió", "20+ tested ideas: which one survived (Spanish)")
        .replace("22 familias de estrategias, 84 variantes y la única regla que pasó todas las pruebas.", "22 strategy families, 84 variants and the only rule that passed every test.")
        .replace("El costo invisible de un robot de CFD", "The hidden cost of a CFD robot (Spanish)")
        .replace("Cuánto se llevaron los swaps de un broker real en 4 años, y qué revisar antes de usar un EA.", "How much a real broker's swaps took over 4 years, and what to check before using an EA.")
        .replace("Guía RG DNIT 47/2026", "DNIT 47/2026 guide (Spanish)")
        .replace("Quién tiene que declarar criptoactivos en Paraguay, desde qué monto, y un checklist para prepararte.", "Who has to report crypto assets in Paraguay, from what amount, and a checklist to get ready."),
    tema_aria="Switch between dark and light theme", tab_cripto="Crypto", tab_acciones="US stocks", tab_b3="Brazil B3", tab_futuros="Futures", tab_economia="Economy",
    nota_acciones="The most active US stocks of the day.", nota_b3="Ibovespa, stocks and B3 mini contracts.",
    nota_futuros="B3 mini contracts and, as a global reference, indices and commodities (including soybeans) as CFDs.", nota_forex="Regional currencies against the dollar and the major pairs.",
    nota_cal="Economic calendar: upcoming data and indicators by country.", nota_tv="Data from TradingView; some markets are delayed depending on the exchange.",
    mapa_t="Inflation around the world", mapa_p="Annual change in consumer prices by country. Hover over (or tap) a country.",
    at_a="Open results", at_b="EA for MetaTrader 5", at_c="Bots, audits, dashboards",
    en_vivo="LIVE", en_vivo_btn="Live", ley_vivo="1-minute candles, live",
    mv_vol="Live market", mv_h2="How the market is moving <span>now</span>",
    mv_p="Real-time crypto, US and B3 stocks, futures, forex and the economy: pick a tab. You can use the interactive chart yourself.",
    mv_activo="Asset", mv_precio="Price", mv_tend="Last 24 h", mv_fuente="Real-time Binance prices. Not recommendations.",
    nuevo="New", favs_t="My favorites and alerts", favs_p="Save your coins and get an email when the price reaches your level.",
    tv_t="Interactive chart", tv_nota="Chart by", tv_af="affiliate link", tv_locale="en",
    lang="en", r="../", inicio="./", url="https://wiqonlab.com/en/", og_locale="en_US", prioridad="PY", canal="wiqonlab",
    titulo="WIQON — We test trading strategies with real data",
    descripcion="A trading lab from Paraguay and Brazil: we test strategies with real costs, publish the results and build tools like WIQON Shield.",
    saltar="Skip to products", nav_aria="Sections", idioma_aria="Language",
    n_prod="Products", n_lab="Lab", n_datos="Data", n_serv="Services", n_noticias="News",
    es_on="", br_on="", en_on='class="on"', r_1a="1Y", cta_nav="Try Shield free", cta_nav_href="shield/",
    kicker="Paraguay · Brazil · Markets",
    h1a="We test strategies with real data.", h1b="We build tools from what survives.",
    au_href="bot-audit/", au_txt="Bot audit",
    df_vol="Digital dollars", df_h2="Where your <span>digital dollars</span> are",
    df_p="How many stablecoins are in circulation, who pays to hold them and which networks the money moves on. Public DefiLlama data, every 30 minutes. Information, not a recommendation.",
    df_total_t="Dollar stablecoins in circulation", df_total_n="Last 180 days, in billions of dollars.", df_monedas_t="The most used",
    bl_defi_t="Stablecoin yields and money by network", bl_defi="With your free account you see who pays for your digital dollars, how much is deposited and on which networks.",
    df_rend_t="Who pays for your digital dollars", df_c_prot="Protocol", df_c_mon="Coin", df_c_red="Network", df_c_apy="Annual yield", df_c_tvl="Deposited",
    df_riesgo="Sorted by money deposited, not by yield. Higher yield usually means higher risk: DeFi protocols can fail or be hacked and no central bank backs them. Some funds are for qualified investors only, and yields change every day.",
    df_cad_t="Where DeFi money is", df_fuente="Source: DefiLlama.",
    rio_precio="BTC price now", rio_ritmo="Trades in the last minute", rio_compras="Buys", rio_ventas="Sells", rr_txt="vs. the 100-day average",
    rio_leyenda="Each triangle is a real Bitcoin trade on Binance, right now: ▲ cyan when someone bought, ▼ blue when someone sold; bigger means more money. They travel across the last 3 minutes.",
    sub="We research markets, measure costs and validate ideas before turning them into software, data or services. If an idea doesn't survive, we publish that too.",
    cta1="Explore WIQON", cta2="See the lab",
    panel_aria="Bitcoin and the state of our trend rule", graf_aria="Bitcoin daily candles with their 100-day average",
    rango_aria="Chart period", ley_velas="Closed daily candles", ley_media="100-day average",
    h_cierre="Daily close", h_dist="Distance to the 100-day average", h_desde="In this state since",
    regla_t="Our rule", regla_p="Hold BTC only while the daily close is above the 100-day average. If it falls below, switch to USDT. We run it with real money.",
    regla_link="See methodology",
    prueba_aria="How we work", p1="Real data", p1s="Public prices, years of history",
    p2="Costs included", p2s="Fees, slippage and swaps", p3="Out of sample", p3s="Validated on unseen periods",
    p4="Open source", p4s="Anyone can reproduce it",
    foto_alt="Friendship Bridge between Ciudad del Este and Foz do Iguaçu",
    prod_vol="What we build", prod_h2="What we <span>offer</span>",
    prod_p="Open research, a risk-management product and technical services. Everything comes from the same testing process.",
    problema="What it's for:",
    a_t="Strategy lab", a_chip="Open",
    img_idi="es",
    img_a="Real screenshot of WIQON Studio: the trend filter against buy and hold, 2018–2026, with costs (labels in Spanish).",
    img_a_alt="Backtest chart: the trend filter ends at x39.8 and buy and hold at x13.5; annual gain 56.6% vs 37.3% and max drawdown −34.7% vs −76.6%.",
    img_b="Real screenshot: WIQON Shield running in MetaTrader 5, demo account, BTC daily chart.",
    img_b_alt="MetaTrader 5 with the BTC/USD daily chart and the WIQON Shield panel: demo account, 100-day average, long signal.",
    img_c="Real screenshot of our terminal: live BTC price and rule status, from Binance public data (labels in Spanish).",
    img_c_alt="WIQON terminal panel with the live BTC price, the 24-hour chart and the trend filter status: in BTC.",
    a_que="We test popular trading ideas with years of data, real costs and out-of-sample validation, and we publish the result.",
    a_prob="knowing whether a strategy has an edge before risking money on it.",
    a_evid=ES["a_evid"].replace("Probadas", "Tested").replace("Sobrevivió", "Survived").replace("HISTÓRICO", "HISTORICAL")
        .replace("Filtro de tendencia BTC · 2018-2026, con costos", "BTC trend filter · 2018-2026, with costs").replace(">Regla<", ">Rule<")
        .replace("56,6%<small>anual", "56.6%<small>per year").replace("37,3%<small>anual", "37.3%<small>per year").replace(">Mantener<", ">Buy &amp; hold<")
        .replace("Costos incluidos", "Costs included").replace("Fuera de muestra", "Out of sample").replace("Histórico + real", "Historical + live"),
    a_cta="See results", a_lim="One asset (BTC) and one period: of 20+ ideas tested, 1 survived. Past results do not guarantee future results.",
    b_chip="Expert Advisor · available",
    b_que="Automatic risk management for MetaTrader 5: it keeps the BTC position while the trend holds and closes it when the trend breaks.",
    b_prob="not staying long through a long crash, with a clear rule and no impulsive decisions.",
    b_evid=ES["b_evid"].replace("Regla: cierre &gt; media 100", "Rule: close &gt; 100-day average").replace("Decide con vela cerrada", "Decides on the closed candle")
        .replace("Solo comprado, sin apalancamiento propio", "Long only, no leverage of its own").replace("Panel de estado en el gráfico", "Status panel on the chart")
        .replace("Caída máx. Shield", "Max drawdown Shield").replace("Caída máx. mantener", "Max drawdown buy &amp; hold")
        .replace("Prueba con costos reales de un broker, 2022-2026: 33 operaciones, solo 21 % ganadoras. Los swaps redujeron un tercio de la ventaja.", "Test with a real broker's costs, 2022-2026: 33 trades, only 21% winners. Swaps cut the edge by a third."),
    b_href="shield/", b_cta="Free demo and plans", b_lim="Does not guarantee profits.",
    c_t="Data and automation", c_chip="Services",
    c_que="Bots, audits and dashboards built with the same methodology as the lab.",
    c_prob="automating and measuring your trading without relying on promises.",
    prueba_sec=prueba_lab("en"), servicios_sec=que_hacemos("en", "../"), escaneo_href="../escaneo/", franja_aria="Live crypto market: price and 24-hour change", cta_escaneo="Have a website? Scan it for free", cta_serv="See services", cta_lab="See the lab", cta_mercado="Live market",
    c_lista="".join([serv("lupa", '<a href="bot-audit/">Strategy and bot audits</a>', "Available", "ok"), serv("bot", "Binance bots", "Available", "ok"),
                     serv("panel", "Dashboards and training", "Available", "ok"), serv("codigo", '<a href="../laboratorio/vale-agm/">Tokenized vouchers and warranties for stores</a>', "Available", "ok"),
                     serv("muestra", '<a href="partnerships/">Brand partnerships (real tests)</a>', "Available", "ok"),
                     serv("api", "Lab data API", "Coming soon", "pronto")]),
    c_href=f"{WA}?text=Hi%20WIQON%2C%20I%27d%20like%20to%20ask%20about%20a%20service.", c_cta="Let's talk",
    met_vol="Methodology", met_h2="How we decide what <span>survives</span>",
    met_p="It's not luck, it's a process. Every idea goes through the same filters before it becomes a tool or a data point.",
    pasos=pasos([("Hypothesis", "We take a concrete market idea."), ("Exact rules", "Entries, exits and size, with no ambiguity."),
                 ("Backtest with costs", "Years of data, fees, slippage and swaps."), ("Out of sample", "We validate it on data we didn't use to build it: other periods and a real broker with its costs."),
                 ("Live, if it survives", "Only then does it become a product or service.")], "en"),
    principios="".join(f"<span><b>{a}</b> · {b}</span>" for a, b in [("Sources first", "every data point with origin and date"), ("Real costs", "no polished results"),
                 ("The bad stuff gets published too", "most ideas don't work"), ("News is not a signal", "we inform, we don't recommend"), ("Open source", "you can reproduce it")]),
    tabla_cap="Published lab results", lx_hip="Hypothesis", lx_tipo="Type", lx_res="Result", lx_ver="Verdict",
    experimentos="".join([
        exp("Trend filter on BTC", "hist", "HISTORICAL", "56.6% per year vs 37.3% buy &amp; hold; drawdown 34.7% vs 76.6% (2018-2026)", "Survives", "si", f"{LAB}#3-lo-que-sobrevivió-filtro-de-tendencia-en-btc"),
        exp("The same rule on MT5 (CFD)", "hist", "HISTORICAL", "x2.02 vs x1.96; drawdown 39% vs 67%. Swaps: a third of the edge", "With caveats", "ojo", f"{LAB}/tree/main/resultados/mt5"),
        exp("Spot grid bot (64 settings)", "hist", "HISTORICAL", "Median −9% a year vs +23% buy &amp; hold; the dashboard showed +237% “grid profit” while the account was at −56%", "No", "no", "../en/lab/grid-bots/"),
        exp("DCA bot with safety orders (36 settings)", "hist", "HISTORICAL", "Median +19% a year vs +23% buy &amp; hold, with a −80% drawdown; deals stuck for up to 2.8 years and a dashboard that never shows a loss", "No", "no", "../en/lab/dca-bot/"),
        exp("Day trade EMA21 Bounce", "hist", "HISTORICAL", "+0.71% in 3 years vs +9.3% in Earn", "No", "no", f"{LAB}#1-una-estrategia-validada-que-era-ruido"),
        exp("Altcoin rotation", "hist", "HISTORICAL", "33.7% per year with today's coins; 1.0% with 2021's", "No (bias)", "no", f"{LAB}#2-el-sesgo-de-supervivencia-infla-todo"),
        exp("Arbitrage across 6 exchanges", "med", "MEASURED", "69 opportunities in 24 h; almost none real", "No", "no", f"{LAB}#4-arbitraje-medido-no-supuesto"),
        exp("Funding carry", "hist", "HISTORICAL", "7-10% per year, almost all from 2021; 2-3% in 2025-26", "No", "no", f"{LAB}#5-arbitraje-de-funding-cash-and-carry"),
    ]),
    lab_ley="HISTORICAL: simulated on past data · MEASURED: observed live, without trading · LIVE: traded with real money.",
    vivo_aria="Live strategy", vivo_nombre="BTC trend filter", cargando="Loading…",
    d_cierre="Close", d_media="100-day avg", d_dist="Distance",
    vivo_nota="Recalculated once a day, after the daily candle closes (00:00 UTC); the automated server can delay it a few hours. The actual time is shown above. Not a recommendation.",
    snap_vol="Market context", snap_h2="The region matters too",
    snap_p="Data from Paraguay and Brazil from official sources, with their dates. No signals, no promises.",
    snap_mas="See all official rates", tc_moneda="Currency", tc_valor="Value", tc_fuente="Institution", tc_fecha="Date",
    cambio_nota="These are official references (BCP, BCB, BCRA, TRM). Banks and exchange houses apply their own buy and sell prices.",
    radar_vol="News Radar", radar_h2="Market context",
    radar_p="Business, fintech and crypto news from the region, with the original source. Paraguay first, then Brazil and Latin America (news in Spanish and Portuguese).",
    filtros_aria="Radar filters", f_region="Country", f_todas="All", f_la="Latin America", f_periodo="Period", f_3d="3 days", f_7d="7 days",
    f_idioma="Language", f_todos="All", f_cat="Topic", opciones_cat=opciones("All", CAT_EN),
    radar_nota="News is not a signal. Headlines keep their original language.", ver_mas="See more", ver_completo="See full radar",
    historias="".join([
        historia("In Paraguay", "Crypto in your tax return: what the DNIT requires",
                 "DNIT General Resolution No. 47/2026 requires anyone above US$ 5,000 a year in crypto transactions, and the platforms operating in the country, to report them.",
                 f'WIQON team · 10/07/2026 · <a href="{DNIT_RG47}" target="_blank" rel="noopener">official source</a>'),
        historia("Brazil in focus", "New central bank rules for virtual asset providers are now in force",
                 "BCB resolutions 519, 520 and 521 apply from 10/1/2026; supervision data reporting starts on 1/1/2027.",
                 f'WIQON team · 10/07/2026 · <a href="{BCB_RES.format(n=520)}" target="_blank" rel="noopener">official source</a>'),
        historia("Why it matters", "The hidden cost of a CFD robot",
                 "Our EA made US$ 14,475 on price and paid US$ 4,241 in swaps with a real broker. Almost a third went to financing.",
                 f'WIQON Lab · <a href="{LAB}/tree/main/resultados/mt5" target="_blank" rel="noopener">report</a>'),
    ]),
    nos_vol="About us", cita="We publish what we find, <span>even when the result is bad.</span>",
    nos_texto=("<p>WIQON was born on the border between Paraguay and Brazil, where the guarani, the real and the dollar meet every day. We test it, we measure it and, if it doesn't survive, we publish it anyway.</p>"
               "<p>We don't sell signals or manage other people's money.</p>"),
    fundador_rol="Founder and researcher",
    redes=redes([("YouTube", "https://www.youtube.com/@wiqonlab"), ("Instagram", "https://www.instagram.com/wiqonlab/"), ("TikTok", "https://www.tiktok.com/@wiqonlab"),
                 ("X", "https://x.com/wiqonlab"), ("Telegram", "https://t.me/wiqonlab"), ("WhatsApp", f"{WA}?text=Hi%20WIQON"),
                 ("Discord", "https://discord.gg/8GDqe8H7R7"), ("LinkedIn", "https://www.linkedin.com/company/wiqonlab"), ("Facebook", "https://www.facebook.com/wiqonlab/")]),
    faq=faq([("Do you sell signals or manage other people's money?", "No. We publish research and offer software and technical services."),
             ("Does WIQON Shield guarantee profits?", "No. It aims to limit large drawdowns; in markets that only go up it earns less than buy and hold."),
             ("Where does the data come from?", "Public Binance prices, official rates from the BCP, BCB, BCRA and TRM, and public RSS feeds from media and institutions.")]),
    vid_vol="The lab on video (Spanish)", vid_sub="Subscribe to the channel",
    foto2_alt="Downtown Ciudad del Este", foto2_cap="Ciudad del Este, Alto Paraná.", foto2_cred=credito("cde", "Photo"), foto1_cred=credito("puente2", "Friendship Bridge"),
    pie_desc="Trading lab and market data, from the Paraguay–Brazil border.", pie_fuentes="Data sources", pie_her="Tools we use",
    pie_her_links=herr("affiliate", "referral"), pie_cont="Contact", wa_hola=f"{WA}?text=Hi%20WIQON",
    pie_act_t="Updates.", pie_act="News: every 30 minutes. Official exchange rates: every hour (each institution publishes on its own schedule). Strategy: once a day, after the daily candle closes (it can be delayed a few hours). BTC price: when you open the page.",
    pie_met_t="Methodology.", pie_met="Results with costs and code on GitHub. The radar only uses public RSS feeds: headline, source, date and link, never the article text.",
    pie_priv_t="Privacy.", pie_priv="No cookies. We measure visits with Cloudflare Web Analytics, which uses no cookies and doesn't identify people. YouTube videos load only when you press play. The interactive chart is provided by TradingView and loads when you reach that section. Fonts come from Google Fonts.",
    pie_riesgo_t="Risk notice.", pie_riesgo="Informational and educational content; not financial advice. Trading involves risk of loss and past results do not guarantee future results. Links marked as affiliate or referral earn us a commission at no extra cost to you.",
)


import marca  # noqa: E402  (scripts/marca.py: datos estructurados de la marca)


def construir(textos, destino):
    def reemplazo(m):
        clave = m.group(1)
        if clave not in textos:
            raise KeyError(f"falta la clave '{clave}' para {destino}")
        return textos[clave]
    textos = dict(textos, ficha_marca=marca.organizacion(textos["lang"]))
    html = PLANTILLA
    for _ in range(2):
        html = re.sub(r"\{\{(\w+)\}\}", reemplazo, html)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8", newline="\n")
    print("OK", destino.relative_to(RAIZ))


if __name__ == "__main__":
    construir(ES, RAIZ / "index.html")
    construir(BR, RAIZ / "br" / "index.html")
    construir(EN, RAIZ / "en" / "index.html")
