"""
Migas de pan ("← Inicio / Laboratorio / Metodología") en todas las páginas internas.

Cada generador arma su propia cabecera y algunas no tenían un camino claro de vuelta. Este script corre
después de todos los generadores (igual que seguridad_web.py), es idempotente y no toca las portadas
(/, /br/, /en/) ni la 404.  Uso:  python scripts/navegacion_web.py
"""
import html
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXCLUIR = {"conceptos", "node_modules", ".git", "tests", ".github"}
PORTADAS = {"index.html", "br/index.html", "en/index.html"}
INICIO, FIN = "<!-- migas:inicio -->", "<!-- migas:fin -->"
VIEJO = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN) + r"\n?", re.S)
HOME = {"es": ("/", "Inicio"), "pt-BR": ("/br/", "Início"), "en": ("/en/", "Home")}
ETQ = {"es": "Ruta de navegación", "pt-BR": "Caminho de navegação", "en": "Breadcrumb"}
CSS = ("<style>.wq-migas{max-width:1180px;margin:0 auto;padding:12px 20px 0;font:500 .86rem var(--sans,system-ui);color:var(--suave,#9fb0cc)}"
       ".wq-migas ol{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center;list-style:none;margin:0;padding:0}"
       ".wq-migas li+li::before{content:'/';margin-right:8px;opacity:.5}"
       ".wq-migas a{color:var(--cian,#2ad4ff);text-decoration:none;padding:6px 0;display:inline-block}"
       ".wq-migas a:hover{text-decoration:underline}.wq-migas [aria-current]{color:var(--texto,#eaf3ff)}"
       ".wq-migas .atras{font-weight:700;font-size:1.1rem;padding:6px 10px;border:1px solid var(--borde2,#1e3260);border-radius:8px}"
       ".wq-migas li:nth-child(2)::before{content:none}</style>")


# Páginas con diseño propio (el libro): no cargan v4.css, así que las migas llevan su propio fondo y color.
CSS_PROPIA = "<style>.wq-migas{max-width:none;background:#101c2c;color:#c9d4e2;margin:0}.wq-migas a{color:#f2f5f9}.wq-migas [aria-current]{color:#c9d4e2}</style>"
FUENTE_VIEJA = re.compile(r'https://fonts\.googleapis\.com/css2\?family=(?:Inter|Unbounded):[^"]*')
FUENTE = "https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,600&family=Geist:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap"


def titulo(texto, defecto):
    m = re.search(r"<title>(.*?)</title>", texto, re.S)
    t = html.unescape(m.group(1)).strip() if m else defecto
    t = re.split(r"\s+[—|·-]\s+|:\s+", t)[0].strip()
    return t if len(t) <= 32 else t[:31].rstrip() + "…"


def idioma(texto):
    m = re.search(r'<html[^>]*\blang="([^"]+)"', texto)
    l = m.group(1) if m else "es"
    return l if l in HOME else ("pt-BR" if l.lower().startswith("pt") else "en" if l.startswith("en") else "es")


def migas(ruta, texto):
    """HTML de las migas, o None si la página no las lleva."""
    rel = ruta.relative_to(RAIZ).as_posix()
    if rel in PORTADAS or rel == "404.html" or 'content="noindex' in texto and rel.startswith("conceptos"):
        return None
    if re.search(r'class="miga"|aria-label="breadcrumb"', texto):   # la página ya trae sus migas
        return None
    lang = idioma(texto)
    href, etq = HOME[lang]
    partes = Path(rel).parent.parts
    items = [(href, etq)]
    # carpetas intermedias que tienen su propia página (p. ej. /laboratorio/ para /laboratorio/metodologia/)
    for i in range(1, len(partes)):
        padre = RAIZ.joinpath(*partes[:i], "index.html")
        if partes[0] in ("br", "en") and i == 1:
            continue
        if padre.exists():
            items.append(("/" + "/".join(partes[:i]) + "/", titulo(padre.read_text(encoding="utf-8", errors="replace"), partes[i - 1])))
    items.append((None, titulo(texto, partes[-1] if partes else rel)))
    atras_href, atras_txt = items[-2]
    volver = {"es": "Volver a", "pt-BR": "Voltar para", "en": "Back to"}[lang]
    lis = [f'<li><a class="atras" href="{atras_href}" aria-label="{volver} {html.escape(atras_txt)}">←</a></li>']
    for h, t in items:
        lis.append(f'<li><a href="{h}">{html.escape(t)}</a></li>' if h else f'<li><span aria-current="page">{html.escape(t)}</span></li>')
    propia = '' if 'assets/v4.css' in texto else CSS_PROPIA
    return f'{INICIO}\n{CSS}{propia}<nav class="wq-migas" aria-label="{ETQ[lang]}"><ol>{"".join(lis)}</ol></nav>\n{FIN}\n'


def aplicar(ruta, texto):
    limpio = VIEJO.sub("", texto)
    if "assets/v4.css" in limpio:   # v4.css usa Archivo (títulos) y Geist (textos y cifras); algunas páginas cargaban Inter y caían a la fuente del sistema
        limpio = FUENTE_VIEJA.sub(FUENTE, limpio)
    bloque = migas(ruta, limpio)
    if bloque is None:
        return limpio
    m = re.search(r"</header>\s*", limpio)
    if m:
        return limpio[:m.end()] + bloque + limpio[m.end():]
    m = re.search(r"<body[^>]*>\s*", limpio)
    return limpio[:m.end()] + bloque + limpio[m.end():] if m else limpio


def paginas():
    for p in RAIZ.rglob("*.html"):
        if not EXCLUIR.intersection(p.relative_to(RAIZ).parts):
            yield p


def main():
    n = 0
    for p in paginas():
        t = p.read_text(encoding="utf-8")
        nuevo = aplicar(p, t)
        if nuevo != t:
            p.write_text(nuevo, encoding="utf-8")
            n += 1
    print(f"navegacion_web: {n} páginas actualizadas")


if __name__ == "__main__":
    main()
