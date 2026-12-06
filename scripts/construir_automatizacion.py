"""
WIQON · Automatización y datos (dic-2026): página propia del servicio, con los circuitos REALES que usamos todos los
días, en diagramas animados, y cifras medidas en nuestro propio n8n y en el sensor de red.
  automatizacion/   br/automacao/   en/automation/
Reutiliza la plantilla, el formulario (webhook contacto-web) y el pie de construir_legales.py.
Las cifras viven en MEDIDO (con fecha); no se escriben a mano en el texto. No se publican detalles internos (equipos,
direcciones, webhooks): solo qué hace cada circuito y cuánto rinde.
Uso:  python scripts/construir_automatizacion.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from construir_legales import BASE, EMAIL, RAIZ, WA, formulario, pie, FORM_ES, FORM_PT, FORM_EN
from circuitos import CSS, circuito, cifras, embudo

# Medido el 2026-12-06 (n8n guarda historial desde el 04-12: el promedio diario usa esos 2,37 días, no 30).
MEDIDO = {
    "fecha": "2026-12-06", "circuitos": 38, "ejecuciones": 10_239, "dias": 2.37, "exitosas": 10_237,
    "alertas_crudas": 108_579, "avisos": 13, "pruebas": 2, "semana": ("2026-11-29", "2026-12-06"),
    "dominios_en_listas": 6_000, "bots_whatsapp": 2,
}
POR_DIA = round(MEDIDO["ejecuciones"] / MEDIDO["dias"] / 100) * 100
EXITO = MEDIDO["exitosas"] / MEDIDO["ejecuciones"] * 100


def n(x, lang):
    s = f"{x:,}".replace(",", "." if lang in ("es", "pt") else ",")
    return s


def pct(x, lang):
    s = f"{x:.2f}"
    return s.replace(".", ",") if lang in ("es", "pt") else s


def wa(lang):
    txt = {"es": "Hola WIQON, quiero automatizar algo en mi negocio.",
           "pt": "Olá WIQON, quero automatizar algo no meu negócio.",
           "en": "Hi WIQON, I'd like to automate something in my business."}[lang]
    from urllib.parse import quote
    return f"{WA}?text={quote(txt)}"


T = {
    "es": dict(
        h1="Automatización y datos",
        intro="Armamos circuitos que trabajan solos: juntan datos, deciden con reglas claras, te avisan y, cuando algo importa, <strong>esperan tu aprobación</strong>. No son ejemplos de manual: son los mismos que usamos todos los días en WIQON.",
        c=[("Circuitos funcionando hoy", "circuitos"), ("tareas por día, en promedio", "por_dia"), ("terminan sin error", "exito")],
        nota="Medido el {fecha} en nuestros propios sistemas. El promedio diario usa los últimos {dias} días con historial.",
        ley=dict(paso="paso automático", humano="decide una persona"),
        casos_h="Cuatro circuitos que usamos todos los días",
        casos=[
            ("Atención por WhatsApp, las 24 horas",
             "Responde al instante y, cuando hace falta, pasa la conversación a una persona.",
             [("chat", "Cliente escribe", "a cualquier hora", ""), ("humano", "Una persona", "toma los casos delicados", "h"),
              ("aviso", "Consulta resuelta", "sin esperas", "f")],
             ("2", "negocios atendidos así hoy, en español y portugués")),
            ("Alertas que no te vuelven loco",
             "Mira todo el tiempo y solo te escribe cuando algo merece tu atención.",
             [("sensor", "Vigila", "día y noche", ""), ("filtro", "Descarta el ruido", "", ""),
              ("aviso", "Te avisa", "solo lo importante", "f")], None),
            ("Publicación en redes con aprobación",
             "Prepara las piezas y las publica en cada red cuando vos decís que sí.",
             [("video", "Prepara la pieza", "imagen o video", ""), ("humano", "Vos aprobás", "un toque", "h"),
              ("redes", "Se publica", "en todas tus redes", "f")], None),
            ("Datos siempre al día",
             "Si un dato se atrasa, lo marca y avisa, en vez de mostrar algo viejo como si fuera nuevo.",
             [("datos", "Fuentes públicas", "", ""), ("reloj", "Control de frescura", "", ""),
              ("globo", "Tu página o panel", "con su estado a la vista", "f")], None),
        ],
        emb_h="El filtro, en números reales",
        emb_p="Una semana de nuestro sensor de red ({d0} a {d1}):",
        emb=["alertas registradas por el sensor", "avisos que llegaron al celular (incluye {p} pruebas nuestras)"],
        ofrece_h="Qué podemos automatizar para vos",
        ofrece=["Atención y ventas por WhatsApp, con paso a una persona cuando hace falta.",
                "Avisos de stock, precios, cobros recibidos o cualquier dato que hoy revisás a mano.",
                "Reportes diarios o semanales que llegan solos a tu celular o correo.",
                "Publicación en redes con calendario y aprobación.",
                "Formularios que cargan una planilla, avisan y responden.",
                "Monitoreo de tu sitio y tus sistemas, con alertas filtradas."],
        reglas_h="Cómo lo hacemos",
        reglas=["<strong>Aprobación humana</strong> en todo lo que sale hacia clientes o mueve dinero.",
                "<strong>Cada circuito avisa si falla</strong>: nada se rompe en silencio.",
                "<strong>Tus datos son tuyos:</strong> no los vendemos ni los usamos para otra cosa.",
                "<strong>Medimos el resultado</strong>: cuántas tareas hace y cuánto tiempo te ahorra, con números."],
        pasos_h="Cómo empezamos",
        pasos=["Nos contás qué tarea repetitiva te quita tiempo.", "Te proponemos el circuito y el presupuesto, sin costo.",
               "Lo dejamos funcionando, medido y documentado."],
        precio="Presupuesto sin costo. El precio depende de cuántos pasos y servicios conecta el circuito.",
        cta="Contanos qué querés automatizar", form="O escribinos por el formulario:",
        titulo="Automatización y datos · WIQON",
        desc="Circuitos que trabajan solos y esperan tu aprobación cuando importa: WhatsApp, alertas, redes y datos. Con cifras reales de los que usamos todos los días."),
    "pt": dict(
        h1="Automação e dados",
        intro="Montamos circuitos que trabalham sozinhos: juntam dados, decidem com regras claras, avisam você e, quando algo importa, <strong>esperam a sua aprovação</strong>. Não são exemplos de manual: são os mesmos que usamos todos os dias na WIQON.",
        c=[("Circuitos funcionando hoje", "circuitos"), ("tarefas por dia, em média", "por_dia"), ("terminam sem erro", "exito")],
        nota="Medido em {fecha} nos nossos próprios sistemas. A média diária usa os últimos {dias} dias com histórico.",
        ley=dict(paso="passo automático", humano="uma pessoa decide"),
        casos_h="Quatro circuitos que usamos todos os dias",
        casos=[
            ("Atendimento pelo WhatsApp, 24 horas",
             "Responde na hora e, quando precisa, passa a conversa para uma pessoa.",
             [("chat", "Cliente escreve", "a qualquer hora", ""), ("humano", "Uma pessoa", "assume os casos delicados", "h"),
              ("aviso", "Dúvida resolvida", "sem espera", "f")],
             ("2", "negócios atendidos assim hoje, em espanhol e português")),
            ("Alertas que não deixam você louco",
             "Observa o tempo todo e só escreve quando algo merece sua atenção.",
             [("sensor", "Vigia", "dia e noite", ""), ("filtro", "Descarta o ruído", "", ""),
              ("aviso", "Avisa você", "só o importante", "f")], None),
            ("Publicação nas redes com aprovação",
             "Prepara as peças e publica em cada rede quando você diz sim.",
             [("video", "Prepara a peça", "imagem ou vídeo", ""), ("humano", "Você aprova", "um toque", "h"),
              ("redes", "Publica", "em todas as suas redes", "f")], None),
            ("Dados sempre em dia",
             "Se um dado atrasa, marca e avisa, em vez de mostrar algo velho como se fosse novo.",
             [("datos", "Fontes públicas", "", ""), ("reloj", "Controle de atualização", "", ""),
              ("globo", "Sua página ou painel", "com o estado à vista", "f")], None),
        ],
        emb_h="O filtro, em números reais",
        emb_p="Uma semana do nosso sensor de rede ({d0} a {d1}):",
        emb=["alertas registrados pelo sensor", "avisos que chegaram ao celular (inclui {p} testes nossos)"],
        ofrece_h="O que podemos automatizar para você",
        ofrece=["Atendimento e vendas pelo WhatsApp, passando para uma pessoa quando precisa.",
                "Avisos de estoque, preços, pagamentos recebidos ou qualquer dado que hoje você confere à mão.",
                "Relatórios diários ou semanais que chegam sozinhos no celular ou e-mail.",
                "Publicação nas redes com calendário e aprovação.",
                "Formulários que alimentam uma planilha, avisam e respondem.",
                "Monitoramento do seu site e dos seus sistemas, com alertas filtrados."],
        reglas_h="Como fazemos",
        reglas=["<strong>Aprovação humana</strong> em tudo o que sai para clientes ou mexe com dinheiro.",
                "<strong>Cada circuito avisa se falhar</strong>: nada quebra em silêncio.",
                "<strong>Seus dados são seus:</strong> não vendemos nem usamos para outra coisa.",
                "<strong>Medimos o resultado</strong>: quantas tarefas faz e quanto tempo economiza, com números."],
        pasos_h="Como começamos",
        pasos=["Você conta qual tarefa repetitiva toma o seu tempo.", "Propomos o circuito e o orçamento, sem custo.",
               "Deixamos funcionando, medido e documentado."],
        precio="Orçamento sem custo. O preço depende de quantos passos e serviços o circuito conecta.",
        cta="Conte o que você quer automatizar", form="Ou escreva pelo formulário:",
        titulo="Automação e dados · WIQON",
        desc="Circuitos que trabalham sozinhos e esperam sua aprovação quando importa: WhatsApp, alertas, redes e dados. Com números reais dos que usamos todos os dias."),
    "en": dict(
        h1="Automation and data",
        intro="We build workflows that run on their own: they gather data, decide with clear rules, alert you and, when something matters, <strong>wait for your approval</strong>. These aren't textbook examples: they are the same ones we run every day at WIQON.",
        c=[("Workflows running today", "circuitos"), ("tasks a day, on average", "por_dia"), ("finish without errors", "exito")],
        nota="Measured on {fecha} on our own systems. The daily average uses the last {dias} days of history.",
        ley=dict(paso="automatic step", humano="a person decides"),
        casos_h="Four workflows we use every day",
        casos=[
            ("WhatsApp customer service, around the clock",
             "Answers instantly and, when needed, hands the chat over to a person.",
             [("chat", "Customer writes", "at any hour", ""), ("humano", "A person", "takes the sensitive cases", "h"),
              ("aviso", "Question solved", "no waiting", "f")],
             ("2", "businesses served this way today, in Spanish and Portuguese")),
            ("Alerts that don't drive you crazy",
             "Watches all the time and only writes to you when something deserves your attention.",
             [("sensor", "Watches", "day and night", ""), ("filtro", "Drops the noise", "", ""),
              ("aviso", "Alerts you", "only what matters", "f")], None),
            ("Social media posting with approval",
             "Prepares the pieces and posts them on each network when you say yes.",
             [("video", "Prepares the piece", "image or video", ""), ("humano", "You approve", "one tap", "h"),
              ("redes", "It's posted", "on all your networks", "f")], None),
            ("Data always up to date",
             "If a figure falls behind, it flags it and alerts you, instead of showing old data as if it were new.",
             [("datos", "Public sources", "", ""), ("reloj", "Freshness check", "", ""),
              ("globo", "Your page or dashboard", "with its status in sight", "f")], None),
        ],
        emb_h="The filter, in real numbers",
        emb_p="One week of our network sensor ({d0} to {d1}):",
        emb=["alerts recorded by the sensor", "alerts that reached the phone (includes {p} of our own tests)"],
        ofrece_h="What we can automate for you",
        ofrece=["WhatsApp service and sales, handing over to a person when needed.",
                "Alerts on stock, prices, payments received or any data you check by hand today.",
                "Daily or weekly reports that arrive on your phone or email by themselves.",
                "Social media posting with a calendar and approval.",
                "Forms that fill a spreadsheet, alert and reply.",
                "Monitoring of your website and systems, with filtered alerts."],
        reglas_h="How we do it",
        reglas=["<strong>Human approval</strong> for anything that goes out to customers or moves money.",
                "<strong>Every workflow reports its own failures</strong>: nothing breaks silently.",
                "<strong>Your data is yours:</strong> we don't sell it or use it for anything else.",
                "<strong>We measure the result</strong>: how many tasks it does and how much time it saves, in numbers."],
        pasos_h="How we start",
        pasos=["Tell us which repetitive task eats your time.", "We propose the workflow and a quote, free of charge.",
               "We leave it running, measured and documented."],
        precio="Free quote. The price depends on how many steps and services the workflow connects.",
        cta="Tell us what you want to automate", form="Or write to us through the form:",
        titulo="Automation and data · WIQON",
        desc="Workflows that run on their own and wait for your approval when it matters: WhatsApp, alerts, social media and data. With real numbers from the ones we use every day."),
}


def cuerpo(lang):
    t = T[lang]
    valores = {"circuitos": str(MEDIDO["circuitos"]), "por_dia": "≈ " + n(POR_DIA, lang), "exito": pct(EXITO, lang) + " %"}
    if lang == "en":
        valores["exito"] = pct(EXITO, lang) + "%"
    dias = (f"{MEDIDO['dias']:.2f}".replace(".", ",") if lang != "en" else f"{MEDIDO['dias']:.2f}")
    fecha = MEDIDO["fecha"]
    casos = "".join(circuito(tt, q, nodos, dato, t["ley"]) for tt, q, nodos, dato in t["casos"])
    d0, d1 = MEDIDO["semana"]
    emb = embudo([(MEDIDO["alertas_crudas"], n(MEDIDO["alertas_crudas"], lang), t["emb"][0]),
                  (MEDIDO["avisos"], n(MEDIDO["avisos"], lang), t["emb"][1].format(p=MEDIDO["pruebas"]))])
    ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    ol = lambda xs: "<ol>" + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"
    form = {"es": FORM_ES, "pt": FORM_PT, "en": FORM_EN}[lang]
    return f"""<h1>{t['h1']}</h1>
