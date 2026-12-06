"""Componentes visuales de las páginas de servicios (dic-2026): circuitos animados, cifras reales y embudo.

Mismo lenguaje visual que el «Cómo funciona» de Vigilancia (vigilancia_interactiva.py): nodos con borde y puntos que
viajan por las líneas. Sin JavaScript: todo es HTML + CSS, respeta prefers-reduced-motion y se apila en celular.
El nodo de tipo "humano" (una persona aprueba) va en otro color: es la regla de la casa, nada importante sale solo.
"""

CSS = """<style>
.ci{border:1px solid var(--borde);border-radius:18px;padding:22px 22px 18px;margin:18px 0 26px;
  background:linear-gradient(160deg,rgba(42,212,255,.06),transparent 55%)}
.ci h3{margin:0 0 4px;font-size:1.15rem}
.ci>p{margin:6px 0 0}
.ci-flujo{display:grid;align-items:stretch;gap:0;margin:18px 0 8px}
.ci-nodo{border:1px solid var(--borde);border-radius:12px;padding:12px 8px;text-align:center;background:var(--fondo2);
  display:flex;flex-direction:column;align-items:center;justify-content:flex-start;min-width:0}
.ci-nodo svg{width:30px;height:30px;color:var(--cian);display:block;margin:0 auto 6px;flex:none}
.ci-nodo b{display:block;font-size:.86rem;color:var(--texto);line-height:1.3}
.ci-nodo span{display:block;font-size:.76rem;color:var(--suave);line-height:1.35;margin-top:3px}
.ci-nodo.h{border-color:#f5b942;background:linear-gradient(180deg,rgba(245,185,66,.10),var(--fondo2))}
.ci-nodo.h svg{color:#f5b942}
.ci-nodo.f{border-color:var(--cian)}
.ci-linea{align-self:center;height:2px;background:var(--borde);position:relative;overflow:hidden}
.ci-linea i{position:absolute;top:-2px;left:0;width:6px;height:6px;border-radius:50%;background:var(--cian);
  box-shadow:0 0 8px var(--cian);animation:ci-x 1.8s linear infinite}
.ci-linea:nth-of-type(4n) i{animation-delay:.45s}.ci-linea:nth-of-type(4n+2) i{animation-delay:.9s}
@keyframes ci-x{from{transform:translateX(-8px)}to{transform:translateX(46px)}}
@keyframes ci-y{from{transform:translateY(-8px)}to{transform:translateY(30px)}}
.ci-dato{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;margin-top:12px;padding-top:12px;border-top:1px solid var(--borde)}
.ci-dato b{font:800 1.35rem/1.1 var(--sans);color:var(--texto)}
.ci-dato span{font-size:.9rem;color:var(--suave)}
.ci-ley{display:flex;gap:16px;flex-wrap:wrap;font-size:.8rem;color:var(--suave);margin:4px 0 0}
.ci-ley i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:-1px;border:1px solid var(--cian)}
.ci-ley i.h{border-color:#f5b942;background:rgba(245,185,66,.25)}
@media (max-width:640px){
  .ci{padding:18px 16px 14px}
  .ci-flujo{grid-template-columns:1fr !important}
  .ci-linea{width:2px;height:22px;margin:0 auto}
  .ci-linea i{top:0;left:-2px;animation-name:ci-y}
}
.cifras{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:18px 0 6px}
.cifra{border:1px solid var(--borde);border-radius:14px;padding:14px 16px;background:var(--fondo2)}
.cifra b{display:block;font:800 clamp(1.25rem,1.9vw,1.65rem)/1.15 var(--sans);color:var(--texto);letter-spacing:-.01em;white-space:nowrap}
.cifra span{display:block;font-size:.88rem;color:var(--suave);margin-top:4px;line-height:1.35}
.cifras-nota{font-size:.82rem;color:var(--suave);margin:4px 0 22px}
.embudo{margin:16px 0 6px}
.emb-f{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 14px;align-items:center;margin:10px 0}
.emb-b{height:14px;border-radius:7px;background:var(--borde);overflow:hidden}
.emb-b i{display:block;height:100%;border-radius:7px;background:linear-gradient(90deg,var(--cian),rgba(42,212,255,.45));
  width:var(--w);transform-origin:left;animation:emb 1.6s cubic-bezier(.2,.8,.2,1) both}
.emb-f.fin .emb-b i{background:#f5b942;min-width:8px}
.emb-f b{font:800 1.05rem/1 var(--sans);color:var(--texto);text-align:right;white-space:nowrap}
.emb-f span{grid-column:1/-1;font-size:.84rem;color:var(--suave);margin-top:-2px}
@keyframes emb{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){.ci-linea i{animation:none;display:none}.emb-b i{animation:none}}
</style>"""

