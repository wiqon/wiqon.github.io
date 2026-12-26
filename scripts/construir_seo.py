"""
Páginas de búsqueda orgánica (SEO) de WIQON, en español y portugués:
  - Cotizaciones oficiales: dólar–guaraní, real–guaraní, dólar–real, dólar–peso argentino
  - Normas: RG DNIT 47/2026 (criptoactivos, Paraguay) y Resoluciones BCB 519/520/521 (Brasil)
Más sitemap.xml y robots.txt.

El valor de cada cotización se escribe en el HTML al construir (para que Google lo lea)
y la página lo refresca con cambio.json al abrirse. Se ejecuta en el workflow después de
actualizar los datos. Uso:  python scripts/construir_seo.py
"""
import html
import json
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITIO = "https://wiqonlab.com"
LAB = "https://github.com/wiqon/wiqon-lab"
DNIT_NOTA = "https://www.dnit.gov.py/web/portal-institucional/w/la-dnit-establece-obligaci%C3%B3n-de-informar-las-transacciones-con-criptoactivos"
DNIT_RG = "https://www.dnit.gov.py/web/portal-institucional/w/resolución-general-dnit-n°-47/26"
BCB_RES = "https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero={n}"

try:
    CAMBIO = json.loads((RAIZ / "cambio.json").read_text(encoding="utf-8"))
except (FileNotFoundError, ValueError):
    CAMBIO = {"fuentes": [], "actualizado_utc": None}


def dato(fuente, moneda):
    f = next((x for x in CAMBIO["fuentes"] if x["id"] == fuente), None)
    v = f and next((x for x in f["valores"] if x["moneda"] == moneda), None)
    return (v["valor"], f) if v else (None, f)


def num(v, dec, pt=False):
    if v is None:
        return "—"
    s = f"{v:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def fecha(iso):
    if not iso:
        return "—"
    a, m, d = iso[:10].split("-")
    return f"{d}/{m}/{a}"


# ---------------------------------------------------------------------------------------------
# Cotizaciones. (slug, fuente, moneda, decimales, simbolo, textos por idioma)
COTIZ = [
    dict(slug="dolar-guarani", fuente="bcp", moneda="USD", dec=2, pre="₲ ",
         es=dict(h1="Dólar hoy en Paraguay: cotización oficial del BCP", kw="cotización del dólar en Paraguay, dólar guaraní hoy",
                 corto="USD/PYG", que="cuántos guaraníes vale un dólar estadounidense según la cotización referencial del Banco Central del Paraguay (BCP)",
                 explica=["El BCP publica cada día hábil una <strong>cotización referencial</strong> del dólar frente al guaraní. Es un promedio del mercado: los bancos y las casas de cambio aplican su propio precio de compra y de venta, que puede ser un poco distinto.",
                          "Un guaraní más fuerte (menos guaraníes por dólar) abarata los productos importados y las deudas en dólares; uno más débil favorece a quienes exportan o cobran en dólares, como la soja, la carne o la energía de las binacionales."],
                 faq=[("¿De dónde sale este valor?", "De la planilla de cotizaciones referenciales que publica el Banco Central del Paraguay en su sitio oficial."),
                      ("¿Es el precio al que compro dólares?", "No exactamente. Es una referencia: bancos y casas de cambio aplican su propio precio de compra y venta."),
                      ("¿Cada cuánto se actualiza?", "El BCP la publica en días hábiles. Nuestra página la consulta cada hora y muestra la fecha del dato.")]),
         pt=dict(h1="Dólar hoje no Paraguai: cotação oficial do BCP", kw="cotação do dólar no Paraguai, dólar guarani hoje",
                 corto="USD/PYG", que="quantos guaranis vale um dólar americano segundo a cotação de referência do Banco Central do Paraguai (BCP)",
                 explica=["O BCP publica todo dia útil uma <strong>cotação de referência</strong> do dólar frente ao guarani. É uma média do mercado: bancos e casas de câmbio aplicam o próprio preço de compra e venda.",
                          "Para quem compra em Ciudad del Este, o guarani forte ou fraco muda o preço final em reais e em dólares dos produtos importados."],
                 faq=[("De onde vem este valor?", "Da planilha de cotações de referência que o Banco Central do Paraguai publica no site oficial."),
                      ("É o preço a que eu compro dólares?", "Não exatamente. É uma referência: bancos e casas de câmbio aplicam o próprio preço."),
                      ("Com que frequência é atualizado?", "O BCP publica em dias úteis. A nossa página consulta a cada hora e mostra a data do dado.")])),
    dict(slug="real-guarani", fuente="bcp", moneda="BRL", dec=2, pre="₲ ",
         es=dict(h1="Real hoy en Paraguay: cotización del real brasileño en guaraníes", kw="cotización del real en Paraguay, real guaraní hoy",
                 corto="BRL/PYG", que="cuántos guaraníes vale un real brasileño según la cotización referencial del Banco Central del Paraguay (BCP)",
                 explica=["En la frontera, el real pesa tanto como el dólar: buena parte de los compradores de Ciudad del Este, Pedro Juan Caballero y Encarnación pagan o piensan en reales.",
                          "Cuando el real se fortalece frente al guaraní, los productos paraguayos resultan más baratos para quien viene de Brasil y el comercio fronterizo suele moverse más; cuando se debilita, pasa lo contrario."],
                 faq=[("¿De dónde sale este valor?", "De la planilla de cotizaciones referenciales del Banco Central del Paraguay."),
                      ("¿Por qué importa en la frontera?", "Porque gran parte del comercio de Ciudad del Este se paga o se compara en reales."),
                      ("¿Es el precio de una casa de cambio?", "No. Es una referencia oficial; cada casa de cambio aplica su precio.")]),
         pt=dict(h1="Real hoje no Paraguai: cotação do real em guaranis", kw="cotação do real no Paraguai, real guarani hoje",
                 corto="BRL/PYG", que="quantos guaranis vale um real segundo a cotação de referência do Banco Central do Paraguai (BCP)",
                 explica=["Na fronteira, o real pesa tanto quanto o dólar: boa parte dos compradores de Ciudad del Este e Pedro Juan Caballero paga ou compara preços em reais.",
                          "Quando o real se valoriza frente ao guarani, comprar no Paraguai fica mais barato para quem vem do Brasil; quando se desvaloriza, acontece o contrário."],
                 faq=[("De onde vem este valor?", "Da planilha de cotações de referência do Banco Central do Paraguai."),
                      ("Por que importa na fronteira?", "Porque grande parte do comércio de Ciudad del Este é pago ou comparado em reais."),
                      ("É o preço de uma casa de câmbio?", "Não. É uma referência oficial; cada casa de câmbio aplica o próprio preço.")])),
    dict(slug="dolar-real", fuente="bcb", moneda="USD", dec=4, pre="R$ ",
         es=dict(h1="Dólar hoy en Brasil: cotización PTAX del Banco Central do Brasil", kw="dólar PTAX hoy, cotización dólar real Brasil",
                 corto="USD/BRL", que="cuántos reales vale un dólar según la PTAX, la tasa de referencia del Banco Central do Brasil (BCB)",
                 explica=["La <strong>PTAX</strong> es la cotización de referencia que calcula el Banco Central do Brasil con las operaciones del mercado interbancario. Se usa en contratos, en la liquidación de derivados y como referencia contable.",
                          "Mostramos la PTAX de cierre (o la última publicada del día). Las tarjetas, los bancos y las casas de cambio aplican su propio precio."],
                 faq=[("¿Qué es la PTAX?", "La tasa de cambio de referencia del Banco Central do Brasil, calculada con las operaciones del mercado interbancario."),
                      ("¿De dónde sale este valor?", "De la API pública Olinda del Banco Central do Brasil."),
                      ("¿Es el precio de la tarjeta de crédito?", "No. Es una referencia; tarjetas y bancos aplican su propio tipo de cambio y comisiones.")]),
         pt=dict(h1="Dólar PTAX hoje: cotação do Banco Central do Brasil", kw="dólar PTAX hoje, cotação do dólar",
                 corto="USD/BRL", que="quantos reais vale um dólar segundo a PTAX, a taxa de referência do Banco Central do Brasil (BCB)",
                 explica=["A <strong>PTAX</strong> é a cotação de referência calculada pelo Banco Central do Brasil com as operações do mercado interbancário. É usada em contratos, na liquidação de derivativos e como referência contábil.",
                          "Mostramos a PTAX de fechamento (ou a última publicada no dia). Cartões, bancos e casas de câmbio aplicam o próprio preço."],
                 faq=[("O que é a PTAX?", "A taxa de câmbio de referência do Banco Central do Brasil (Bacen), calculada com as operações do mercado interbancário."),
                      ("PTAX e dólar comercial são a mesma coisa?", "Não. O dólar comercial muda a cada negócio durante o dia; a PTAX é uma média que o Banco Central calcula com consultas ao mercado e publica nos dias úteis."),
                      ("De onde vem este valor?", "Da API pública Olinda do Banco Central do Brasil."),
                      ("É o dólar do cartão de crédito?", "Não. É uma referência; cartões e bancos aplicam o próprio câmbio e taxas.")])),
    dict(slug="dolar-peso-argentino", fuente="bcra", moneda="USD", dec=2, pre="AR$ ",
         es=dict(h1="Dólar oficial en Argentina hoy: tipo de cambio de referencia del BCRA", kw="dólar oficial hoy Argentina, tipo de cambio BCRA",
                 corto="USD/ARS", que="cuántos pesos argentinos vale un dólar según el tipo de cambio de referencia del Banco Central de la República Argentina (BCRA)",
                 explica=["El BCRA publica cada día hábil un <strong>tipo de cambio de referencia</strong> del dólar mayorista. No incluye los otros tipos de cambio que circulan en Argentina (MEP, contado con liquidación o el informal).",
                          "Lo seguimos porque Argentina es uno de los principales socios comerciales de Paraguay y su tipo de cambio influye en el comercio de toda la región."],
                 faq=[("¿Es el dólar blue o el MEP?", "No. Es el tipo de cambio de referencia oficial que publica el BCRA."),
                      ("¿De dónde sale este valor?", "De la API pública de estadísticas cambiarias del Banco Central de la República Argentina."),
                      ("¿Cada cuánto se actualiza?", "El BCRA lo publica en días hábiles; nuestra página lo consulta cada hora.")]),
         pt=dict(h1="Dólar oficial na Argentina hoje: câmbio de referência do BCRA", kw="dólar oficial Argentina hoje, câmbio BCRA",
                 corto="USD/ARS", que="quantos pesos argentinos vale um dólar segundo o câmbio de referência do Banco Central da República Argentina (BCRA)",
                 explica=["O BCRA publica todo dia útil um <strong>câmbio de referência</strong> do dólar atacado. Não inclui os outros dólares que circulam na Argentina (MEP, CCL ou o informal).",
                          "Acompanhamos porque a Argentina é parceira comercial do Brasil e do Paraguai, e o câmbio de lá afeta o comércio da região."],
                 faq=[("É o dólar blue ou o MEP?", "Não. É o câmbio de referência oficial publicado pelo BCRA."),
                      ("De onde vem este valor?", "Da API pública de estatísticas cambiais do Banco Central da República Argentina."),
                      ("Com que frequência é atualizado?", "O BCRA publica em dias úteis; a nossa página consulta a cada hora.")])),
]

