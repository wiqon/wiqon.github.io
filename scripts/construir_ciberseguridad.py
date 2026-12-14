"""
WIQON Ciberseguridad: sección de servicios de revisión de seguridad para sitios y plataformas online.
  ciberseguridad/   br/ciberseguranca/
Reutiliza la plantilla, el formulario (webhook contacto-web de n8n) y el pie de construir_legales.py.
Uso:  python scripts/construir_ciberseguridad.py
"""
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from construir_legales import BASE, EMAIL, RAIZ, formulario, pie, FORM_ES
from radar_sucesos import CSS as RADAR_CSS, radar
from vigilancia_interactiva import CSS as VI_CSS, calculadora, flujo

FORM_SEG_ES = dict(FORM_ES, nombre="Nombre y empresa", mensaje="Sitio o plataforma a revisar y plan que te interesa",
                   enviar="Pedir revisión", ok="¡Pedido enviado! Te respondemos por correo en hasta 2 días hábiles.")
FORM_SEG_PT = dict(nombre="Nome e empresa", email="E-mail", mensaje="Site ou plataforma a revisar e plano de interesse",
                   enviar="Pedir revisão", idioma="pt",
                   aviso='Usamos seus dados só para responder (ver <a href="../privacidade/">política de privacidade</a>).',
                   falta="Preencha nome, um e-mail válido e a mensagem.", enviando="Enviando…",
                   ok="Pedido enviado! Respondemos por e-mail em até 2 dias úteis.",
                   error=f"Não foi possível enviar. Tente de novo ou escreva para {EMAIL}.")

LEY_PY = "https://www.bacn.gov.py/leyes-paraguayas/3777/ley-n-4439-modifica-y-amplia-varios-articulos-de-la-ley-n-116097-codigo-penal"
LEY_BR = "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12737.htm"


def preguntas(titulo, items):
    """Preguntas frecuentes visibles + su FAQPage JSON-LD, desde la misma lista."""
    html = f"<h2>{titulo}</h2>\n" + "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q, a in items)
    datos = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]}
    return html + '\n<script type="application/ld+json">' + json.dumps(datos, ensure_ascii=False) + "</script>"


CORTA_ES = """<div class="tit"><p><strong>Respuesta corta:</strong> una revisión externa de seguridad mira tu sitio como lo ve un atacante desde afuera, sin entrar ni tocar datos: certificado, cabeceras, versiones con fallas conocidas, correo (SPF, DKIM y DMARC), listas de phishing y puertos abiertos. Cuesta US$ 120 de lanzamiento (normal US$ 180) y se entrega en 3 días hábiles, con un informe en semáforo. Las pruebas activas van en la auditoría con autorización firmada (US$ 550).</p></div>"""

DATO_ES = """<p><strong>Dato propio:</strong> en 7 días (del 29/11 al 06/12/2026) nuestro propio servidor recibió <strong>17.252 intentos de adivinar contraseñas</strong> desde 109 direcciones IP distintas. Es un servidor chico y sin nada llamativo: los ataques son automáticos y prueban con todos. <small>Fuentes: registros de acceso de nuestro servidor (diciembre de 2026) y relevamiento propio en listas públicas de phishing (noviembre de 2026).</small></p>"""

