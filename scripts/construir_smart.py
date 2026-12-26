"""Política de privacidad de la app WIQON Smart (exigida por Google Play): /smart/privacidad, /br/smart/privacidade, /en/smart/privacy.
Reutiliza la plantilla legal del sitio. Correr: python scripts/construir_smart.py (después, scripts/seguridad_web.py como el resto)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from construir_legales import BASE, EMAIL, RAIZ, TITULAR, pie  # noqa: E402

FECHA = {"es": "8 de diciembre de 2026", "pt": "8 de dezembro de 2026", "en": "December 8, 2026"}

ES = f"""<p class="upd">Vigente desde el {FECHA['es']} · App <strong>WIQON Smart</strong> para Android (com.wiqonlab.celular)</p>
<p>WIQON Smart revisa la seguridad de tu celular y verifica enlaces sospechosos. Está hecha para guardar lo mínimo: casi todo pasa <strong>dentro de tu equipo</strong>.</p>
<h2>1. Lo que se queda en tu celular (no lo recibimos)</h2>
<ul>
<li><strong>Lista de apps instaladas y sus permisos.</strong> La app la usa para buscar apps espía y permisos peligrosos. La revisión se hace en el celular y la lista <strong>nunca se envía</strong> a WIQON ni a nadie.</li>
<li><strong>Estado del equipo</strong> (bloqueo de pantalla, versión de Android, depuración USB): se lee en el celular y no sale de él.</li>
<li><strong>Tu puntaje, la fecha del último análisis y los pasos de la revisión guiada</strong>: se guardan solo en el celular.</li>
<li><strong>Vigilancia 24/7</strong> (si la activás): repite la revisión una vez por día dentro del celular y te muestra una notificación. Tampoco envía nada.</li>
</ul>
<h2>2. Lo único que se envía, y solo cuando vos lo pedís</h2>
<ul>
<li><strong>«¿Es estafa?»</strong>: el enlace o el mensaje que vos elegís verificar viaja cifrado (HTTPS) a nuestro servidor. <strong>Nunca abrimos el enlace</strong>: lo comparamos con listas públicas de estafas y virus (URLhaus, urlscan, OpenPhish, Phishing.Database) y miramos la fecha de registro del dominio. <strong>No guardamos los enlaces consultados.</strong> Solo anotamos el <em>nombre del sitio</em> cuando resulta peligroso o sospechoso, para mejorar las alertas; sin datos tuyos.</li>
<li>Para evitar abusos contamos cuántas consultas llegan por dirección IP durante una hora; ese conteo se borra solo y no se asocia a vos.</li>
</ul>
<h2>3. Lo que NO hacemos</h2>
<ul><li>No pedimos registro, nombre, correo ni teléfono.</li><li>No hay publicidad ni rastreadores ni librerías de terceros dentro de la app.</li>
<li>No vendemos ni compartimos datos con nadie.</li><li>No accedemos a tus mensajes, fotos, contactos ni ubicación.</li></ul>
<h2>4. WhatsApp</h2>
<p>Si tocás «Hablar por WhatsApp», se abre WhatsApp con un mensaje ya escrito que incluye tu puntaje (por ejemplo, «46, 1 riesgo serio»). Vos decidís si lo enviás. A partir de ahí rige nuestra <a href="../../privacidad/">política de privacidad general</a> y la de WhatsApp.</p>
<h2>5. Permisos que pide la app</h2>
<ul><li><strong>Ver las apps instaladas</strong>: para la revisión de seguridad (uso permitido por Google Play para apps de seguridad).</li>
<li><strong>Internet</strong>: solo para «¿Es estafa?».</li>
<li><strong>Notificaciones</strong> y <strong>arranque del equipo</strong>: solo si activás la Vigilancia 24/7.</li></ul>
<h2>6. Menores</h2><p>La app no está dirigida a menores de 13 años y no recopila datos personales de nadie.</p>
<h2>7. Contacto y cambios</h2>
<p>Responsable: {TITULAR} (WIQON). Consultas o pedidos: <a href="mailto:{EMAIL}">{EMAIL}</a>. Si cambiamos esta política, actualizamos la fecha de arriba.</p>"""

PT = f"""<p class="upd">Em vigor desde {FECHA['pt']} · App <strong>WIQON Smart</strong> para Android (com.wiqonlab.celular)</p>
<p>O WIQON Smart verifica a segurança do seu celular e checa links suspeitos. Foi feito para guardar o mínimo: quase tudo acontece <strong>dentro do seu aparelho</strong>.</p>
<h2>1. O que fica no seu celular (não recebemos)</h2>
<ul>
<li><strong>Lista de apps instalados e suas permissões.</strong> O app a usa para procurar apps espiões e permissões perigosas. A verificação é feita no celular e a lista <strong>nunca é enviada</strong> à WIQON nem a ninguém.</li>
<li><strong>Estado do aparelho</strong> (bloqueio de tela, versão do Android, depuração USB): é lido no celular e não sai dele.</li>
<li><strong>Sua nota, a data da última análise e os passos da revisão guiada</strong>: ficam só no celular.</li>
<li><strong>Vigilância 24/7</strong> (se você ativar): repete a verificação uma vez por dia dentro do celular e mostra uma notificação. Também não envia nada.</li>
</ul>
<h2>2. O único que é enviado, e só quando você pede</h2>
<ul>
<li><strong>«É golpe?»</strong>: o link ou a mensagem que você escolhe verificar vai criptografado (HTTPS) ao nosso servidor. <strong>Nunca abrimos o link</strong>: comparamos com listas públicas de golpes e vírus (URLhaus, urlscan, OpenPhish, Phishing.Database) e olhamos a data de registro do domínio. <strong>Não guardamos os links consultados.</strong> Só anotamos o <em>nome do site</em> quando é perigoso ou suspeito, para melhorar os alertas; sem seus dados.</li>
<li>Para evitar abusos contamos quantas consultas chegam por endereço IP durante uma hora; essa contagem se apaga sozinha e não é associada a você.</li>
</ul>
<h2>3. O que NÃO fazemos</h2>
<ul><li>Não pedimos cadastro, nome, e-mail nem telefone.</li><li>Não há anúncios, rastreadores nem bibliotecas de terceiros dentro do app.</li>
<li>Não vendemos nem compartilhamos dados com ninguém.</li><li>Não acessamos suas mensagens, fotos, contatos nem localização.</li></ul>
<h2>4. WhatsApp</h2>
<p>Se você tocar em «Falar pelo WhatsApp», o WhatsApp abre com uma mensagem pronta que inclui sua nota. Você decide se envia. A partir daí vale nossa <a href="../../privacidade/">política de privacidade geral</a> e a do WhatsApp.</p>
<h2>5. Permissões do app</h2>
<ul><li><strong>Ver os apps instalados</strong>: para a verificação de segurança (uso permitido pelo Google Play para apps de segurança).</li>
<li><strong>Internet</strong>: só para «É golpe?».</li>
<li><strong>Notificações</strong> e <strong>inicialização do aparelho</strong>: só se você ativar a Vigilância 24/7.</li></ul>
<h2>6. Menores</h2><p>O app não é dirigido a menores de 13 anos e não coleta dados pessoais de ninguém.</p>
<h2>7. Contato e mudanças</h2>
<p>Responsável: {TITULAR} (WIQON). Dúvidas ou pedidos: <a href="mailto:{EMAIL}">{EMAIL}</a>. Se mudarmos esta política, atualizamos a data acima.</p>"""

EN = f"""<p class="upd">Effective {FECHA['en']} · <strong>WIQON Smart</strong> app for Android (com.wiqonlab.celular)</p>
<p>WIQON Smart checks your phone's security and verifies suspicious links. It is built to keep the minimum: almost everything happens <strong>on your device</strong>.</p>
<h2>1. What stays on your phone (we never receive it)</h2>
<ul><li><strong>The list of installed apps and their permissions</strong>, used on the device to look for stalkerware and dangerous permissions. It is <strong>never sent</strong> to WIQON or anyone else.</li>
<li><strong>Device status</strong> (screen lock, Android version, USB debugging), your score, last scan date and guided-review progress: stored only on the phone.</li>
<li><strong>24/7 Watch</strong> (if enabled) repeats the scan once a day on the device and shows a notification. Nothing is sent.</li></ul>
<h2>2. The only data sent, and only when you ask</h2>
<ul><li><strong>"Is it a scam?"</strong>: the link or message you choose to check is sent over HTTPS to our server. <strong>We never open the link</strong>; we compare it with public scam/malware lists and the domain's registration date. <strong>We do not store checked links</strong>; we only note the <em>site name</em> when it is dangerous or suspicious, without any data about you.</li>
<li>To prevent abuse we count requests per IP address for one hour; the count is deleted automatically.</li></ul>
<h2>3. What we do NOT do</h2>
<ul><li>No sign-up, name, email or phone number. No ads, trackers or third-party libraries. We do not sell or share data. No access to your messages, photos, contacts or location.</li></ul>
<h2>4. Permissions</h2>
<ul><li>Query installed apps (security review), Internet (only for the link check above), notifications and boot (only for 24/7 Watch).</li></ul>
<h2>5. Children and contact</h2>
<p>The app is not directed to children under 13 and collects no personal data. Controller: {TITULAR} (WIQON) · <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""

