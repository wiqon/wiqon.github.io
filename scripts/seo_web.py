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
        pagina = poner(pagina, "hreflang", hreflang(ruta, pagina))
        pagina = poner(pagina, "social", social(ruta, pagina))
        pagina = poner(pagina, "servicio", servicio(ruta, pagina))
        if pagina != original:
            f.write_text(pagina, encoding="utf-8")
            cambiadas += 1
    print(f"seo_web: {cambiadas} página(s) actualizada(s)")


if __name__ == "__main__":
    main()