TABLA_ES = """<h2>¿Qué plan me conviene?</h2>
<table>
<tr><th>Plan</th><th>Precio</th><th>Qué hace</th><th>Entrega</th></tr>
<tr><td>Vigilancia del sitio web</td><td>US$ 30 por mes</td><td>Avisos si el sitio se cae, vence el certificado, cambia la portada, aparece en listas de phishing o hay una falla nueva en lo que usás.</td><td>Continua</td></tr>
<tr><td>Vigilancia pyme</td><td>US$ 45 por mes (5 computadoras; +US$ 7 c/u)</td><td>Agente de seguridad en las computadoras + vigilancia del sitio + informe mensual.</td><td>Continua</td></tr>
<tr><td>Revisión externa</td><td>US$ 120 de lanzamiento (normal US$ 180)</td><td>Foto completa desde afuera, sin intrusión.</td><td>3 días hábiles</td></tr>
<tr><td>Puesta a punto postcuántica</td><td>US$ 190 por servidor o sitio</td><td>Cifrado híbrido NIST (ML-KEM) en sitio, API, SSH y VPN.</td><td>Verificación a los 30 días</td></tr>
<tr><td>Auditoría con autorización</td><td>US$ 550</td><td>Revisión externa + pruebas activas, sin explotar fallos ni tocar datos.</td><td>7 a 10 días hábiles</td></tr>
</table>
<p>Si es la primera vez, empezá por el <a href="../escaneo/">escaneo gratis</a> o la revisión externa. Si tu sitio tiene inicio de sesión, pagos o datos de clientes, conviene la auditoría.</p>"""

FAQ_ES = preguntas("Preguntas frecuentes", [
    ("¿Cuánto cuesta una revisión de seguridad de un sitio web?",
     "La revisión externa cuesta US$ 120 de lanzamiento (precio normal US$ 180) y se entrega en 3 días hábiles. El escaneo básico es gratis y da un semáforo en segundos."),
    ("¿Qué diferencia hay entre la revisión externa y la auditoría?",
     "La revisión externa mira solo lo que cualquiera ve desde afuera, sin intrusión. La auditoría (US$ 550, 7 a 10 días hábiles) suma escaneo activo, revisión de formularios, inicio de sesión y permisos, y del hosting y las copias de seguridad con acceso de lectura. Ninguna de las dos explota fallos ni toca datos."),
    ("¿Por qué piden una autorización firmada?",
     f"Porque entrar a sistemas ajenos sin permiso está penado: en Paraguay, la <a href=\"{LEY_PY}\" target=\"_blank\" rel=\"noopener\">Ley 4439/2011</a> incorporó al Código Penal el acceso indebido a sistemas informáticos. La autorización deja por escrito qué sitio, qué alcance y en qué fechas. Sin ella no revisamos nada."),
    ("¿Necesitan mis contraseñas?",
     "No en la revisión externa. En la puesta a punto postcuántica tu técnico puede aplicar la configuración con nuestra guía, o nos das un acceso temporal que borrás al terminar. En la auditoría pedimos acceso de lectura al hosting y al panel. El agente de la vigilancia pyme no lee documentos, correos ni contraseñas."),
    ("¿Qué hace la vigilancia pyme en mis computadoras?",
     "Instala un agente de seguridad (2 minutos por equipo) que avisa si alguien intenta entrar por fuerza bruta, si cambian archivos críticos o si hay programas con fallas conocidas (CVE). Incluye la vigilancia del sitio y un informe mensual. Se desinstala cuando quieras."),
    ("¿Mi sitio queda 100 % seguro después de la revisión?",
     "No, y desconfiá de quien lo prometa. La revisión reduce el riesgo y te dice qué queda pendiente; la auditoría incluye una segunda verificación sin costo después de que corrijas."),
])

CORTA_PT = """<div class="tit"><p><strong>Resposta curta:</strong> uma revisão externa de segurança olha o seu site como um atacante vê de fora, sem entrar nem tocar dados: certificado, cabeçalhos, versões com falhas conhecidas, e-mail (SPF, DKIM e DMARC), listas de phishing e portas abertas. Custa US$ 120 de lançamento (normal US$ 180) e é entregue em 3 dias úteis, com relatório em semáforo. Os testes ativos ficam na auditoria com autorização assinada (US$ 550).</p></div>"""

