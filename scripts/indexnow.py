"""
Avisa a los buscadores que usan IndexNow (Bing —de donde sacan sus fuentes ChatGPT y Copilot—,
Yandex, Seznam, Naver) qué páginas cambiaron, para que las vuelvan a leer sin esperar al rastreo.

Uso:
  python scripts/indexnow.py archivo1 archivo2 ...   # rutas del repo que cambiaron (las del push)
  python scripts/indexnow.py --todas                 # todas las URLs del sitemap (envío inicial)

Solo se avisan páginas publicadas e indexables (sin noindex). La clave es pública por diseño:
está en /<clave>.txt en la raíz del sitio, que es como IndexNow verifica que el sitio es nuestro.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HOST = "wiqonlab.com"
SITIO = f"https://{HOST}"
CLAVE = "23d40f333b8367454c0ce126ec138b08"
EXCLUIR = ("conceptos/", "tests/", "scripts/", ".github/")


def url_de(ruta):
    """De una ruta del repo a su URL pública; None si no es una página indexable."""
    ruta = ruta.replace("\\", "/")
    if not ruta.endswith("index.html") or ruta.startswith(EXCLUIR):
        return None
    archivo = RAIZ / ruta
    if not archivo.exists() or 'content="noindex' in archivo.read_text(encoding="utf-8", errors="replace"):
        return None
    carpeta = ruta[: -len("index.html")]
    return f"{SITIO}/{carpeta}"


def avisar(urls):
    urls = sorted(set(urls))
    if not urls:
        print("indexnow: nada que avisar")
        return
    cuerpo = json.dumps({"host": HOST, "key": CLAVE, "keyLocation": f"{SITIO}/{CLAVE}.txt",
                         "urlList": urls[:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=cuerpo, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"indexnow: {len(urls)} URL(s) avisadas · HTTP {r.status}")
    except urllib.error.HTTPError as e:  # 202 = aceptado, en verificación; 4xx = revisar clave/URLs
        print(f"indexnow: HTTP {e.code} {e.reason} — {e.read()[:200]!r}")
    except OSError as e:  # sin red: no frena la publicación
        print(f"indexnow: no se pudo avisar ({type(e).__name__})")


if __name__ == "__main__":
    if "--todas" in sys.argv:
        mapa = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
        avisar(re.findall(r"<loc>([^<]+)</loc>", mapa))
    else:
        avisar([u for u in (url_de(a) for a in sys.argv[1:]) if u])