# Conversión rápida y textos que dependen de la moneda (símbolo y nombre de cada lado)
CONV = {
    "dolar-guarani": dict(base="US$ ", ida=[1, 10, 50, 100, 200, 500, 1000], vuelta=[100000, 500000, 1000000],
                          es=("dólares", "guaraníes", "el dólar"), pt=("dólares", "guaranis", "o dólar")),
    "real-guarani": dict(base="R$ ", ida=[1, 10, 50, 100, 200, 500, 1000], vuelta=[100000, 500000, 1000000],
                         es=("reales", "guaraníes", "el real"), pt=("reais", "guaranis", "o real")),
    "dolar-real": dict(base="US$ ", ida=[1, 10, 100, 1000], vuelta=[100, 1000, 5000],
                       es=("dólares", "reales", "el dólar"), pt=("dólares", "reais", "o dólar")),
    "dolar-peso-argentino": dict(base="US$ ", ida=[1, 10, 100, 1000], vuelta=[10000, 100000, 1000000],
                                 es=("dólares", "pesos argentinos", "el dólar"), pt=("dólares", "pesos argentinos", "o dólar")),
}
TX = {
    "es": dict(hist_t="Últimos 30 días", var="Variación en 30 días", maxi="Máximo", mini="Mínimo", ult_t="Últimas cotizaciones", dia="Día", camb="Cambio",
               conv_t="Conversión rápida", conv_n="Con la cotización oficial del {f}. Las casas de cambio aplican su propio precio de compra y venta.",
               casas_t="Cotización oficial y casas de cambio",
               casas=["La cotización oficial es un promedio del mercado. Bancos y casas de cambio compran un poco más barato y venden un poco más caro: esa diferencia (el «spread») es su ganancia, y en la frontera puede variar bastante entre una casa y otra, o según el horario.",
                      "Antes de cambiar una suma grande, compará el precio de compra y de venta en dos o tres lugares y usá esta cotización como referencia para saber cuánto te están cobrando."],
               iof="En Brasil, las compras con tarjeta en el exterior pagan además el IOF, un impuesto que se suma al tipo de cambio de la tarjeta.",
               q_cuanto="¿Cuánto son 100 {b} en {d} hoy?", a_cuanto="Con la cotización oficial del {f}, 100 {b} equivalen a {v}. Una casa de cambio puede pagar algo menos.",
               q_mes="¿Subió o bajó {n} en el último mes?", a_mes="En las últimas 30 cotizaciones pasó de {v0} ({f0}) a {v1} ({f1}): una variación de {p}.",
               anual_t="Últimos 12 meses", mes="Mes", prom="Promedio", n_dias="Días",
               anual_n="Promedio, mínimo y máximo de las cotizaciones oficiales de cada mes. El último mes está en curso.",
               q_anio="¿Cuánto cambió {n} en un año?", a_anio="El promedio de {m1} fue {v1}, contra {v0} en {m0}: una variación de {p} en doce meses.",
               cruce_t="Cruce entre bancos centrales",
               cruce_rg="Si se divide la cotización del dólar en guaraníes del BCP ({a}) por la PTAX del Banco Central do Brasil ({b}), el real «implícito» da {c}. El BCP publica para el real {d}: una diferencia de {p}. Si la diferencia es grande, puede convenir más cambiar pasando por el dólar que cambiar reales directo, o al revés; las casas de cambio cobran su margen en cada paso.",
               cruce_dr="Si se divide la cotización del dólar en guaraníes ({a}) por la del real en guaraníes ({b}), ambas del BCP, el dólar «implícito» en Paraguay da {c}. La PTAX de Brasil está en {d}: una diferencia de {p}. Por eso, para quien cruza la frontera, el precio del dólar no es exactamente el mismo de un lado y del otro.",
               cruce_f="Datos del {f}. Cálculo de WIQON con las cotizaciones oficiales; no es una cotización de ningún banco.",
               meses=["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]),
    "pt": dict(hist_t="Últimos 30 dias", var="Variação em 30 dias", maxi="Máxima", mini="Mínima", ult_t="Últimas cotações", dia="Dia", camb="Variação",
               conv_t="Conversão rápida", conv_n="Com a cotação oficial de {f}. As casas de câmbio aplicam o próprio preço de compra e venda.",
               casas_t="Cotação oficial e casas de câmbio",
               casas=["A cotação oficial é uma média do mercado. Bancos e casas de câmbio compram um pouco mais barato e vendem um pouco mais caro: essa diferença (o «spread») é o lucro deles, e na fronteira pode variar bastante de uma casa para outra ou conforme o horário.",
                      "Antes de trocar um valor alto, compare o preço de compra e de venda em dois ou três lugares e use esta cotação como referência para saber quanto estão cobrando."],
               iof="No Brasil, as compras com cartão no exterior pagam também o IOF, um imposto que se soma ao câmbio do cartão.",
               q_cuanto="Quanto são 100 {b} em {d} hoje?", a_cuanto="Com a cotação oficial de {f}, 100 {b} equivalem a {v}. Uma casa de câmbio pode pagar um pouco menos.",
               q_mes="{N} subiu ou caiu no último mês?", a_mes="Nas últimas 30 cotações passou de {v0} ({f0}) para {v1} ({f1}): uma variação de {p}.",
               anual_t="Últimos 12 meses", mes="Mês", prom="Média", n_dias="Dias",
               anual_n="Média, mínima e máxima das cotações oficiais de cada mês. O último mês está em andamento.",
               q_anio="Quanto {n} mudou em um ano?", a_anio="A média de {m1} foi {v1}, contra {v0} em {m0}: uma variação de {p} em doze meses.",
               cruce_t="Cruzamento entre bancos centrais",
               cruce_rg="Dividindo a cotação do dólar em guaranis do BCP ({a}) pela PTAX do Banco Central do Brasil ({b}), o real «implícito» dá {c}. O BCP publica para o real {d}: uma diferença de {p}. Se a diferença for grande, pode compensar mais trocar passando pelo dólar do que trocar reais direto, ou o contrário; as casas de câmbio cobram sua margem em cada etapa.",
               cruce_dr="Dividindo a cotação do dólar em guaranis ({a}) pela do real em guaranis ({b}), ambas do BCP, o dólar «implícito» no Paraguai dá {c}. A PTAX do Brasil está em {d}: uma diferença de {p}. Por isso, para quem cruza a fronteira, o preço do dólar não é exatamente o mesmo dos dois lados.",
               cruce_f="Dados de {f}. Cálculo da WIQON com as cotações oficiais; não é a cotação de nenhum banco.",
               meses=["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]),
}


def bloque_historial(c, idioma, v, f):
    """Gráfico de 30 días, máximo/mínimo, últimas cotizaciones, conversión rápida y textos; más 2 preguntas con datos del día."""
    tx, cv = TX[idioma], CONV[c["slug"]]
    nb, nd, nn = cv[idioma]
    hist = CAMBIO.get("historial", {}).get(f'{c["fuente"]}:{c["moneda"]}') or []
    dec, pre = c["dec"], c["pre"]
    pct = lambda x: num(x, 1).replace("-", "−") + ("%" if idioma == "pt" else " %")
    partes, faq = [], []
    if v and f:
        faq.append((tx["q_cuanto"].format(b=nb, d=nd), tx["a_cuanto"].format(b=nb, f=fecha(f.get("fecha")), v=f"{pre}{num(100 * v, 0 if v * 100 >= 1000 else 2)}")))
    if len(hist) >= 2:
        vals = [x[1] for x in hist]
        p0, p1 = hist[0], hist[-1]
        var = (p1[1] / p0[1] - 1) * 100
        imax, imin = vals.index(max(vals)), vals.index(min(vals))
        q = tx["q_mes"].format(n=nn, N=nn[0].upper() + nn[1:])
        faq.append((q, tx["a_mes"].format(v0=f"{pre}{num(p0[1], dec)}", f0=fecha(p0[0]), v1=f"{pre}{num(p1[1], dec)}", f1=fecha(p1[0]),
                                          p=("+" if var > 0 else "") + pct(var))))
        lo, hi = min(vals), max(vals)
        rango = (hi - lo) or 1
        puntos = " ".join(f"{i / (len(vals) - 1) * 300:.1f},{95 - (x - lo) / rango * 90:.1f}" for i, x in enumerate(vals))
        ultimas = list(reversed(hist[-10:]))
        filas = ""
        for i, (d, x) in enumerate(ultimas):
            ant = ultimas[i + 1][1] if i + 1 < len(ultimas) else None
            ch = "" if ant is None else ("+" if x > ant else "") + pct((x / ant - 1) * 100)
            filas += f"<tr><td>{fecha(d)}</td><td>{pre}{num(x, dec)}</td><td>{ch}</td></tr>"
        partes.append(
            f'<h2>{tx["hist_t"]}</h2>'
            f'<div class="stats"><div><b>{("+" if var > 0 else "") + pct(var)}</b><span>{tx["var"]}</span></div>'
            f'<div><b>{pre}{num(vals[imax], dec)}</b><span>{tx["maxi"]} · {fecha(hist[imax][0])}</span></div>'
            f'<div><b>{pre}{num(vals[imin], dec)}</b><span>{tx["mini"]} · {fecha(hist[imin][0])}</span></div></div>'
            f'<figure class="graf-c"><svg viewBox="0 0 300 100" preserveAspectRatio="none" role="img" aria-label="{tx["hist_t"]}: {c[idioma]["corto"]}">'
            f'<polyline points="{puntos}" vector-effect="non-scaling-stroke"/></svg>'
            f'<figcaption><span>{fecha(p0[0])}</span><span>{fecha(p1[0])}</span></figcaption></figure>'
            f'<h2>{tx["ult_t"]}</h2><div class="tab-env"><table class="tab"><thead><tr><th>{tx["dia"]}</th><th>{c[idioma]["corto"]}</th><th>{tx["camb"]}</th></tr></thead><tbody>{filas}</tbody></table></div>')
    mens = CAMBIO.get("mensual", {}).get(f'{c["fuente"]}:{c["moneda"]}') or []
    if len(mens) >= 2:
        nm = lambda m: f'{tx["meses"][int(m[5:7]) - 1]} {m[:4]}'
        filas = "".join(f'<tr><td>{nm(m)}</td><td>{pre}{num(a, dec)}</td><td>{pre}{num(lo_, dec)}</td><td>{pre}{num(hi_, dec)}</td></tr>'
                        for m, a, lo_, hi_, _ in reversed(mens))
        partes.append(f'<h2>{tx["anual_t"]}</h2><div class="tab-env"><table class="tab"><thead><tr><th>{tx["mes"]}</th><th>{tx["prom"]}</th>'
                      f'<th>{tx["mini"]}</th><th>{tx["maxi"]}</th></tr></thead><tbody>{filas}</tbody></table></div>'
                      f'<p class="nota">{tx["anual_n"]}</p>')
        m0, m1 = mens[0], mens[-1]
        var_a = (m1[1] / m0[1] - 1) * 100
        faq.append((tx["q_anio"].format(n=nn), tx["a_anio"].format(m0=nm(m0[0]), v0=f"{pre}{num(m0[1], dec)}", m1=nm(m1[0]), v1=f"{pre}{num(m1[1], dec)}",
                                                                   p=("+" if var_a > 0 else "") + pct(var_a))))
    cruce = None
    usd_py, f_py = dato("bcp", "USD")
    brl_py, _ = dato("bcp", "BRL")
    ptax, f_br = dato("bcb", "USD")
    if usd_py and brl_py and ptax and f_py and f_br:
        if c["slug"] == "real-guarani":
            imp = usd_py / ptax
            cruce = tx["cruce_rg"].format(a=f"₲ {num(usd_py, 2)}", b=f"R$ {num(ptax, 4)}", c=f"₲ {num(imp, 2)}", d=f"₲ {num(brl_py, 2)}",
                                          p=("+" if brl_py > imp else "") + pct((brl_py / imp - 1) * 100))
        elif c["slug"] == "dolar-real":
            imp = usd_py / brl_py
            cruce = tx["cruce_dr"].format(a=f"₲ {num(usd_py, 2)}", b=f"₲ {num(brl_py, 2)}", c=f"R$ {num(imp, 4)}", d=f"R$ {num(ptax, 4)}",
                                          p=("+" if ptax > imp else "") + pct((ptax / imp - 1) * 100))
    if cruce:
        fechas = sorted({f_py["fecha"], f_br["fecha"]})
        partes.append(f'<h2>{tx["cruce_t"]}</h2><p>{cruce}</p><p class="nota">{tx["cruce_f"].format(f=" / ".join(fecha(x) for x in fechas))}</p>')
    if v and f:
        ida = "".join(f"<tr><td>{cv['base']}{num(a, 0)}</td><td>{pre}{num(a * v, 0 if a * v >= 1000 else 2)}</td></tr>" for a in cv["ida"])
        vuelta = "".join(f"<tr><td>{pre}{num(a, 0)}</td><td>{cv['base']}{num(a / v, 2)}</td></tr>" for a in cv["vuelta"])
        partes.append(f'<h2>{tx["conv_t"]}</h2><div class="convs"><div class="tab-env"><table class="tab"><tbody>{ida}</tbody></table></div>'
                      f'<div class="tab-env"><table class="tab"><tbody>{vuelta}</tbody></table></div></div>'
                      f'<p class="nota">{tx["conv_n"].format(f=fecha(f.get("fecha")))}</p>')
    extra = [tx["iof"]] if c["slug"] == "dolar-real" else []
    partes.append(f'<h2>{tx["casas_t"]}</h2>' + "".join(f"<p>{p}</p>" for p in tx["casas"] + extra))
    return "".join(partes), faq


NORMAS = [
    dict(slug="dnit-47-2026-criptoactivos",
         es=dict(h1="RG DNIT N.º 47/2026: qué hay que declarar de criptoactivos en Paraguay",
                 desc="Resumen de la Resolución General DNIT 47/2026: quiénes deben informar sus operaciones con criptoactivos, desde qué monto y cómo se presenta.",
                 cuerpo=f"""<p>La <strong>Dirección Nacional de Ingresos Tributarios (DNIT)</strong> emitió el 10 de marzo de 2026 la <strong>Resolución General N.º 47/2026</strong>, que crea la <strong>Declaración Jurada Informativa de Criptoactivos</strong>. Su objetivo es la trazabilidad: que el fisco conozca las operaciones con criptoactivos que se hacen desde Paraguay.</p>
<h2>Quiénes tienen que informar</h2>
<ul><li><strong>Plataformas:</strong> titulares, administradores o responsables de plataformas de criptoactivos que operan en el país.</li>
<li><strong>Personas y empresas residentes</strong> que operan con criptoactivos cuando superan <strong>US$ 5.000 al año</strong> en transacciones, sumadas de forma individual o en conjunto, <strong>con o sin intermediarios</strong> (es decir, también si usás un exchange del exterior).</li></ul>
<h2>Cómo y cuándo</h2>
<p>La declaración es <strong>anual</strong> y se presenta por el sistema <strong>Marangatu</strong>. Según lo publicado, las primeras presentaciones corresponden al ejercicio 2026 y se realizan a inicios de 2027: confirmá las fechas en el calendario de vencimientos de la DNIT.</p>
<h2>Qué conviene hacer desde ahora</h2>
<ul><li>Descargá periódicamente el historial de operaciones de cada exchange o billetera que uses.</li>
<li>Anotá depósitos, retiros y conversiones con fecha y monto en dólares.</li>
<li>Consultá con tu contador cómo encaja en tu situación (IRP, IRE u otro régimen).</li></ul>""",
                 fuentes=[("DNIT: La DNIT establece obligación de informar las transacciones con criptoactivos", DNIT_NOTA), ("DNIT: Resolución General N.º 47/26", DNIT_RG)],
                 faq=[("¿Desde qué monto tengo que informar?", "Si sos residente en Paraguay, cuando tus operaciones con criptoactivos superan US$ 5.000 en el año, con o sin intermediarios."),
                      ("¿Dónde se presenta?", "Por el sistema Marangatu de la DNIT, en forma anual."),
                      ("¿Esto significa que tengo que pagar un impuesto nuevo?", "La RG 47/2026 crea una declaración informativa. Qué impuesto corresponde depende de tu régimen: consultalo con un contador.")]),
         pt=dict(h1="RG DNIT nº 47/2026: o que declarar de criptoativos no Paraguai",
                 desc="Resumo da Resolução Geral DNIT 47/2026: quem deve informar operações com criptoativos no Paraguai, a partir de qual valor e como.",
                 cuerpo=f"""<p>A <strong>Direção Nacional de Receitas Tributárias (DNIT)</strong> do Paraguai emitiu em 10 de março de 2026 a <strong>Resolução Geral nº 47/2026</strong>, que cria a <strong>Declaração Juramentada Informativa de Criptoativos</strong>.</p>
<h2>Quem precisa informar</h2>
<ul><li><strong>Plataformas</strong> de criptoativos que atuam no Paraguai.</li>
<li><strong>Pessoas e empresas residentes no Paraguai</strong> que operam mais de <strong>US$ 5.000 por ano</strong> em criptoativos, com ou sem intermediários.</li></ul>
<h2>Como e quando</h2>
<p>A declaração é <strong>anual</strong>, pelo sistema <strong>Marangatu</strong>. Segundo o divulgado, as primeiras entregas correspondem ao exercício de 2026 e acontecem no início de 2027.</p>
<p><strong>Mora no Brasil?</strong> Esta norma vale para residentes no Paraguai. No Brasil, as obrigações com criptoativos são outras (Receita Federal e as novas regras do Banco Central).</p>""",
                 fuentes=[("DNIT: La DNIT establece obligación de informar las transacciones con criptoactivos", DNIT_NOTA), ("DNIT: Resolución General N.º 47/26", DNIT_RG)],
                 faq=[("A partir de qual valor é preciso informar?", "Residentes no Paraguai, quando as operações com criptoativos passam de US$ 5.000 no ano."),
                      ("Vale para quem mora no Brasil?", "Não. É uma norma paraguaia para residentes no Paraguai."),
                      ("Onde se entrega?", "Pelo sistema Marangatu da DNIT, uma vez por ano.")])),
    dict(slug="ley-7572-tokenizacion", borrador=True,   # se genera pero no se enlaza ni va al sitemap hasta que el usuario lo publique
         es=dict(h1="Ley 7572/2025: cuándo un token es un valor en Paraguay",
                 desc="Qué dice la Ley 7572/2025 de Mercado de Valores sobre tokens y blockchain: qué cuenta como valor, qué es oferta pública, quién autoriza y qué reglamentos faltan.",
                 cuerpo=f"""<p>La <strong>Ley 7572/2025 de Mercado de Valores y Productos</strong>, promulgada el 7 de noviembre de 2025, reemplazó a la Ley 5810/2017. Es la primera ley paraguaya que menciona de forma expresa la <strong>tecnología de registros distribuidos</strong>, es decir, la blockchain.</p>
<h2>Qué cuenta como valor (art. 73)</h2>
<p>Además de acciones, bonos y cuotas de fondos, la ley considera valores:</p>
<ul><li>los <strong>«acuerdos de inversión en proyectos colectivos con expectativa de ganancias»</strong>;</li>
<li>los derechos negociables que tienen como objetivo o efecto la <strong>captación de recursos del público</strong>;</li>
<li>los que se emiten, registran, transfieren o almacenan <strong>mediante registros distribuidos</strong> u otras tecnologías similares.</li></ul>
<p>En la práctica: un token que promete una renta, una parte de las ganancias o la devolución con intereses es un valor, aunque lo respalde un inmueble, mercadería o cualquier otro activo real.</p>
<h2>Qué es oferta pública (art. 71)</h2>
<p>Es la oferta dirigida <strong>«al público en general o a ciertos sectores o a grupos específicos de éste»</strong>. Ofrecer valores al público requiere autorización del <strong>Banco Central del Paraguay</strong>, por medio de su <strong>Superintendencia de Valores</strong>. Qué ofertas no se consideran públicas lo va a definir un reglamento, según el número y tipo de inversionistas, los medios usados y el monto.</p>
<h2>Qué falta</h2>
<p>La Superintendencia de Valores anunció para 2026 y 2027 una segunda generación de reglamentos sobre <strong>tokenización, registros distribuidos, financiamiento colectivo (crowdfunding) y fondos privados</strong>. Hasta que se publiquen, no hay una vía específica para emitir tokens de inversión al público.</p>
<h2>Otras normas que se cruzan</h2>
<ul><li><strong>Ley 861/96 de bancos:</strong> captar dinero del público en forma habitual con promesa de devolución es intermediación financiera y requiere autorización del BCP.</li>
<li><strong>SEPRELAD:</strong> quien comercializa o custodia activos virtuales para terceros tiene obligaciones de prevención de lavado.</li>
<li><strong>DNIT, RG 47/2026:</strong> declaración informativa de operaciones con criptoactivos.</li></ul>
<h2>Antes de comprar un token que promete ganancias</h2>
<ul><li>Pedí la razón social, el RUC o CUIT y quiénes están a cargo.</li>
<li>Preguntá con qué autorización se ofrece al público.</li>
<li>Pedí ver el respaldo con fecha, y cuántos tokens hay emitidos frente a él.</li></ul>""",
                 fuentes=[("BACN: Ley N.º 7572/2025 de Mercado de Valores y Productos", "https://www.bacn.gov.py/leyes-paraguayas/12910/ley-n-7572-2025-mercado-de-valores-y-productos"),
                          ("BACN: Ley N.º 861/96 General de Bancos, Financieras y otras Entidades de Crédito", "https://www.bacn.gov.py/leyes-paraguayas/4135/ley-n-861-general-de-bancos-financieras-y-otras-entidades-de-credito"),
                          ("MarketData: la Superintendencia de Valores fija su hoja de ruta 2026", "https://marketdata.com.py/noticias/superintendencia-de-valores-fija-hoja-de-ruta-2026-para-reglamentos-y-nuevas-categorias-de-productos-147733/")],
                 faq=[("¿Un token respaldado en algo real es legal?", "Depende de lo que promete. Si da derecho a ganancias o a una renta, es un valor y su oferta al público necesita autorización del BCP y la Superintendencia de Valores."),
                      ("¿Ya se pueden emitir tokens de inversión en Paraguay?", "La ley los reconoce, pero los reglamentos de tokenización todavía no se publicaron: la Superintendencia de Valores los anunció para 2026 y 2027."),
                      ("¿Ofrecerlo por redes sociales es oferta pública?", "La ley define oferta pública como la dirigida al público o a grupos de él; las excepciones las fijará un reglamento. Ofrecer por redes a cualquiera que lo vea entra, muy probablemente, en esa definición.")]),
         pt=dict(h1="Lei 7572/2025: quando um token é valor mobiliário no Paraguai",
                 desc="O que diz a Lei 7572/2025 do mercado de valores do Paraguai sobre tokens e blockchain: o que é valor mobiliário, o que é oferta pública e quem autoriza.",
                 cuerpo=f"""<p>A <strong>Lei 7572/2025 de Mercado de Valores e Produtos</strong> do Paraguai, promulgada em 7 de novembro de 2025, substituiu a Lei 5810/2017 e menciona expressamente a <strong>tecnologia de registros distribuídos</strong> (blockchain).</p>
<h2>O que é valor mobiliário (art. 73)</h2>
<ul><li><strong>«Acordos de investimento em projetos coletivos com expectativa de ganhos»</strong>;</li>
<li>direitos negociáveis que têm como objetivo ou efeito a <strong>captação de recursos do público</strong>;</li>
<li>os emitidos, registrados, transferidos ou armazenados <strong>em registros distribuídos</strong>.</li></ul>
<p>Na prática: um token que promete renda, participação nos lucros ou devolução com juros é valor mobiliário, mesmo com lastro em imóveis ou mercadorias.</p>
<h2>Oferta pública (art. 71)</h2>
<p>É a oferta dirigida ao público em geral ou a setores ou grupos dele. Precisa de autorização do <strong>Banco Central do Paraguai</strong>, por meio da <strong>Superintendência de Valores</strong>.</p>
<h2>O que falta</h2>
<p>A Superintendência anunciou para 2026 e 2027 os regulamentos de <strong>tokenização, registros distribuídos e crowdfunding</strong>. Até lá, não há uma via específica para emitir tokens de investimento ao público.</p>
<p><strong>Mora no Brasil?</strong> Esta norma vale para ofertas no Paraguai. No Brasil, tokens de investimento ficam sob a CVM.</p>""",
                 fuentes=[("BACN: Ley N.º 7572/2025 de Mercado de Valores y Productos", "https://www.bacn.gov.py/leyes-paraguayas/12910/ley-n-7572-2025-mercado-de-valores-y-productos")],
                 faq=[("Um token com lastro em algo real é legal?", "Depende do que promete. Se dá direito a lucros ou renda, é valor mobiliário e sua oferta pública no Paraguai precisa de autorização do BCP."),
                      ("Já dá para emitir tokens de investimento no Paraguai?", "A lei os reconhece, mas os regulamentos de tokenização ainda não foram publicados."),
                      ("Vale para quem mora no Brasil?", "Não. É uma lei paraguaia; no Brasil, o tema é da CVM.")])),
    dict(slug="bcb-519-520-521-activos-virtuales",
         es=dict(h1="Resoluciones BCB 519, 520 y 521: las nuevas reglas de cripto en Brasil",
                 desc="Resoluciones BCB 519, 520 y 521 en claro: qué regula cada una, a qué exchanges alcanzan, desde cuándo rigen y qué cambia si usás cripto en Brasil.",
                 cuerpo=f"""<p>El <strong>Banco Central do Brasil</strong> reguló a las <strong>prestadoras de servicios de activos virtuales (PSAV)</strong>, es decir, exchanges y empresas que custodian o intermedian criptoactivos para clientes en Brasil.</p>
<h2>Qué dice cada resolución</h2>
<ul><li><a href="{BCB_RES.format(n=519)}" target="_blank" rel="noopener"><strong>Resolución BCB 519</strong></a> y <a href="{BCB_RES.format(n=520)}" target="_blank" rel="noopener"><strong>520</strong></a>: el proceso de autorización, la gobernanza y el funcionamiento de las prestadoras.</li>
<li><a href="{BCB_RES.format(n=521)}" target="_blank" rel="noopener"><strong>Resolución BCB 521</strong></a>: incluye ciertas operaciones con activos virtuales en el <strong>mercado de cambio</strong>.</li></ul>
<h2>Desde cuándo</h2>
<p>Las reglas rigen desde el <strong>1 de octubre de 2026</strong>. Las disposiciones sobre envío de datos de supervisión empiezan el <strong>1 de enero de 2027</strong>.</p>
<h2>Qué cambia para el usuario</h2>
<ul><li>Conviene operar con plataformas autorizadas o en proceso de autorización ante el Banco Central.</li>
<li>Según lo informado sobre la regulación de prevención de lavado, las transferencias de activos virtuales hacia o desde billeteras de autocustodia por un valor igual o mayor a US$ 10.000 pasan a ser objeto de comunicación específica al COAF.</li></ul>""",
                 fuentes=[(f"Banco Central do Brasil: Resolución BCB {n}", BCB_RES.format(n=n)) for n in (519, 520, 521)],
                 faq=[("¿Desde cuándo rigen?", "Desde el 1 de octubre de 2026; el envío de datos de supervisión, desde el 1 de enero de 2027."),
                      ("¿A quién alcanzan?", "A las prestadoras de servicios de activos virtuales que atienden clientes en Brasil."),
                      ("¿Qué es una billetera de autocustodia?", "Una billetera en la que vos controlás las claves, sin un exchange de por medio.")]),
         pt=dict(h1="Resoluções BCB 519, 520 e 521: as novas regras de cripto no Brasil",
                 desc="Resoluções BCB 519, 520 e 521 em linguagem clara: o que cada uma regula, quais exchanges (SPSAV) alcançam, desde quando valem e o que muda para você.",
                 cuerpo=f"""<p>O <strong>Banco Central do Brasil</strong> regulou as <strong>prestadoras de serviços de ativos virtuais (PSAV)</strong>: exchanges e empresas que custodiam ou intermediam criptoativos para clientes no Brasil.</p>
<h2>O que diz cada resolução</h2>
<ul><li><a href="{BCB_RES.format(n=519)}" target="_blank" rel="noopener"><strong>Resolução BCB 519</strong></a> e <a href="{BCB_RES.format(n=520)}" target="_blank" rel="noopener"><strong>520</strong></a>: processo de autorização, governança e funcionamento das prestadoras.</li>
<li><a href="{BCB_RES.format(n=521)}" target="_blank" rel="noopener"><strong>Resolução BCB 521</strong></a>: insere determinadas operações com ativos virtuais no <strong>mercado de câmbio</strong>.</li></ul>
<h2>Desde quando</h2>
<p>As regras valem desde <strong>1º de outubro de 2026</strong>. Os dispositivos sobre envio de dados para supervisão começam em <strong>1º de janeiro de 2027</strong>.</p>
<h2>O que muda para o usuário</h2>
<ul><li>Vale operar com plataformas autorizadas ou em processo de autorização no Banco Central.</li>
<li>Segundo o divulgado sobre a regulação de prevenção à lavagem de dinheiro, transferências de ativos virtuais para ou de carteiras autocustodiadas em valor igual ou superior a US$ 10 mil passam a ser objeto de comunicação específica ao Coaf.</li></ul>""",
                 fuentes=[(f"Banco Central do Brasil: Resolução BCB {n}", BCB_RES.format(n=n)) for n in (519, 520, 521)],
                 faq=[("Desde quando valem?", "Desde 1º de outubro de 2026; o envio de dados de supervisão, desde 1º de janeiro de 2027."),
                      ("Quem é afetado?", "As prestadoras de serviços de ativos virtuais que atendem clientes no Brasil."),
                      ("O que é carteira autocustodiada?", "Uma carteira em que você controla as chaves, sem uma exchange no meio.")])),
]

T = {
    "es": dict(lang="es", base="", raiz_sitio="/", volver="Volver a WIQON", inicio="Inicio", crear="Crear cuenta gratis", lab="Ver el laboratorio",
               cuenta_txt="Con tu cuenta gratis ves todas las cotizaciones oficiales, el radar de noticias de la región y los resultados del laboratorio.",
               valor="Valor", inst="Institución", fecha="Fecha", act="Consultado", que="Qué muestra", faq="Preguntas frecuentes", fuentes="Fuentes",
               otras="Otras cotizaciones", normas="Normas que conviene conocer", aviso="Información de referencia; no es asesoría financiera, legal ni tributaria.",
               cambio_dir="cambio", norma_dir="normas", sitio_nombre="WIQON", hreflang="es", otro="pt-BR", nota_norma="Resumen informativo elaborado por WIQON a partir de las fuentes oficiales citadas. No reemplaza el texto de la norma ni el consejo de un profesional."),
    "pt": dict(lang="pt-BR", base="br/", raiz_sitio="/br/", volver="Voltar para a WIQON", inicio="Início", crear="Criar conta grátis", lab="Ver o laboratório",
               cuenta_txt="Com a sua conta grátis você vê todas as cotações oficiais, o radar de notícias da região e os resultados do laboratório.",
               valor="Valor", inst="Instituição", fecha="Data", act="Consultado", que="O que mostra", faq="Perguntas frequentes", fuentes="Fontes",
               otras="Outras cotações", normas="Normas que vale conhecer", aviso="Informação de referência; não é recomendação de investimento nem orientação jurídica ou tributária.",
               cambio_dir="cambio", norma_dir="normas", sitio_nombre="WIQON", hreflang="pt-BR", otro="es", nota_norma="Resumo informativo elaborado pela WIQON a partir das fontes oficiais citadas. Não substitui o texto da norma nem a orientação de um profissional."),
}

PAGINA = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{hl}" href="{url}">
<link rel="alternate" hreflang="{hl_otro}" href="{url_otro}">
<meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{sitio}/assets/og.png"><meta property="og:type" content="article">
<meta name="theme-color" content="#060b14">
<link rel="icon" href="{r}assets/favicon.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/v4.css">
<script>try{{var t=localStorage.getItem("wiqon-tema");if(t)document.documentElement.dataset.tema=t;}}catch(e){{}}</script>
<style>
  .seo {{ max-width: 860px; margin: 0 auto; padding: 40px 20px 70px; }}
  .seo h1 {{ font-family: var(--titulos); font-size: clamp(1.8rem, 3.6vw, 2.5rem); font-weight: 600; letter-spacing: -.02em; line-height: 1.15; }}
  .seo h2 {{ font-size: 1.2rem; margin: 30px 0 10px; }}
  .seo p, .seo li {{ color: var(--suave); line-height: 1.7; }} .seo p {{ margin: 0 0 12px; }} .seo li {{ margin-bottom: 6px; }}
  .seo ul {{ padding-left: 20px; }} .seo a {{ color: var(--cian); }}
  .migas {{ font-size: .8rem; color: var(--gris); margin-bottom: 14px; }} .migas a {{ color: var(--gris); }}
  .cotiz {{ display: flex; align-items: baseline; gap: 18px; flex-wrap: wrap; margin: 20px 0; padding: 22px; border: 1px solid var(--borde2); border-radius: 14px; background: var(--sup); }}
  .cotiz .v {{ font-family: var(--titulos); font-variant-numeric: tabular-nums; font-size: 2.6rem; font-weight: 600; letter-spacing: -.02em; }}
  .cotiz .m {{ color: var(--gris); font-size: .86rem; }}
  .cta-b {{ display: flex; gap: 12px; flex-wrap: wrap; margin: 26px 0; padding: 22px; border-radius: 14px; border: 1px solid rgba(34,195,238,.35); background: var(--sup); align-items: center; justify-content: space-between; }}
  .cta-b p {{ margin: 0; max-width: 480px; }}
  .rel {{ display: flex; gap: 8px; flex-wrap: wrap; }} .rel a {{ padding: 6px 12px; border: 1px solid var(--borde2); border-radius: 999px; text-decoration: none; color: var(--suave); font-size: .86rem; }}
  .faq-s details {{ border-bottom: 1px solid var(--borde); padding: 12px 0; }} .faq-s summary {{ cursor: pointer; font-weight: 600; }}
  .stats {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin: 6px 0 14px; }}
  .stats div {{ background: var(--sup); border: 1px solid var(--borde); border-radius: 12px; padding: 14px; }}
  .stats b {{ display: block; font-family: var(--sans); font-variant-numeric: tabular-nums; font-size: 1.15rem; font-weight: 600; }} .stats span {{ display: block; color: var(--gris); font-size: .8rem; margin-top: 4px; }}
  .graf-c {{ margin: 0 0 8px; background: var(--sup); border: 1px solid var(--borde); border-radius: 12px; padding: 14px 14px 8px; }}
  .graf-c svg {{ width: 100%; height: 170px; display: block; }} .graf-c polyline {{ fill: none; stroke: var(--cian); stroke-width: 2.2; stroke-linejoin: round; }}
  .graf-c figcaption {{ display: flex; justify-content: space-between; color: var(--gris); font-size: .78rem; margin-top: 6px; }}
  .tab-env {{ border: 1px solid var(--borde); border-radius: 12px; overflow-x: auto; }}
  .tab {{ width: 100%; border-collapse: collapse; font-size: .92rem; }} .tab th, .tab td {{ padding: 9px 12px; border-bottom: 1px solid var(--borde); text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
  .tab th {{ color: var(--gris); font-weight: 500; font-size: .8rem; }} .tab td:first-child, .tab th:first-child {{ text-align: left; }} .tab tr:last-child td {{ border-bottom: 0; }}
  .convs {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
  @media (max-width: 560px) {{ .stats {{ grid-template-columns: 1fr; }} .convs {{ grid-template-columns: 1fr; }} }}
</style>
<script type="application/ld+json">{faq_json}</script>
</head>
<body>
<header class="nav"><div class="c"><a class="marca" href="{r_home}"><span class="corona s"><img src="{r}assets/logo.png" alt="" width="34" height="34"></span><span>WIQON</span></a>
<div class="nav-d"><a class="btn ch" href="{r_home}">{volver}</a><a class="btn p ch" href="{r_home}#ingresar">{crear}</a></div></div></header>
<main class="seo">
<nav class="migas" aria-label="breadcrumb"><a href="{r_home}">{inicio}</a> › {seccion}</nav>
<h1>{h1}</h1>
{cuerpo}
<div class="cta-b"><p>{cuenta_txt}</p><div class="rel"><a class="btn p ch" href="{r_home}#ingresar" style="color:#04121c">{crear}</a><a class="btn ch" href="{lab_url}">{lab}</a></div></div>
<h2>{faq_t}</h2>
<div class="faq-s">{faq_html}</div>
<h2>{fuentes_t}</h2>
<ul>{fuentes_html}</ul>
{relacionados}
<p class="nota" style="margin-top:30px">{aviso}</p>
</main>
{script}
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "c394b4ca4e5144b19a861d3203511d84"}}'></script>
<script src="{r}assets/asistente.js" defer></script>
</body>
</html>
"""


# El H1 de la página no cambia; el <title> (lo que muestra Google) se acorta para que no lo corte (~60 caracteres).
TITULOS_CORTOS = {
    "Dólar oficial en Argentina hoy: tipo de cambio de referencia del BCRA": "Dólar oficial en Argentina hoy: referencia del BCRA",
    "Dólar hoy en Brasil: cotización PTAX del Banco Central do Brasil": "Dólar PTAX hoy en Brasil: cotización del Banco Central",
    "Dólar PTAX hoje: cotação do Banco Central do Brasil": "PTAX hoje: cotação do dólar no Banco Central | WIQON",
    "Real hoy en Paraguay: cotización del real brasileño en guaraníes": "Real a guaraní hoy: cotización en Paraguay | WIQON",
    "Resoluciones BCB 519, 520 y 521: las nuevas reglas de cripto en Brasil": "Resoluciones BCB 519, 520 y 521: qué cambia en cripto",
    "RG DNIT N.º 47/2026: qué hay que declarar de criptoactivos en Paraguay": "RG DNIT 47/2026: qué declarar de criptoactivos en Paraguay",
    "Dólar oficial na Argentina hoje: câmbio de referência do BCRA": "Dólar oficial na Argentina hoje: referência do BCRA",
    "Resoluções BCB 519, 520 e 521: as novas regras de cripto no Brasil": "Resolução BCB 519, 520 e 521: o que muda em cripto",
    "RG DNIT nº 47/2026: o que declarar de criptoativos no Paraguai": "RG DNIT 47/2026: o que declarar de criptoativos no Paraguai",
}


def titulo_de(h1):
    if h1 in TITULOS_CORTOS:
        return TITULOS_CORTOS[h1]
    t = f"{h1} | WIQON"
    return t if len(t) <= 60 else h1


# Descripción para Google con el valor y la fecha del día: quien busca «ptax hoje» ve la respuesta en el resultado.
DESC_VIVA = {
    ("dolar-guarani", "es"): "Dólar en Paraguay: {v} al {f}, cotización oficial del BCP. Tabla de 1 a 1.000 dólares en guaraníes, gráfico de 30 días y promedios por mes.",
    ("dolar-guarani", "pt"): "Dólar no Paraguai: {v} em {f}, cotação oficial do BCP. Tabela de 1 a 1.000 dólares em guaranis, gráfico de 30 dias e médias por mês.",
    ("real-guarani", "es"): "1 real = {v} al {f}, cotización oficial del BCP. Cuánto son 50, 100, 200 y 500 reales en guaraníes, gráfico de 30 días y promedios.",
    ("real-guarani", "pt"): "1 real = {v} em {f}, cotação oficial do BCP. Quanto são 50, 100, 200 e 500 reais em guaranis, gráfico de 30 dias e médias.",
    ("dolar-real", "es"): "Dólar PTAX: {v} al {f}, según el Banco Central do Brasil. Últimas cotizaciones, gráfico de 30 días, promedio por mes y conversión.",
    ("dolar-real", "pt"): "PTAX: {v} em {f}, segundo o Banco Central do Brasil. Últimas cotações, gráfico de 30 dias, média de cada mês e conversão rápida.",
    ("dolar-peso-argentino", "es"): "Dólar oficial en Argentina: {v} al {f}, tipo de cambio de referencia del BCRA. Últimas cotizaciones, gráfico y promedios por mes.",
    ("dolar-peso-argentino", "pt"): "Dólar oficial na Argentina: {v} em {f}, câmbio de referência do BCRA. Últimas cotações, gráfico de 30 dias e médias por mês.",
}


def desc_cotiz(c, idioma, v, f):
    x = c[idioma]
    if v and f and f.get("fecha"):
        return DESC_VIVA[(c["slug"], idioma)].format(v=f'{c["pre"]}{num(v, c["dec"])}', f=fecha(f["fecha"]))
    return f'{x["h1"]}. {x["que"][0].upper() + x["que"][1:]}.'


def faq_bloques(items):
    jl = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return json.dumps(jl, ensure_ascii=False), "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in items)


def relacionados(idioma, actual):
    t = T[idioma]
    nombres_c = {c["slug"]: c[idioma]["corto"] for c in COTIZ}
    links_c = "".join(f'<a href="{SITIO}/{t["base"]}cambio/{s}/">{n}</a>' for s, n in nombres_c.items() if s != actual)
    links_n = "".join(f'<a href="{SITIO}/{t["base"]}normas/{n["slug"]}/">{n[idioma]["h1"].split(":")[0]}</a>' for n in NORMAS if n["slug"] != actual and not n.get("borrador"))
    return f'<h2>{t["otras"]}</h2><div class="rel">{links_c}</div><h2>{t["normas"]}</h2><div class="rel">{links_n}</div>'


def escribir(ruta, contenido):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(contenido, encoding="utf-8", newline="\n")


def paginas_indexables():
    """URLs de las index.html que están en git, sin noindex y que no son borradores."""
    import subprocess
    try:
        rutas = subprocess.run(["git", "-C", str(RAIZ), "ls-files", "*index.html"], capture_output=True,
                               text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return []
    borradores = {n["slug"] for n in NORMAS if n.get("borrador")}
    res = []
    for r in sorted(rutas):
        partes = Path(r).parts
        if partes[0] in ("conceptos", "tests", "node_modules") or borradores & set(partes):
            continue
        if 'content="noindex' in (RAIZ / r).read_text(encoding="utf-8", errors="replace"):
            continue
        carpeta = Path(r).parent.as_posix()
        res.append(f"{SITIO}/" if carpeta == "." else f"{SITIO}/{carpeta}/")
    return res


def main():
    urls = []
    for idioma in ("es", "pt"):
        t = T[idioma]
        prof = 2 if idioma == "es" else 3
        r = "../" * prof
        r_home = SITIO + t["raiz_sitio"]
        for c in COTIZ:
            x = c[idioma]
            v, f = dato(c["fuente"], c["moneda"])
            url = f"{SITIO}/{t['base']}cambio/{c['slug']}/"
            url_otro = f"{SITIO}/{T['pt' if idioma == 'es' else 'es']['base']}cambio/{c['slug']}/"
            inst = (f or {}).get("institucion", "—")
            cuerpo = (f'<div class="cotiz"><span class="v" id="valor">{c["pre"]}{num(v, c["dec"])}</span>'
                      f'<span class="m">{x["corto"]} · <a href="{(f or {}).get("url", "#")}" target="_blank" rel="noopener">{inst}</a> · {t["fecha"]}: <span id="fecha">{fecha((f or {}).get("fecha"))}</span></span></div>'
                      f'<p><strong>{t["que"]}:</strong> {x["que"]}.</p>' + "".join(f"<p>{p}</p>" for p in x["explica"]))
            extra_html, extra_faq = bloque_historial(c, idioma, v, f)
            cuerpo += extra_html
            fj, fh = faq_bloques(extra_faq + x["faq"])
            script = ('<script>fetch("' + SITIO + '/cambio.json?t="+Math.floor(Date.now()/36e5)).then(r=>r.json()).then(d=>{const f=d.fuentes.find(x=>x.id==="'
                      + c["fuente"] + '");const v=f&&f.valores.find(x=>x.moneda==="' + c["moneda"] + '");if(!v)return;'
                      'document.getElementById("valor").textContent="' + c["pre"] + '"+v.valor.toLocaleString("' + ("pt-BR" if idioma == "pt" else "es-PY") + '",{minimumFractionDigits:' + str(c["dec"]) + ',maximumFractionDigits:' + str(c["dec"]) + '});'
                      'const[a,m,dd]=f.fecha.split("-");document.getElementById("fecha").textContent=dd+"/"+m+"/"+a;}).catch(()=>{});</script>')
            pag = PAGINA.format(lang=t["lang"], titulo=titulo_de(x["h1"]), desc=html.escape(desc_cotiz(c, idioma, v, f)), url=url, url_otro=url_otro,
                                hl=t["hreflang"], hl_otro=t["otro"], sitio=SITIO, r=r, r_home=r_home, volver=t["volver"], crear=t["crear"], inicio=t["inicio"],
                                seccion=x["corto"], h1=x["h1"], cuerpo=cuerpo, cuenta_txt=t["cuenta_txt"], lab=t["lab"], faq_t=t["faq"], faq_html=fh, faq_json=fj,
                                fuentes_t=t["fuentes"], fuentes_html=f'<li><a href="{(f or {}).get("url", "#")}" target="_blank" rel="noopener">{inst}</a></li>',
                                lab_url=f"{SITIO}/{t['base']}laboratorio/", relacionados=relacionados(idioma, c["slug"]), aviso=t["aviso"], script=script)
            escribir(RAIZ / t["base"] / "cambio" / c["slug"] / "index.html", pag)
            urls.append(url)
        for n in NORMAS:
            x = n[idioma]
            url = f"{SITIO}/{t['base']}normas/{n['slug']}/"
            url_otro = f"{SITIO}/{T['pt' if idioma == 'es' else 'es']['base']}normas/{n['slug']}/"
            fj, fh = faq_bloques(x["faq"])
            pag = PAGINA.format(lang=t["lang"], titulo=titulo_de(x["h1"]), desc=html.escape(x["desc"]), url=url, url_otro=url_otro, hl=t["hreflang"], hl_otro=t["otro"],
                                sitio=SITIO, r=r, r_home=r_home, volver=t["volver"], crear=t["crear"], inicio=t["inicio"], seccion=x["h1"].split(":")[0], h1=x["h1"],
                                cuerpo=x["cuerpo"] + f'<p class="nota">{t["nota_norma"]}</p>', cuenta_txt=t["cuenta_txt"], lab=t["lab"], faq_t=t["faq"], faq_html=fh, faq_json=fj,
                                fuentes_t=t["fuentes"], fuentes_html="".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(nm)}</a></li>' for nm, u in x["fuentes"]),
                                lab_url=f"{SITIO}/{t['base']}laboratorio/", relacionados=relacionados(idioma, n["slug"]), aviso=t["aviso"], script="")
            escribir(RAIZ / t["base"] / "normas" / n["slug"] / "index.html", pag)
            if not n.get("borrador"):
                urls.append(url)

    hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    principales = [f"{SITIO}/", f"{SITIO}/br/", f"{SITIO}/br/shield/", f"{SITIO}/shield/", f"{SITIO}/libro/", f"{SITIO}/br/livro/", f"{SITIO}/en/book/", f"{SITIO}/privacidad/", f"{SITIO}/br/privacidade/",
                  f"{SITIO}/contacto/", f"{SITIO}/colaboraciones/", f"{SITIO}/ciberseguridad/", f"{SITIO}/br/ciberseguranca/", f"{SITIO}/escaneo/", f"{SITIO}/br/escaneo/", f"{SITIO}/laboratorio/vale-agm/", f"{SITIO}/br/parcerias/", f"{SITIO}/en/partnerships/", f"{SITIO}/terminos/", f"{SITIO}/devoluciones/", f"{SITIO}/br/contato/", f"{SITIO}/br/termos/", f"{SITIO}/br/devolucoes/",
                  f"{SITIO}/en/", f"{SITIO}/en/terms/", f"{SITIO}/en/refunds/", f"{SITIO}/en/privacy/", f"{SITIO}/en/contact/", f"{SITIO}/en/shield/", f"{SITIO}/auditoria-bots/", f"{SITIO}/br/auditoria-robos/", f"{SITIO}/en/bot-audit/",
                  f"{SITIO}/laboratorio/", f"{SITIO}/laboratorio/grid-bots/", f"{SITIO}/laboratorio/dca-bot/", f"{SITIO}/br/laboratorio/", f"{SITIO}/br/laboratorio/robos-de-grid/",
                  f"{SITIO}/br/laboratorio/robo-dca/", f"{SITIO}/en/lab/", f"{SITIO}/en/lab/grid-bots/", f"{SITIO}/en/lab/dca-bot/",
                  f"{SITIO}/laboratorio/comparador/", f"{SITIO}/br/laboratorio/comparador/", f"{SITIO}/en/lab/compare/",
                  f"{SITIO}/laboratorio/robustez/", f"{SITIO}/br/laboratorio/robustez/", f"{SITIO}/en/lab/robustness/",
                  f"{SITIO}/laboratorio/metodologia/", f"{SITIO}/br/laboratorio/metodologia/", f"{SITIO}/en/lab/methodology/",
                  f"{SITIO}/smart/privacidad/", f"{SITIO}/br/smart/privacidade/", f"{SITIO}/en/smart/privacy/",
                  f"{SITIO}/automatizacion/", f"{SITIO}/br/automacao/", f"{SITIO}/en/automation/", f"{SITIO}/postcuantico/", f"{SITIO}/br/pos-quantico/", f"{SITIO}/en/post-quantum/"]
    # Red de seguridad: toda página publicada (en git) e indexable entra al sitemap aunque falte en la lista de
    # arriba (así pasó con el lab de robustez). Los borradores no están en git y además se excluyen por slug.
    ya = set(principales + urls)
    principales += [u for u in paginas_indexables() if u not in ya]
    def lastmod(u):
        """Fecha del último commit que tocó la página; las de cotizaciones cambian a diario sin commit, esas llevan hoy."""
        import subprocess
        rel = u.replace(SITIO, "").strip("/")
        if "cambio/" in rel + "/":
            return hoy
        archivo = f"{rel}/index.html" if rel else "index.html"
        try:
            f = subprocess.run(["git", "-C", str(RAIZ), "log", "-1", "--format=%cs", "--", archivo],
                               capture_output=True, text=True, check=True).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            f = ""
        return f or hoy
    mapa = "".join(f"<url><loc>{u}</loc><lastmod>{lastmod(u)}</lastmod></url>" for u in principales + urls)
    escribir(RAIZ / "sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{mapa}</urlset>\n')
    # No autorizamos ENTRENAR modelos de IA con el sitio (decisión del 06/12/2026); buscadores y asistentes que
    # responden consultas siguen pudiendo entrar. Mismo contenido que robots.txt publicado.
    # Google-Extended se permite desde el 13/12/2026: también controla el anclaje (grounding) de Gemini, y
    # bloquearlo dejaba a WIQON fuera de sus respuestas.
    bots_ia = ["GPTBot", "ClaudeBot", "anthropic-ai", "Applebot-Extended", "CCBot", "Bytespider",
               "meta-externalagent", "FacebookBot", "cohere-ai", "cohere-training-data-crawler", "Diffbot", "omgili",
               "ImagesiftBot", "PanguBot", "Timpibot", "AI2Bot", "img2dataset"]
    escribir(RAIZ / "robots.txt", "# WIQON: no autorizamos usar este sitio para ENTRENAR modelos de IA.\n"
             "# Buscadores y asistentes que responden consultas siguen siendo bienvenidos.\n"
             + "".join(f"User-agent: {b}\n" for b in bots_ia) + "Disallow: /\n\n"
             f"User-agent: *\nAllow: /\nSitemap: {SITIO}/sitemap.xml\n")
    print("páginas:", len(urls), "· sitemap con", len(principales) + len(urls), "URLs")


if __name__ == "__main__":
    main()