DATO_PT = """<p><strong>Dado próprio:</strong> em 7 dias (de 29/11 a 06/12/2026) o nosso próprio servidor recebeu <strong>17.252 tentativas de adivinhar senhas</strong> vindas de 109 endereços IP diferentes. É um servidor pequeno e sem nada chamativo: os ataques são automáticos e testam todo mundo. <small>Fontes: registros de acesso do nosso servidor (dezembro de 2026) e levantamento próprio em listas públicas de phishing (novembro de 2026).</small></p>"""

TABLA_PT = """<h2>Qual plano é para mim?</h2>
<table>
<tr><th>Plano</th><th>Preço</th><th>O que faz</th><th>Entrega</th></tr>
<tr><td>Monitoramento do site</td><td>US$ 30 por mês</td><td>Avisos se o site cair, o certificado vencer, a página inicial mudar, aparecer em listas de phishing ou surgir uma falha nova no que você usa.</td><td>Contínua</td></tr>
<tr><td>Monitoramento PME</td><td>US$ 45 por mês (5 computadores; +US$ 7 cada)</td><td>Agente de segurança nos computadores + monitoramento do site + relatório mensal.</td><td>Contínua</td></tr>
<tr><td>Revisão externa</td><td>US$ 120 de lançamento (normal US$ 180)</td><td>Foto completa de fora, sem intrusão.</td><td>3 dias úteis</td></tr>
<tr><td>Ajuste pós-quântico</td><td>US$ 190 por servidor ou site</td><td>Criptografia híbrida NIST (ML-KEM) em site, API, SSH e VPN.</td><td>Verificação após 30 dias</td></tr>
<tr><td>Auditoria autorizada</td><td>US$ 550</td><td>Revisão externa + testes ativos, sem explorar falhas nem tocar dados.</td><td>7 a 10 dias úteis</td></tr>
</table>
<p>Se é a primeira vez, comece pelo <a href="../escaneo/">escaneamento grátis</a> ou pela revisão externa. Se o seu site tem login, pagamentos ou dados de clientes, a auditoria é a melhor opção.</p>"""

FAQ_PT = preguntas("Perguntas frequentes", [
    ("Quanto custa uma revisão de segurança de um site?",
     "A revisão externa custa US$ 120 de lançamento (preço normal US$ 180) e é entregue em 3 dias úteis. O escaneamento básico é grátis e mostra um semáforo em segundos."),
    ("Qual a diferença entre a revisão externa e a auditoria?",
     "A revisão externa olha só o que qualquer pessoa vê de fora, sem intrusão. A auditoria (US$ 550, 7 a 10 dias úteis) soma varredura ativa, revisão de formulários, login e permissões, e da hospedagem e dos backups com acesso de leitura. Nenhuma das duas explora falhas nem toca dados."),
    ("Por que vocês pedem uma autorização assinada?",
     f"Porque invadir sistemas alheios sem permissão é crime: no Brasil, a <a href=\"{LEY_BR}\" target=\"_blank\" rel=\"noopener\">Lei 12.737/2012</a> tipificou a invasão de dispositivo informático; no Paraguai, a <a href=\"{LEY_PY}\" target=\"_blank\" rel=\"noopener\">Lei 4439/2011</a> fez o mesmo com o acesso indevido a sistemas. A autorização deixa por escrito qual site, qual escopo e em que datas. Sem ela não revisamos nada."),
    ("Vocês precisam das minhas senhas?",
     "Não na revisão externa. No ajuste pós-quântico o seu técnico pode aplicar a configuração com o nosso guia, ou você nos dá um acesso temporário que apaga no final. Na auditoria pedimos acesso de leitura à hospedagem e ao painel. O agente do monitoramento PME não lê documentos, e-mails nem senhas."),
    ("O que o monitoramento PME faz nos meus computadores?",
     "Instala um agente de segurança (2 minutos por computador) que avisa se alguém tentar entrar por força bruta, se arquivos críticos mudarem ou se houver programas com falhas conhecidas (CVE). Inclui o monitoramento do site e um relatório mensal. Pode ser desinstalado quando quiser."),
    ("O meu site fica 100 % seguro depois da revisão?",
     "Não, e desconfie de quem prometer isso. A revisão reduz o risco e diz o que fica pendente; a auditoria inclui uma segunda verificação sem custo depois que você corrigir."),
])

