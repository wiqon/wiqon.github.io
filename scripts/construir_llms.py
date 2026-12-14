"""
Genera /llms.txt (resumen del sitio para asistentes de IA, formato llmstxt.org) y /precios.md
(precios de todos los servicios en texto plano).

Todo sale de las páginas publicadas: títulos, descripciones, la «Respuesta corta» de cada lab y los
planes con sus precios. Si cambia una página, cambian estos archivos en la próxima publicación; no hay
datos copiados a mano. Corre en el workflow después de los generadores.   Uso: python scripts/construir_llms.py
"""
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITIO = "https://wiqonlab.com"

LABS = ["laboratorio/robustez/", "laboratorio/comparador/", "laboratorio/grid-bots/", "laboratorio/dca-bot/",
        "laboratorio/vale-agm/"]
CIBER = ["ciberseguridad/", "escaneo/", "postcuantico/"]
OTROS = ["auditoria-bots/", "shield/", "automatizacion/", "libro/"]
DATOS = ["cambio/dolar-guarani/", "cambio/real-guarani/", "cambio/dolar-real/", "cambio/dolar-peso-argentino/",
         "normas/dnit-47-2026-criptoactivos/", "normas/bcb-519-520-521-activos-virtuales/"]
IDIOMAS = [("Português (Brasil)", "br/", "br/laboratorio/", "br/ciberseguranca/"),
           ("English", "en/", "en/lab/", None)]


def leer(ruta):
    f = RAIZ / ruta / "index.html"
    return f.read_text(encoding="utf-8") if f.exists() else None


