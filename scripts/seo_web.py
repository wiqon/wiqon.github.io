"""
Señales SEO comunes para todas las páginas de wiqonlab.com.

Completa lo que a una página le falte, sin tocar lo que ya tiene:
  - hreflang entre las versiones ES / PT-BR / EN de una misma página (tabla GRUPOS) y
    x-default en toda página con hreflang (apunta a la versión en español);
  - etiquetas para redes (og:* y twitter:card) cuando la página no trae og:image;
  - datos estructurados Service/Offer en las páginas de servicios. Los precios se leen de la
    propia página (los planes de ciberseguridad), así nunca quedan desactualizados.

Es idempotente: cada bloque va entre marcas <!-- seo:...:inicio/fin --> y se reemplaza en cada
corrida. Corre en el workflow después de todos los generadores y antes de seguridad_web.py,
así una página regenerada vuelve a quedar completa.   Uso:  python scripts/seo_web.py
"""
import html
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DOM = "https://wiqonlab.com"
EXCLUIR = {"conceptos", "node_modules", ".git", "tests", "scripts"}
OG_IMG = f"{DOM}/assets/og.png"
PROVEEDOR = {"@type": "Organization", "name": "WIQON", "url": f"{DOM}/"}

# Versiones de una misma página: (ruta ES, ruta PT-BR, ruta EN). None = no existe en ese idioma.
GRUPOS = [
    ("terminos/", "br/termos/", "en/terms/"),
    ("devoluciones/", "br/devolucoes/", "en/refunds/"),
    ("privacidad/", "br/privacidade/", "en/privacy/"),
    ("contacto/", "br/contato/", "en/contact/"),
    ("colaboraciones/", "br/parcerias/", "en/partnerships/"),
    ("ciberseguridad/", "br/ciberseguranca/", None),
    ("escaneo/", "br/escaneo/", None),
    ("automatizacion/", "br/automacao/", "en/automation/"),
    ("postcuantico/", "br/pos-quantico/", "en/post-quantum/"),
    ("smart/privacidad/", "br/smart/privacidade/", "en/smart/privacy/"),
]
CODIGOS = ("es", "pt-BR", "en")

# Páginas de servicio: tipo de servicio y área atendida. Nombre, descripción y precios salen de la página.
SERVICIOS = {
    "ciberseguridad/": "Ciberseguridad para pymes",
    "br/ciberseguranca/": "Cibersegurança para pequenas empresas",
    "escaneo/": "Escaneo de seguridad de sitios web",
    "br/escaneo/": "Escaneamento de segurança de sites",
    "automatizacion/": "Automatización de procesos",
    "br/automacao/": "Automação de processos",
    "en/automation/": "Business process automation",
    "postcuantico/": "Cifrado postcuántico",
    "br/pos-quantico/": "Criptografia pós-quântica",
    "en/post-quantum/": "Post-quantum encryption",
}
AREA = [{"@type": "Country", "name": n} for n in ("Paraguay", "Brasil", "Argentina")]