PAGINAS = [
    ("smart/privacidad", "es", "Privacidad de WIQON Smart", "Qué datos usa la app WIQON Smart: el escaneo queda en tu celular y no guardamos los enlaces que verificás.", ES),
    ("br/smart/privacidade", "pt", "Privacidade do WIQON Smart", "Quais dados o app WIQON Smart usa: a verificação fica no seu celular e não guardamos os links verificados.", PT),
    ("en/smart/privacy", "en", "WIQON Smart privacy policy", "What data the WIQON Smart app uses: scans stay on your phone and checked links are not stored.", EN),
]

if __name__ == "__main__":
    for ruta, lang, titulo, desc, cuerpo in PAGINAS:
        r = "../" * (ruta.count("/") + 1)
        destino = RAIZ / ruta / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        # el pie usa enlaces relativos de un nivel: en /smart/x/ hay que subir uno más
        p = pie(lang).replace('href="../', 'href="../../')
        destino.write_text(BASE.format(lang={"es": "es", "pt": "pt-BR", "en": "en"}[lang], titulo=titulo, desc=desc, ruta=ruta + "/", r=r,
                                       inicio="../../", volver={"es": "Volver a WIQON", "pt": "Voltar para a WIQON", "en": "Back to WIQON"}[lang],
                                       cuerpo=f"<h1>{titulo}</h1>\n{cuerpo}", pie=p), encoding="utf-8")
        print("ok", destino.relative_to(RAIZ))