def limpio(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


def titulo(s):
    t = limpio(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
    return re.sub(r"\s*[|—·]\s*WIQON( Lab)?\s*$", "", t)


def desc(s):
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    return html.unescape(m.group(1)) if m else ""


def corta(s):
    m = re.search(r'<div class="corta"><b>[^<]*</b><p>(.*?)</p>', s, re.S)
    return limpio(m.group(1)) if m else ""


def item(ruta, texto=None):
    s = leer(ruta)
    if not s:
        return None
    return f"- [{titulo(s)}]({SITIO}/{ruta}): {texto(s) if texto else desc(s)}"


def planes_ciber():
    s = leer("ciberseguridad/") or ""
    s = re.sub(r"<style.*?</style>|<script.*?</script>", "", s, flags=re.S)
    res = []
    for bloque in re.findall(r'<div class="tit plan[^"]*"[^>]*>(.*?)</div>', s, re.S):
        cab = re.search(r"<strong>(.*?)</strong>(.*?)(?:<br>|</p>)", bloque, re.S)
        if not cab:
            continue
        nombre, _, precio = limpio(cab.group(1)).partition("·")
        extra = limpio(cab.group(2))
        detalle = limpio(bloque.split("<br>", 1)[1]) if "<br>" in bloque else ""
        detalle = re.split(r"(?<=\.)\s", detalle)[0] if detalle else ""
        res.append((nombre.strip(), (precio.strip() + (" " + extra if extra else "")).strip(), detalle))
    return res


def planes_shield():
    s = leer("shield/") or ""
    res = []
    for valor, precio, nombre, nota in re.findall(
            r'<input type="radio" name="plan" value="([^"]*)" data-precio="(\d+)"[^>]*>\s*<span class="tarjeta"><span>'
            r'<strong>(.*?)</strong><small>(.*?)</small>', s, re.S):
        tachado = re.search(rf'value="{re.escape(valor)}".*?<s>(.*?)</s>', s, re.S)
        p = "Gratis" if precio == "0" else f"USD {precio}"
        if tachado and "lanzamiento" in valor.lower():
            p += f" (precio de lanzamiento; normal {limpio(tachado.group(1))})"
        res.append((limpio(nombre), p, limpio(nota)))
    return res


def planes_jsonld(ruta, desde=False):
    s = leer(ruta) or ""
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            d = json.loads(raw)
        except ValueError:
            continue
        ofertas = d.get("offers") if isinstance(d, dict) else None
        if isinstance(ofertas, list):
            return [(o["name"], "Gratis" if float(o["price"]) == 0 else
                     f"{'desde ' if desde else ''}USD {float(o['price']):.0f}", "") for o in ofertas]
    return []


def tabla(filas):
    out = ["| Plan | Precio | Detalle |", "|---|---|---|"]
    out += [f"| {n} | {p} | {d} |" for n, p, d in filas]
    return "\n".join(out)


def main():
    hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    portada = leer("") or ""
    lineas = [
        "# WIQON",
        "",
        "> WIQON es un laboratorio independiente de Paraguay (con versión para Brasil) que hace dos cosas: "
        "prueba estrategias y bots de trading con datos y costos reales, y publica los resultados aunque salgan mal; "
        "y ofrece ciberseguridad para pymes y comercios (revisiones, auditorías con autorización y vigilancia mensual).",
        "",
        "No vendemos señales ni administramos dinero de terceros. Los experimentos usan velas de 5 minutos del archivo "
        "público de Binance (BTC/USDT, 2018–2026), comisión de 0,1 % por orden, y comparan siempre contra comprar y "
        "mantener. El código y los datos de los experimentos están en https://github.com/wiqon/wiqon-lab .",
        f"Contacto: contacto@wiqonlab.com · Idiomas: español, portugués, inglés · Última generación de este archivo: {hoy}.",
        "",
        "## Laboratorio: resultados con datos reales",
        "",
    ]
    for r in (["laboratorio/metodologia/"] if leer("laboratorio/metodologia/") else []) + LABS:
        x = item(r, lambda s: corta(s) or desc(s))
        if x:
            lineas.append(x)
    lineas += ["", "## Ciberseguridad para pymes", ""]
    lineas += [x for x in (item(r) for r in CIBER) if x]
    lineas.append(f"- [Precios de todos los servicios]({SITIO}/precios.md): planes y precios en texto plano.")
    lineas += ["", "## Productos y otros servicios", ""]
    lineas += [x for x in (item(r) for r in OTROS) if x]
    lineas += ["", "## Datos de mercado y normas (Paraguay, Brasil, Argentina)", ""]
    lineas += [x for x in (item(r) for r in DATOS) if x]
    lineas += ["", "## Otros idiomas", ""]
    for nombre, inicio, lab, ciber in IDIOMAS:
        partes = [f"[inicio]({SITIO}/{inicio})", f"[laboratorio]({SITIO}/{lab})"]
        if ciber:
            partes.append(f"[ciberseguridad]({SITIO}/{ciber})")
        lineas.append(f"- {nombre}: " + " · ".join(partes))
    lineas += ["", "## Optional", "",
               f"- [Contacto]({SITIO}/contacto/)", f"- [Términos y condiciones]({SITIO}/terminos/)",
               f"- [Privacidad]({SITIO}/privacidad/)", f"- [Mapa del sitio]({SITIO}/sitemap.xml)", ""]
    (RAIZ / "llms.txt").write_text("\n".join(lineas), encoding="utf-8", newline="\n")

    precios = [
        "# Precios — WIQON",
        "",
        f"Precios publicados en wiqonlab.com al {hoy}, en dólares estadounidenses (USD). Se leen de las páginas de "
        "cada servicio; si difieren, vale lo que dice la página.",
        "",
        f"## Ciberseguridad para pymes — {SITIO}/ciberseguridad/",
        "",
        tabla(planes_ciber()),
        "",
        f"Escaneo pasivo gratuito de un sitio (uno por cuenta): {SITIO}/escaneo/",
        "",
        f"## WIQON Shield (EA de gestión de riesgo para MetaTrader 5) — {SITIO}/shield/",
        "",
        tabla(planes_shield()),
        "",
        f"## Auditoría de bots de trading — {SITIO}/auditoria-bots/",
        "",
        tabla(planes_jsonld("auditoria-bots/", desde=True)),
        "",
        "El precio final de la auditoría depende de la complejidad del bot y queda fijado en la propuesta, antes de pagar.",
        "",
    ]
    (RAIZ / "precios.md").write_text("\n".join(precios), encoding="utf-8", newline="\n")
    print("llms.txt y precios.md generados")


if __name__ == "__main__":
    main()