<p>{t['intro']}</p>
{CSS}
{cifras([(valores[k], txt) for txt, k in t['c']], t['nota'].format(fecha=fecha, dias=dias))}
<h2>{t['casos_h']}</h2>
{casos}
<h2>{t['emb_h']}</h2>
<p>{t['emb_p'].format(d0=d0, d1=d1)}</p>
{emb}
<h2>{t['ofrece_h']}</h2>
{ul(t['ofrece'])}
<h2>{t['reglas_h']}</h2>
<div class="trabajo">{ul(t['reglas'])}</div>
<h2>{t['pasos_h']}</h2>
{ol(t['pasos'])}
<div class="tit"><p><strong>{t['precio']}</strong></p>
<p><a class="btn p" href="{wa(lang)}" target="_blank" rel="noopener">{t['cta']}</a></p></div>
<p>{t['form']}</p>
{formulario(form)}
"""


PAGINAS = [("automatizacion", "es"), ("br/automacao", "pt"), ("en/automation", "en")]

if __name__ == "__main__":
    for ruta, lang in PAGINAS:
        r = "../" * (ruta.count("/") + 1)
        destino = RAIZ / ruta / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(BASE.format(lang={"es": "es", "pt": "pt-BR", "en": "en"}[lang], titulo=T[lang]["titulo"],
                                       desc=T[lang]["desc"], ruta=ruta + "/", r=r, inicio="../",
                                       volver={"es": "Volver a WIQON", "pt": "Voltar para a WIQON", "en": "Back to WIQON"}[lang],
                                       cuerpo=cuerpo(lang), pie=pie(lang)), encoding="utf-8", newline="\n")
        print("ok", destino.relative_to(RAIZ))