_I = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICONOS = {
    "chat": _I('<path d="M4 5h16v10H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'),
    "bot": _I('<rect x="4" y="8" width="16" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16.5h5"/>'),
    "humano": _I('<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6"/><path d="M16.5 4.5l1.5 1.5 3-3"/>'),
    "aviso": _I('<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/><circle cx="16.5" cy="6" r="2.6" fill="currentColor" stroke="none"/>'),
    "planilla": _I('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>'),
    "video": _I('<rect x="3" y="5" width="14" height="14" rx="2"/><path d="M17 10l4-2v8l-4-2z"/>'),
    "redes": _I('<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.3 11l7.4-3.8M8.3 13l7.4 3.8"/>'),
    "sensor": _I('<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M9 12h6M12 9v6"/>'),
    "filtro": _I('<path d="M4 5h16l-6 7v6l-4 2v-8z"/>'),
    "ficha": _I('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>'),
    "correo": _I('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
    "globo": _I('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>'),
    "candado": _I('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
    "graba": _I('<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3" fill="currentColor" stroke="none"/>'),
    "cuantica": _I('<circle cx="12" cy="12" r="1.8" fill="currentColor" stroke="none"/><ellipse cx="12" cy="12" rx="9" ry="3.6"/><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(120 12 12)"/>'),
    "llave": _I('<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2 2M14 9l2 2"/>'),
    "union": _I('<circle cx="8" cy="12" r="5"/><circle cx="16" cy="12" r="5"/>'),
    "datos": _I('<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/>'),
    "reloj": _I('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
}


def circuito(titulo: str, que: str, nodos: list, dato: tuple | None = None, ley: dict | None = None) -> str:
    """nodos: [(icono, título, subtítulo, tipo)] con tipo "" (paso), "h" (aprueba una persona) o "f" (resultado)."""
    cols = " 34px ".join(["minmax(0,1fr)"] * len(nodos))
    partes = []
    for k, (ic, t, s, tipo) in enumerate(nodos):
        if k:
            partes.append('<div class="ci-linea" aria-hidden="true"><i></i></div>')
        partes.append(f'<div class="ci-nodo {tipo}">{ICONOS[ic]}<b>{t}</b><span>{s}</span></div>')
    aria = " → ".join(t for _, t, _, _ in nodos)
    d = (f'<div class="ci-dato"><b>{dato[0]}</b><span>{dato[1]}</span></div>' if dato else "")
    l = (f'<p class="ci-ley"><span><i></i>{ley["paso"]}</span><span><i class="h"></i>{ley["humano"]}</span></p>'
         if ley and any(n[3] == "h" for n in nodos) else "")
    return (f'<section class="ci"><h3>{titulo}</h3><p>{que}</p>'
            f'<div class="ci-flujo" role="img" aria-label="{aria}" style="grid-template-columns:{cols}">{"".join(partes)}</div>'
            f'{l}{d}</section>')


def cifras(items: list, nota: str) -> str:
    return ('<div class="cifras">' + "".join(f'<div class="cifra"><b>{n}</b><span>{t}</span></div>' for n, t in items)
            + f'</div><p class="cifras-nota">{nota}</p>')


def embudo(filas: list) -> str:
    """filas: [(valor numérico, texto del número, descripción)]; barras en escala REAL (lineal). Una barra mínima de
    8 px marca los valores chicos (13 frente a 108.579 es el 0,01 %: que se vea casi nada es justamente el dato).
    La última fila es el resultado final."""
    tope = max(v for v, _, _ in filas)
    out = []
    for k, (v, num, desc) in enumerate(filas):
        w = v / tope * 100
        fin = " fin" if k == len(filas) - 1 else ""
        out.append(f'<div class="emb-f{fin}"><div class="emb-b"><i style="--w:{w:.1f}%"></i></div><b>{num}</b><span>{desc}</span></div>')
    return '<div class="embudo">' + "".join(out) + "</div>"