# Descripciones que Google cortaba (más de ~160 caracteres) o que no decían nada. Mandan sobre la de la página.
DESCRIPCIONES = {
    "shield/": "EA para MetaTrader 5 que mantiene BTC en tendencia y sale cuando se rompe. Caída máxima de 39 % contra 67 % de mantener, con costos reales. Demo gratis.",
    "br/shield/": "EA para MetaTrader 5 que mantém o BTC na tendência e sai quando ela quebra. Queda máxima de 39% contra 67% de segurar, com custos reais. Demo grátis.",
    "en/shield/": "MetaTrader 5 EA that holds BTC while the trend lasts and exits when it breaks. 39% max drawdown vs 67% for holding, with real broker costs. Free demo.",
    "laboratorio/grid-bots/": "Probamos 64 configuraciones de grid bot en BTC de 2018 a 2026: ninguna le ganó a comprar y mantener. Por qué el panel muestra ganancia y la cuenta no.",
    "br/laboratorio/robos-de-grid/": "Testamos 64 configurações de robô de grid em BTC de 2018 a 2026: nenhuma superou comprar e segurar. Por que o painel mostra lucro e a conta não.",
    "en/lab/grid-bots/": "Grid bots are a real strategy, but the dashboard misleads: we tested 64 settings on BTC from 2018 to 2026 and none beat buy and hold. Data and code open.",
    "laboratorio/dca-bot/": "Probamos el bot DCA con órdenes de seguridad en BTC de 2018 a 2026: +19 % por año contra +23 % de mantener, con caídas de −80 % que el panel no muestra.",
    "br/laboratorio/robo-dca/": "Testamos o robô DCA com ordens de segurança em BTC de 2018 a 2026: +19% ao ano contra +23% de segurar, com quedas de −80% que o painel não mostra.",
    "en/lab/dca-bot/": "We tested DCA bots with safety orders on BTC from 2018 to 2026: +19% a year vs +23% for holding, with −80% drawdowns the dashboard never shows.",
    "laboratorio/comparador/": "Grid, DCA, tendencia y mantener BTC, medidos igual de 2018 a 2026. El filtro de tendencia rindió 42,7 % por año con una caída máxima de 38,5 %.",
    "br/laboratorio/comparador/": "Grid, DCA, tendência e segurar BTC, medidos do mesmo jeito de 2018 a 2026. O filtro de tendência rendeu 42,7% ao ano com queda máxima de 38,5%.",
    "en/lab/compare/": "Grid, DCA, trend and holding BTC, measured the same way from 2018 to 2026. The trend filter returned 42.7% a year with a 38.5% max drawdown.",
    "laboratorio/robustez/": "La regla ganadora, puesta a prueba: walk-forward, Monte Carlo, 36 escenarios de costos, 200 sorteos al azar y dinero real en Binance.",
    "br/laboratorio/robustez/": "A regra vencedora, posta à prova: walk-forward, Monte Carlo, 36 cenários de custos, 200 sorteios ao acaso e dinheiro real na Binance.",
    "en/lab/robustness/": "The winning rule, put to the test: walk-forward, Monte Carlo, 36 cost scenarios, 200 random controls and real money on Binance.",
    "laboratorio/metodologia/": "Cómo probamos una estrategia de trading: datos públicos de Binance, comisión real, pruebas de robustez y contra el azar, y dinero real. Código abierto.",
    "br/laboratorio/metodologia/": "Como testamos uma estratégia de trading: dados públicos da Binance, taxa real, testes de robustez e contra o acaso, e dinheiro real. Código aberto.",
    "en/lab/methodology/": "How we test a trading strategy: Binance public data, real fees, robustness and random-control tests, and real money. Open code and data.",
    "libro/": "Cómo evaluar una estrategia de trading antes de arriesgar tu dinero: las 5 trampas de los backtests, 7 preguntas, 5 casos con datos reales y un checklist.",
    "br/livro/": "Como avaliar uma estratégia de trading antes de arriscar seu dinheiro: as 5 armadilhas dos backtests, 7 perguntas, 5 casos com dados reais e um checklist.",
    "postcuantico/": "Protegé hoy lo que podrían descifrar mañana: activamos el cifrado híbrido del estándar NIST (ML-KEM) en tu sitio o servidor. US$ 190 por servidor o sitio.",
    "br/pos-quantico/": "Proteja hoje o que poderiam decifrar amanhã: ativamos a criptografia híbrida do padrão NIST (ML-KEM) no seu site ou servidor. US$ 190 por servidor ou site.",
    "en/post-quantum/": "Protect today what could be decrypted tomorrow: we enable NIST-standard hybrid encryption (ML-KEM) on your website or server. US$ 190 per server or site.",
    "en/automation/": "Workflows that run on their own and wait for your approval when it matters: WhatsApp, alerts, social media and data. With real numbers from our own.",
    "en/privacy/": "How WIQON handles your data: what we store when you create an account or write to us, what we use it for and how to ask us to delete it.",
}