ES = f"""<h1>WIQON Ciberseguridad</h1>
<p>Revisamos la seguridad de sitios web y plataformas online de comercios y pymes. Te entregamos un informe claro, en lenguaje simple, con qué está mal, qué tan grave es y cómo corregirlo. Usamos el mismo método que en el laboratorio: <strong>medir y documentar, no prometer</strong>.</p>
{CORTA_ES}
{RADAR_CSS}
{radar('es')}
<p>¿Por qué ahora? En noviembre de 2026 relevamos <strong>63 sitios de empresas paraguayas (.com.py)</strong> que aparecen en listas públicas de phishing: les entraron por un WordPress o un plugin desactualizado y los usaron para alojar estafas. Casi siempre, el dueño no se había enterado.</p>
{DATO_ES}

<div class="tit"><p><strong>Probá gratis el escaneo básico.</strong> Escribí tu dominio y en segundos ves un semáforo con HTTPS, certificado, cifrado postcuántico, cabeceras, correo y listas de phishing. <a href="../escaneo/">Escanear mi sitio gratis</a>.</p></div>

<h2>Planes</h2>
{VI_CSS}
{calculadora('es')}
<div class="tit plan vig" id="plan-sitio"><p><strong>Vigilancia del sitio web · US$ 30 por mes</strong><br>Te avisamos si tu sitio se cae, si el certificado está por vencer, si cambia la portada (desfiguración), si aparece en una lista de phishing, si alguien registra un dominio parecido o si sale una vulnerabilidad nueva en lo que usás.</p></div>
<div class="tit plan vig" id="plan-pyme"><p><strong>Vigilancia pyme · US$ 45 por mes</strong> (hasta 5 computadoras; cada una extra, US$ 7)<br>Instalamos un agente de seguridad en las computadoras de tu empresa y las vigilamos desde nuestro centro de monitoreo, junto con tu sitio web.</p>
<ul>
<li>Te avisamos en el momento si alguien intenta entrar por fuerza bruta, si cambian archivos críticos del sistema o si aparecen señales de compromiso.</li>
<li>Detectamos programas con fallas conocidas (CVE) y configuraciones débiles de Windows y Linux, y te decimos cómo corregirlas.</li>
<li>Incluye todo lo de la vigilancia del sitio web.</li>
<li>Informe mensual en lenguaje simple: <a href="../descargas/informe-muestra-vigilancia-wiqon.pdf" target="_blank" rel="noopener">ver un informe de muestra (PDF)</a>.</li>
<li>Instalación de 2 minutos por equipo con un enlace propio. No lee documentos, correos ni contraseñas, y se desinstala cuando quieras.</li>
</ul>{flujo('es')}</div>
<div class="tit plan rev" id="plan-rev"><p><strong>Revisión externa · US$ 120 de lanzamiento</strong> (precio normal US$ 180)<br>Sin intrusión: miramos lo que cualquiera ve desde afuera. Entrega en 3 días hábiles.</p>
<ul>
<li>Certificado, cabeceras de seguridad, archivos y paneles expuestos.</li>
<li>Cifrado postcuántico: si tu sitio ya usa el estándar NIST (ML-KEM) que piden Google, Microsoft, Apple y otros, y cómo activarlo.</li>
<li>Versión de WordPress, plugins o framework, y vulnerabilidades conocidas (CVE).</li>
<li>Correo: SPF, DKIM y DMARC, para saber si alguien puede mandar correos en tu nombre.</li>
<li>Reputación: listas de phishing, Navegación segura de Google y dominios que imitan al tuyo.</li>
<li>Puertos abiertos del servidor.</li>
<li>Informe con semáforo (🔴 urgente, 🟡 importante, 🟢 bien) y cómo corregir cada punto.</li>
</ul></div>
<div class="tit plan rev" id="plan-pqc"><p><strong>Puesta a punto postcuántica · US$ 190 por servidor o sitio</strong><br>Activamos en tus sistemas el cifrado híbrido del estándar NIST (ML-KEM) que ya usan Google, Cloudflare y OpenSSH, sin dejar afuera a los equipos viejos. Pensado para empresas que guardan datos que deben seguir siendo secretos dentro de 5 o 10 años. <a href="../postcuantico/">Cómo funciona, con diagramas</a>.</p>
<ul>
<li>Inventario de qué cifra cada sistema: sitio web, API, acceso remoto (SSH) y VPN.</li>
<li>Configuración lista para tu servidor (nginx, Apache, OpenSSH, WireGuard), con respaldo previo y cómo volver atrás.</li>
<li>Vos elegís: tu técnico la aplica con nuestra guía (no nos das contraseñas) o la aplicamos nosotros en un horario acordado, con un acceso temporal que borrás al terminar.</li>
<li>Informe con el estado antes y después, y un plan hasta 2029.</li>
<li>Verificación sin costo a los 30 días.</li>
<li>No incluye criptomonedas: su protección depende de cambios en su propia red.</li>
</ul></div>
<div class="tit plan aud" id="plan-aud"><p><strong>Auditoría con autorización · US$ 550</strong><br>Todo lo de la revisión externa y además pruebas activas, con autorización firmada. Entrega en 7 a 10 días hábiles.</p>
<ul>
<li>Escaneo activo de vulnerabilidades del sitio y del servidor.</li>
<li>Revisión de formularios, inicio de sesión y permisos, sin explotar fallos ni tocar datos.</li>
<li>Revisión del hosting, del panel y de las copias de seguridad (con acceso de lectura).</li>
<li>Reunión de 30 minutos para explicar el informe.</li>
<li>Segunda verificación sin costo después de que corrijas.</li>
</ul></div>

{TABLA_ES}

<h2>Cómo trabajamos</h2>
<div class="trabajo"><ul>
<li><strong>Autorización por escrito</strong> antes de empezar: qué sitio, qué alcance y en qué fechas. Sin autorización no revisamos nada.</li>
<li><strong>Confidencialidad:</strong> el informe es solo para vos. No publicamos hallazgos ni nombres de clientes.</li>
<li><strong>Sin daño:</strong> no explotamos fallos, no accedemos a datos de tus clientes y no cambiamos nada en tu sitio.</li>
<li><strong>Sin promesas imposibles:</strong> ninguna revisión deja un sitio «100 % seguro». Reducimos el riesgo y te decimos qué queda pendiente.</li>
<li>Pago por adelantado en la revisión externa; 50 % al iniciar y 50 % al entregar en la puesta a punto postcuántica y en la auditoría.</li>
</ul></div>

<h2>Cómo empezamos</h2>
<ol>
<li>Nos contás qué sitio o plataforma querés revisar.</li>
<li>Te enviamos el alcance y la autorización para firmar.</li>
<li>Hacemos la revisión y te entregamos el informe con los pasos para corregir.</li>
</ol>

{FAQ_ES}

<h2>Pedir una revisión</h2>
<p>Correo: <a href="mailto:{EMAIL}?subject=Revisión%20de%20seguridad">{EMAIL}</a></p>
{formulario(FORM_SEG_ES)}
"""

