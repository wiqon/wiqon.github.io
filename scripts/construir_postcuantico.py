"""
WIQON · Cifrado postcuántico (dic-2026): página propia del servicio «Puesta a punto postcuántica» (US$ 190).
  postcuantico/   br/pos-quantico/   en/post-quantum/
Dos diagramas animados (el riesgo «cosechar ahora, descifrar después» y el intercambio híbrido X25519 + ML-KEM),
hechos públicos verificados con sus fuentes, y el plan. Sin afirmaciones de fechas que no se pudieron verificar
(p. ej. los plazos del NIST para retirar RSA/ECC: no se citan).
Uso:  python scripts/construir_postcuantico.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from construir_legales import BASE, EMAIL, RAIZ, WA, formulario, pie, FORM_ES, FORM_PT, FORM_EN
from circuitos import CSS, circuito, cifras

FUENTES = [("NIST · FIPS 203 (ML-KEM)", "https://csrc.nist.gov/pubs/fips/203/final"),
           ("OpenSSH · Post-Quantum Cryptography", "https://www.openssh.com/pq.html"),
           ("Cloudflare · soporte postcuántico", "https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/"),
           ("Binance · programa postcuántico (TradingView)", "https://www.tradingview.com/news/binance_news:0f14f7521094b:0-binance-plans-cold-wallet-migration-and-at-least-us-10-million-post-quantum-program/")]

T = {
    "es": dict(
        titulo="Cifrado postcuántico · WIQON",
        desc="Lo que cifrás hoy puede guardarse y abrirse dentro de unos años. Activamos el cifrado híbrido del estándar NIST (ML-KEM) en tu sitio y tus servidores: US$ 190 por servidor o sitio.",
        h1="Cifrado postcuántico",
        intro="Hoy tu sitio, tu correo y tus accesos remotos viajan cifrados. Nadie puede leerlos… todavía. El riesgo nuevo es que alguien <strong>los grabe ahora</strong> y los abra dentro de unos años, cuando existan computadoras cuánticas capaces de romper el cifrado de siempre. Se llama <strong>«cosechar ahora, descifrar después»</strong>.",
        r=("El riesgo: cosechar ahora, descifrar después", "No hace falta que la computadora cuántica exista hoy: alcanza con guardar lo que hoy viaja por internet.",
           [("candado", "Hoy", "tus datos viajan cifrados", ""), ("graba", "Alguien los graba", "sin poder leerlos todavía", "h"),
            ("reloj", "Pasan los años", "los datos siguen guardados", ""), ("cuantica", "Computadora cuántica", "abre el cifrado de siempre", "f")]),
        s=("La solución: cifrado híbrido", "Se suman dos llaves: la clásica de siempre y una nueva resistente a computadoras cuánticas. Para leer la conexión, un atacante tendría que romper las dos. Los equipos viejos siguen entrando con la clásica.",
           [("llave", "Llave clásica", "X25519, la de siempre", ""), ("llave", "Llave postcuántica", "ML-KEM (NIST FIPS 203)", ""),
            ("union", "Se combinan", "hay que romper las dos", ""), ("candado", "Conexión protegida", "hoy y dentro de años", "f")]),
        c=[("FIPS 203", "el estándar ML-KEM del NIST, publicado el 13/08/2024"), ("OpenSSH 10", "lo usa por defecto en los accesos remotos"),
           ("Chrome", "lo negocia por defecto desde fines de 2024"), ("US$ 10 M", "comprometió Binance en dic-2026 para la migración postcuántica")],
        nota="Datos públicos verificados; fuentes al pie de la página.",
        quien_h="¿Quién debería prepararse ya?",
        quien=["Empresas que guardan datos que deben seguir siendo secretos dentro de 5 o 10 años: salud, estudios jurídicos y contables, finanzas, recursos humanos.",
               "Quienes administran servidores por acceso remoto (SSH) o conectan sucursales por VPN.",
               "Plataformas que manejan documentos de identidad, contratos o historias clínicas."],
        no_h="Lo que no es",
        no=["<strong>No es alarma:</strong> no hay evidencia pública de que una computadora cuántica pueda romper estos cifrados todavía. Es preparación, como cambiar la cerradura antes de que circule la copia de la llave; urge solo para datos que tienen que seguir secretos durante años.",
            "<strong>No incluye criptomonedas:</strong> su protección depende de cambios en su propia red.",
            "<strong>No es «100 % seguro»:</strong> resuelve este riesgo; el resto de la seguridad de tu sitio sigue importando."],
        plan_h="Puesta a punto postcuántica · US$ 190 por servidor o sitio",
        plan=["Inventario de qué cifra cada sistema: sitio web, API, acceso remoto (SSH) y VPN.",
              "Configuración lista para tu servidor (nginx, Apache, OpenSSH, WireGuard), con respaldo previo y cómo volver atrás.",
              "Vos elegís: tu técnico la aplica con nuestra guía (no nos das contraseñas) o la aplicamos nosotros en un horario acordado, con un acceso temporal que borrás al terminar.",
              "Informe con el estado antes y después.", "Verificación sin costo a los 30 días.",
              "50 % al empezar y 50 % en la entrega."],
        prueba='<strong>¿Tu sitio ya lo usa?</strong> Nuestro <a href="{esc}">escaneo gratis</a> lo revisa en segundos, junto con el certificado, las cabeceras y el correo.',
        cta="Pedir la puesta a punto", form="O escribinos por el formulario:",
        fuentes="Fuentes",
        wa="Hola WIQON, me interesa la puesta a punto postcuántica.",
        form_t=dict(mensaje="Qué sitios o servidores querés preparar")),
    "pt": dict(
        titulo="Criptografia pós-quântica · WIQON",
        desc="O que você cifra hoje pode ser guardado e aberto daqui a alguns anos. Ativamos a criptografia híbrida do padrão NIST (ML-KEM) no seu site e servidores: US$ 190 por servidor ou site.",
        h1="Criptografia pós-quântica",
        intro="Hoje o seu site, o seu e-mail e os seus acessos remotos viajam cifrados. Ninguém consegue ler… ainda. O risco novo é alguém <strong>gravar agora</strong> e abrir daqui a alguns anos, quando existirem computadores quânticos capazes de quebrar a criptografia de sempre. Isso se chama <strong>«colher agora, decifrar depois»</strong>.",
        r=("O risco: colher agora, decifrar depois", "Não é preciso que o computador quântico exista hoje: basta guardar o que hoje viaja pela internet.",
           [("candado", "Hoje", "seus dados viajam cifrados", ""), ("graba", "Alguém grava", "sem conseguir ler ainda", "h"),
            ("reloj", "Os anos passam", "os dados continuam guardados", ""), ("cuantica", "Computador quântico", "abre a criptografia de sempre", "f")]),
        s=("A solução: criptografia híbrida", "Somam-se duas chaves: a clássica de sempre e uma nova, resistente a computadores quânticos. Para ler a conexão, um atacante teria que quebrar as duas. Os equipamentos antigos continuam entrando com a clássica.",
           [("llave", "Chave clássica", "X25519, a de sempre", ""), ("llave", "Chave pós-quântica", "ML-KEM (NIST FIPS 203)", ""),
            ("union", "Combinam-se", "é preciso quebrar as duas", ""), ("candado", "Conexão protegida", "hoje e daqui a anos", "f")]),
        c=[("FIPS 203", "o padrão ML-KEM do NIST, publicado em 13/08/2024"), ("OpenSSH 10", "usa por padrão nos acessos remotos"),
           ("Chrome", "negocia por padrão desde o fim de 2024"), ("US$ 10 mi", "comprometidos pela Binance em dez-2026 para a migração pós-quântica")],
        nota="Dados públicos verificados; fontes no fim da página.",
        quien_h="Quem deveria se preparar já?",
        quien=["Empresas que guardam dados que precisam continuar secretos daqui a 5 ou 10 anos: saúde, escritórios jurídicos e contábeis, finanças, RH.",
               "Quem administra servidores por acesso remoto (SSH) ou conecta filiais por VPN.",
               "Plataformas que lidam com documentos de identidade, contratos ou prontuários."],
        no_h="O que não é",
        no=["<strong>Não é alarme:</strong> não há evidência pública de que um computador quântico já consiga quebrar essas criptografias. É preparação, como trocar a fechadura antes que circule a cópia da chave; é urgente só para dados que precisam continuar secretos durante anos.",
            "<strong>Não inclui criptomoedas:</strong> a proteção delas depende de mudanças na própria rede.",
            "<strong>Não é «100 % seguro»:</strong> resolve este risco; o resto da segurança do seu site continua importando."],
        plan_h="Ajuste pós-quântico · US$ 190 por servidor ou site",
        plan=["Inventário do que cada sistema cifra: site, API, acesso remoto (SSH) e VPN.",
              "Configuração pronta para o seu servidor (nginx, Apache, OpenSSH, WireGuard), com backup prévio e como voltar atrás.",
              "Você escolhe: seu técnico aplica com o nosso guia (sem nos passar senhas) ou aplicamos nós em horário combinado, com um acesso temporário que você apaga no final.",
              "Relatório com o estado antes e depois.", "Verificação sem custo após 30 dias.",
              "50 % no início e 50 % na entrega."],
        prueba='<strong>Seu site já usa?</strong> O nosso <a href="{esc}">escaneamento grátis</a> confere em segundos, junto com o certificado, os cabeçalhos e o e-mail.',
        cta="Pedir o ajuste", form="Ou escreva pelo formulário:",
        fuentes="Fontes",
        wa="Olá WIQON, tenho interesse no ajuste pós-quântico.",
        form_t=dict(mensaje="Quais sites ou servidores você quer preparar")),
    "en": dict(
        titulo="Post-quantum encryption · WIQON",
        desc="What you encrypt today can be stored and opened in a few years. We enable NIST-standard hybrid encryption (ML-KEM) on your website and servers: US$ 190 per server or site.",
        h1="Post-quantum encryption",
        intro="Today your website, email and remote access travel encrypted. Nobody can read them… yet. The new risk is that someone <strong>records them now</strong> and opens them in a few years, once quantum computers can break today's encryption. It's called <strong>«harvest now, decrypt later»</strong>.",
        r=("The risk: harvest now, decrypt later", "The quantum computer doesn't need to exist today: it's enough to store what travels across the internet today.",
           [("candado", "Today", "your data travels encrypted", ""), ("graba", "Someone records it", "without being able to read it yet", "h"),
            ("reloj", "Years go by", "the data stays stored", ""), ("cuantica", "Quantum computer", "opens today's encryption", "f")]),
        s=("The fix: hybrid encryption", "Two keys are combined: the classic one and a new quantum-resistant one. To read the connection an attacker would have to break both. Older devices keep connecting with the classic one.",
           [("llave", "Classic key", "X25519, the usual one", ""), ("llave", "Post-quantum key", "ML-KEM (NIST FIPS 203)", ""),
            ("union", "Combined", "both must be broken", ""), ("candado", "Protected connection", "today and years from now", "f")]),
        c=[("FIPS 203", "NIST's ML-KEM standard, published on 13 Aug 2024"), ("OpenSSH 10", "uses it by default for remote access"),
           ("Chrome", "negotiates it by default since late 2024"), ("US$ 10 M", "committed by Binance in Dec-2026 to the post-quantum migration")],
        nota="Verified public facts; sources at the bottom of the page.",
        quien_h="Who should get ready now?",
        quien=["Companies that store data that must stay secret 5 or 10 years from now: health, law and accounting firms, finance, HR.",
               "Anyone managing servers over remote access (SSH) or linking branches by VPN.",
               "Platforms handling ID documents, contracts or medical records."],
        no_h="What it isn't",
        no=["<strong>It isn't a scare:</strong> there's no public evidence that a quantum computer can break this encryption yet. It's preparation, like changing the lock before copies of the key circulate; it's only urgent for data that must stay secret for years.",
            "<strong>It doesn't cover cryptocurrencies:</strong> their protection depends on changes to their own networks.",
            "<strong>It isn't «100% secure»:</strong> it solves this risk; the rest of your site's security still matters."],
        plan_h="Post-quantum tune-up · US$ 190 per server or site",
        plan=["Inventory of what each system encrypts: website, API, remote access (SSH) and VPN.",
              "Ready-to-use configuration for your server (nginx, Apache, OpenSSH, WireGuard), with a prior backup and a way back.",
              "You choose: your technician applies it with our guide (no passwords shared) or we apply it at an agreed time, with temporary access you delete afterwards.",
              "Report with the before and after.", "Free check after 30 days.", "50% upfront and 50% on delivery."],
        prueba='<strong>Does your site use it already?</strong> Our <a href="{esc}">free scan</a> checks it in seconds, along with the certificate, headers and email (in Spanish).',
        cta="Request the tune-up", form="Or write to us through the form:",
        fuentes="Sources",
        wa="Hi WIQON, I'm interested in the post-quantum tune-up.",
        form_t=dict(mensaje="Which sites or servers you want to prepare")),
}
ESCANEO = {"es": "../escaneo/", "pt": "../escaneo/", "en": "../../escaneo/"}


def cuerpo(lang):
    from urllib.parse import quote
    t = T[lang]
    ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    form = dict({"es": FORM_ES, "pt": FORM_PT, "en": FORM_EN}[lang], **t["form_t"])
    fuentes = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{nombre}</a></li>' for nombre, u in FUENTES)
    return f"""<h1>{t['h1']}</h1>
<p>{t['intro']}</p>
{CSS}
{circuito(t['r'][0], t['r'][1], t['r'][2])}
{circuito(t['s'][0], t['s'][1], t['s'][2])}
{cifras(t['c'], t['nota'])}
<div class="tit"><p>{t['prueba'].format(esc=ESCANEO[lang])}</p></div>
<h2>{t['quien_h']}</h2>
{ul(t['quien'])}
<h2>{t['no_h']}</h2>
<div class="trabajo">{ul(t['no'])}</div>
<div class="tit plan rev" id="plan-pqc"><p><strong>{t['plan_h']}</strong></p>
{ul(t['plan'])}
<p><a class="btn p" href="{WA}?text={quote(t['wa'])}" target="_blank" rel="noopener">{t['cta']}</a></p></div>
<p>{t['form']}</p>
{formulario(form)}
<h2>{t['fuentes']}</h2>
<ul class="fuentes">{fuentes}</ul>
"""


PAGINAS = [("postcuantico", "es"), ("br/pos-quantico", "pt"), ("en/post-quantum", "en")]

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