# Servicios enlazados al pie de las páginas de contenido (cotizaciones, normas, laboratorio y servicios).
# Google descubre y pondera por enlaces internos: las de servicios casi no tenían. Shield no se ofrece en
# portugués hasta resolver la consulta legal de Brasil.
ENLACES = {
    "es": ("También en WIQON", [("automatizacion/", "Automatización de procesos"), ("ciberseguridad/", "Ciberseguridad para pymes"),
           ("escaneo/", "Escaneo de seguridad gratis"), ("postcuantico/", "Cifrado postcuántico"), ("auditoria-bots/", "Auditoría de bots de trading"),
           ("shield/", "WIQON Shield para MetaTrader 5"), ("laboratorio/metodologia/", "Cómo probamos las estrategias")]),
    "pt-BR": ("Também na WIQON", [("br/automacao/", "Automação de processos"), ("br/ciberseguranca/", "Cibersegurança para empresas"),
              ("br/escaneo/", "Escaneamento de segurança grátis"), ("br/pos-quantico/", "Criptografia pós-quântica"), ("br/auditoria-robos/", "Auditoria de robôs de trading"),
              ("br/laboratorio/metodologia/", "Como testamos as estratégias")]),
    "en": ("Also at WIQON", [("en/automation/", "Business process automation"), ("en/post-quantum/", "Post-quantum encryption"), ("en/bot-audit/", "Trading bot audit"),
           ("en/shield/", "WIQON Shield for MetaTrader 5"), ("en/lab/methodology/", "How we test strategies")]),
}
CON_ENLACES = re.compile(r"^(br/|en/)?(cambio|normas|laboratorio|lab|auditoria-bots|auditoria-robos|bot-audit|ciberseguridad|ciberseguranca|escaneo|"
                         r"automatizacion|automacao|automation|postcuantico|pos-quantico|post-quantum)/")
CSS_ENLACES = ("<style>.wq-tambien{max-width:1180px;margin:48px auto 0;padding:22px 0 0;border-top:1px solid var(--borde,#1b2a47)}"
               ".wq-tambien h2{font-size:1.1rem;margin:0 0 12px}.wq-tambien ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 24px}"
               ".wq-tambien li{margin:0}.wq-tambien a{display:inline-block;padding:7px 0;color:var(--cian,#2ad4ff);text-decoration:none}"
               ".wq-tambien a:hover{text-decoration:underline}</style>")

SHIELD = {"shield/": "es", "br/shield/": "pt-BR", "en/shield/": "en"}


def descripcion(ruta, pagina):
    nueva = DESCRIPCIONES.get(ruta)
    if not nueva:
        return pagina
    return re.sub(r'<meta name="description" content="[^"]*">', lambda _: f'<meta name="description" content="{esc(nueva)}">', pagina, count=1)


def enlaces(ruta, pagina):
    """Pone (o renueva) la lista de servicios justo antes del último </main>."""
    pagina = re.sub(r"<!-- seo:tambien:inicio -->.*?<!-- seo:tambien:fin -->\n?", "", pagina, flags=re.S)
    if not CON_ENLACES.match(ruta) or "</main>" not in pagina:
        return pagina
    lang = "pt-BR" if ruta.startswith("br/") else "en" if ruta.startswith("en/") else "es"
    tit, lista = ENLACES[lang]
    lis = "".join(f'<li><a href="/{r}">{html.escape(t)}</a></li>' for r, t in lista if r != ruta)
    i = pagina.rindex("</main>")
    return pagina[:i] + bloque("tambien", f'{CSS_ENLACES}<section class="wq-tambien"><h2>{tit}</h2><ul>{lis}</ul></section>') + "\n" + pagina[i:]