PT = f"""<h1>WIQON Cibersegurança</h1>
<p>Revisamos a segurança de sites e plataformas online de lojas e pequenas empresas. Você recebe um relatório claro, em linguagem simples, com o que está errado, a gravidade e como corrigir. Usamos o mesmo método do laboratório: <strong>medir e documentar, não prometer</strong>.</p>
{CORTA_PT}
{RADAR_CSS}
{radar('pt')}
<p>Por que agora? Em novembro de 2026 levantamos <strong>63 sites de empresas paraguaias (.com.py)</strong> que aparecem em listas públicas de phishing: foram invadidos por um WordPress ou plugin desatualizado e usados para hospedar golpes. Quase sempre o dono nem sabia.</p>
{DATO_PT}

<div class="tit"><p><strong>Teste grátis o escaneamento básico.</strong> Digite seu domínio e em segundos veja um semáforo com HTTPS, certificado, criptografia pós-quântica, cabeçalhos, e-mail e listas de phishing. <a href="../escaneo/">Escanear meu site grátis</a>.</p></div>

<h2>Planos</h2>
{VI_CSS}
{calculadora('pt')}
<div class="tit plan vig" id="plan-sitio"><p><strong>Monitoramento do site · US$ 30 por mês</strong><br>Avisamos se o site cair, se o certificado estiver para vencer, se a página inicial mudar (desfiguração), se aparecer numa lista de phishing, se alguém registrar um domínio parecido ou se sair uma vulnerabilidade nova no que você usa.</p></div>
<div class="tit plan vig" id="plan-pyme"><p><strong>Monitoramento PME · US$ 45 por mês</strong> (até 5 computadores; cada adicional, US$ 7)<br>Instalamos um agente de segurança nos computadores da sua empresa e os monitoramos a partir da nossa central de monitoramento, junto com o seu site.</p>
<ul>
<li>Avisamos na hora se alguém tentar entrar por força bruta, se arquivos críticos do sistema mudarem ou se aparecerem sinais de comprometimento.</li>
<li>Detectamos programas com falhas conhecidas (CVE) e configurações fracas do Windows e do Linux, e dizemos como corrigir.</li>
<li>Inclui tudo do monitoramento do site.</li>
<li>Relatório mensal em linguagem simples: <a href="../../descargas/informe-muestra-vigilancia-wiqon.pdf" target="_blank" rel="noopener">ver um relatório de exemplo (PDF, em espanhol)</a>.</li>
<li>Instalação de 2 minutos por computador com um link próprio. Não lê documentos, e-mails nem senhas, e pode ser desinstalado quando quiser.</li>
</ul>{flujo('pt')}</div>
<div class="tit plan rev" id="plan-rev"><p><strong>Revisão externa · US$ 120 de lançamento</strong> (preço normal US$ 180)<br>Sem intrusão: olhamos o que qualquer pessoa vê de fora. Entrega em 3 dias úteis.</p>
<ul>
<li>Certificado, cabeçalhos de segurança, arquivos e painéis expostos.</li>
<li>Criptografia pós-quântica: se o seu site já usa o padrão NIST (ML-KEM) que Google, Microsoft, Apple e outras pedem, e como ativar.</li>
<li>Versão do WordPress, plugins ou framework, e vulnerabilidades conhecidas (CVE).</li>
<li>E-mail: SPF, DKIM e DMARC, para saber se alguém pode enviar e-mails em seu nome.</li>
<li>Reputação: listas de phishing, Navegação segura do Google e domínios que imitam o seu.</li>
<li>Portas abertas do servidor.</li>
<li>Relatório com semáforo (🔴 urgente, 🟡 importante, 🟢 ok) e como corrigir cada ponto.</li>
</ul></div>
<div class="tit plan rev" id="plan-pqc"><p><strong>Ajuste pós-quântico · US$ 190 por servidor ou site</strong><br>Ativamos nos seus sistemas a criptografia híbrida do padrão NIST (ML-KEM) que Google, Cloudflare e OpenSSH já usam, sem deixar de fora os equipamentos antigos. Pensado para empresas que guardam dados que precisam continuar secretos daqui a 5 ou 10 anos. <a href="../pos-quantico/">Como funciona, com diagramas</a>.</p>
<ul>
<li>Inventário do que cada sistema criptografa: site, API, acesso remoto (SSH) e VPN.</li>
<li>Configuração pronta para o seu servidor (nginx, Apache, OpenSSH, WireGuard), com backup prévio e como voltar atrás.</li>
<li>Você escolhe: o seu técnico aplica com o nosso guia (sem nos passar senhas) ou nós aplicamos em horário combinado, com um acesso temporário que você apaga no final.</li>
<li>Relatório com o estado antes e depois, e um plano até 2029.</li>
<li>Verificação sem custo após 30 dias.</li>
<li>Não inclui criptomoedas: a proteção delas depende de mudanças na própria rede.</li>
</ul></div>
<div class="tit plan aud" id="plan-aud"><p><strong>Auditoria autorizada · US$ 550</strong><br>Tudo da revisão externa e mais testes ativos, com autorização assinada. Entrega em 7 a 10 dias úteis.</p>
<ul>
<li>Varredura ativa de vulnerabilidades do site e do servidor.</li>
<li>Revisão de formulários, login e permissões, sem explorar falhas nem tocar dados.</li>
<li>Revisão da hospedagem, do painel e dos backups (com acesso de leitura).</li>
<li>Reunião de 30 minutos para explicar o relatório.</li>
<li>Segunda verificação sem custo depois que você corrigir.</li>
</ul></div>

{TABLA_PT}

<h2>Como trabalhamos</h2>
<div class="trabajo"><ul>
<li><strong>Autorização por escrito</strong> antes de começar: qual site, qual escopo e em que datas. Sem autorização não revisamos nada.</li>
<li><strong>Confidencialidade:</strong> o relatório é só seu. Não publicamos achados nem nomes de clientes.</li>
<li><strong>Sem dano:</strong> não exploramos falhas, não acessamos dados dos seus clientes e não mudamos nada no seu site.</li>
<li><strong>Sem promessas impossíveis:</strong> nenhuma revisão deixa um site «100 % seguro». Reduzimos o risco e dizemos o que fica pendente.</li>
<li>Pagamento antecipado na revisão externa; 50 % no início e 50 % na entrega no ajuste pós-quântico e na auditoria.</li>
</ul></div>

<h2>Como começamos</h2>
<ol>
<li>Você conta qual site ou plataforma quer revisar.</li>
<li>Enviamos o escopo e a autorização para assinar.</li>
<li>Fazemos a revisão e entregamos o relatório com os passos para corrigir.</li>
</ol>

{FAQ_PT}

<h2>Pedir uma revisão</h2>
<p>E-mail: <a href="mailto:{EMAIL}?subject=Revisão%20de%20segurança">{EMAIL}</a></p>
{formulario(FORM_SEG_PT)}
"""

PAGINAS = [
    ("ciberseguridad", "es", "Ciberseguridad para pymes",
     "Revisión de seguridad para sitios web y plataformas de comercios y pymes: revisión externa, auditoría con autorización y vigilancia mensual.", ES),
    ("br/ciberseguranca", "pt", "Cibersegurança para pequenas empresas",
     "Revisão de segurança para sites e plataformas de lojas e pequenas empresas: revisão externa, auditoria autorizada e monitoramento mensal.", PT),
]

if __name__ == "__main__":
    for ruta, lang, titulo, desc, cuerpo in PAGINAS:
        r = "../" * (ruta.count("/") + 1)
        destino = RAIZ / ruta / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(BASE.format(lang={"es": "es", "pt": "pt-BR"}[lang], titulo=titulo, desc=desc, ruta=ruta + "/", r=r,
                                       inicio="../", volver={"es": "Volver a WIQON", "pt": "Voltar para a WIQON"}[lang],
                                       cuerpo=cuerpo, pie=pie(lang)), encoding="utf-8")
        print("ok", destino.relative_to(RAIZ))