def producto(ruta, pagina):
    """Datos estructurados de Shield. Los precios se leen de los planes de la página; en portugués solo existe la demo."""
    if ruta not in SHIELD:
        return ""
    ofertas_ = []
    for nombre, valor in re.findall(r'name="plan" value="([^"]+)" data-precio="(\d+)"', pagina):
        if not re.search("instal", nombre, re.I):
            ofertas_.append({"@type": "Offer", "name": html.unescape(nombre), "price": valor, "priceCurrency": "USD", "url": f"{DOM}/{ruta}"})
    if not ofertas_:
        ofertas_ = [{"@type": "Offer", "name": "Demo grátis", "price": "0", "priceCurrency": "USD", "url": f"{DOM}/{ruta}"}]
    datos = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "WIQON Shield", "applicationCategory": "FinanceApplication",
             "operatingSystem": "Windows (MetaTrader 5)", "inLanguage": SHIELD[ruta], "description": DESCRIPCIONES[ruta], "url": f"{DOM}/{ruta}",
             "image": meta(pagina, "og:image"), "publisher": PROVEEDOR, "offers": ofertas_}
    return '<script type="application/ld+json">' + json.dumps(datos, ensure_ascii=False) + "</script>"


def bloque(nombre, contenido):
    return f"<!-- seo:{nombre}:inicio -->\n{contenido}\n<!-- seo:{nombre}:fin -->"


def poner(pagina, nombre, contenido):
    """Reemplaza el bloque si ya estaba; si no, lo inserta antes de </head>. Contenido vacío = quitarlo."""
    patron = re.compile(rf"<!-- seo:{nombre}:inicio -->.*?<!-- seo:{nombre}:fin -->\n?", re.S)
    pagina = patron.sub("", pagina)
    if not contenido:
        return pagina
    return pagina.replace("</head>", bloque(nombre, contenido) + "\n</head>", 1)


def sin_bloques(pagina):
    return re.sub(r"<!-- seo:\w+:inicio -->.*?<!-- seo:\w+:fin -->", "", pagina, flags=re.S)


def meta(pagina, clave):
    m = re.search(rf'<meta (?:name|property)="{re.escape(clave)}" content="([^"]*)"', pagina)
    return html.unescape(m.group(1)) if m else None


def titulo(pagina):
    m = re.search(r"<title>(.*?)</title>", pagina, re.S)
    return html.unescape(m.group(1).strip()) if m else ""


def esc(t):
    return html.escape(t, quote=True)


def hreflang(ruta, pagina):
    propia = sin_bloques(pagina)
    tiene = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', propia)
    if tiene:  # la página ya trae su hreflang: solo se completa x-default
        codigos = dict(tiene)
        if "x-default" in codigos or "es" not in codigos:
            return ""
        return f'<link rel="alternate" hreflang="x-default" href="{codigos["es"]}">'
    for grupo in GRUPOS:
        if ruta in grupo:
            existentes = [(c, r) for c, r in zip(CODIGOS, grupo) if r and (RAIZ / r / "index.html").exists()]
            if len(existentes) < 2:
                return ""
            lineas = [f'<link rel="alternate" hreflang="{c}" href="{DOM}/{r}">' for c, r in existentes]
            es = dict(existentes).get("es") or existentes[0][1]
            lineas.append(f'<link rel="alternate" hreflang="x-default" href="{DOM}/{es}">')
            return "\n".join(lineas)
    return ""


def social(ruta, pagina):
    if meta(sin_bloques(pagina), "og:image"):
        return ""
    lang = (re.search(r'<html lang="([^"]+)"', pagina) or [None, "es"])[1]
    locale = {"es": "es_PY", "pt-BR": "pt_BR", "en": "en_US"}.get(lang, "es_PY")
    t, d = titulo(pagina), meta(pagina, "description") or ""
    return "\n".join([
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="WIQON">',
        f'<meta property="og:locale" content="{locale}">',
        f'<meta property="og:title" content="{esc(t)}">',
        f'<meta property="og:description" content="{esc(d)}">',
        f'<meta property="og:url" content="{DOM}/{ruta}">',
        f'<meta property="og:image" content="{OG_IMG}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ])


def precio(texto):
    m = re.search(r"US\$\s?([\d.]+)", texto)
    return m.group(1).replace(".", "") if m else None


def ofertas(pagina):
    """Lee los planes (<div class="tit plan ..."><p><strong>Nombre · US$ N por mes</strong>) de la página."""
    res = []
    for nombre_precio in re.findall(r'<div class="tit plan[^"]*"[^>]*>\s*<p>\s*<strong>(.*?)</strong>', pagina, re.S):
        txt = html.unescape(re.sub(r"<[^>]+>", "", nombre_precio)).strip()
        nombre, _, resto = txt.partition("·")
        valor = precio(resto)
        if not valor:
            continue
        oferta = {"@type": "Offer", "name": nombre.strip(), "price": valor, "priceCurrency": "USD",
                  "availability": "https://schema.org/InStock"}
        if re.search(r"por m[eê]s|per month|/m[eê]s", resto, re.I):
            oferta["priceSpecification"] = {"@type": "UnitPriceSpecification", "price": valor,
                                            "priceCurrency": "USD", "unitCode": "MON"}
        res.append(oferta)
    return res


def servicio(ruta, pagina):
    if ruta not in SERVICIOS or re.search(r'"@type":\s*"Service"', sin_bloques(pagina)):
        return ""
    nombre = re.sub(r"\s*[—|·]\s*WIQON.*$", "", titulo(pagina)).strip() or SERVICIOS[ruta]
    datos = {"@context": "https://schema.org", "@type": "Service", "name": nombre,
             "serviceType": SERVICIOS[ruta], "description": meta(pagina, "description") or "",
             "url": f"{DOM}/{ruta}", "provider": PROVEEDOR, "areaServed": AREA}
    lista = ofertas(pagina)
    if not lista and ruta.endswith(("escaneo/",)):
        lista = [{"@type": "Offer", "name": nombre, "price": "0", "priceCurrency": "USD"}]
    if not lista:  # un solo precio en la descripción (p. ej. postcuántico: US$ 190 por servidor o sitio)
        valor = precio(meta(pagina, "description") or "")
        if valor:
            lista = [{"@type": "Offer", "name": nombre, "price": valor, "priceCurrency": "USD"}]
    if len(lista) == 1:
        datos["offers"] = lista[0]
    elif lista:
        datos["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": nombre, "itemListElement": lista}
    return '<script type="application/ld+json">' + json.dumps(datos, ensure_ascii=False) + "</script>"


def rutas():
    # Solo páginas del repositorio: los borradores locales sin subir no se tocan.
    import subprocess
    try:
        listado = subprocess.run(["git", "-C", str(RAIZ), "ls-files", "*index.html"],
                                 capture_output=True, text=True, check=True).stdout.split()
        archivos = [RAIZ / x for x in listado]
    except (OSError, subprocess.CalledProcessError):
        archivos = list(RAIZ.rglob("index.html"))
    for f in sorted(archivos):
        rel = f.relative_to(RAIZ)
        if rel.parts[0] in EXCLUIR:
            continue
        yield f, ("" if rel.parent == Path(".") else rel.parent.as_posix() + "/")


def main():
    cambiadas = 0
    for f, ruta in rutas():
        original = f.read_text(encoding="utf-8")
        if 'content="noindex' in original:
            continue
        pagina = original
        pagina = descripcion(ruta, pagina)
        pagina = enlaces(ruta, pagina)
        pagina = poner(pagina, "hreflang", hreflang(ruta, pagina))
        pagina = poner(pagina, "social", social(ruta, pagina))
        pagina = poner(pagina, "servicio", servicio(ruta, pagina))
        pagina = poner(pagina, "producto", producto(ruta, pagina))
        if pagina != original:
            f.write_text(pagina, encoding="utf-8")
            cambiadas += 1
    print(f"seo_web: {cambiadas} página(s) actualizada(s)")


if __name__ == "__main__":
    main()
