/* Asistente guiado de WIQON (dic-2026). Sin IA y sin datos: no guarda ni envía lo que el visitante elige.
   Un árbol de preguntas con botones que recomienda el servicio, muestra el precio publicado y lleva a su página
   o a WhatsApp. Idioma según <html lang>. Rutas relativas a la raíz del sitio, deducida de la URL de este script. */
(function () {
  "use strict";
  if (window.__wiqonAsistente) return;
  window.__wiqonAsistente = true;

  var yo = document.currentScript;
  var raiz = yo ? new URL("..", yo.src).href : "/";
  var idioma = (document.documentElement.lang || "es").slice(0, 2);
  if (["es", "pt", "en"].indexOf(idioma) < 0) idioma = "es";
  var WA = "https://wa.me/595987685651?text=";

  // Rutas de cada servicio por idioma (donde no hay versión propia se usa la española)
  var R = {
    es: { escaneo: "escaneo/", ciber: "ciberseguridad/", pyme: "ciberseguridad/#plan-pyme", pqc: "postcuantico/",
          auto: "automatizacion/", audit: "auditoria-bots/", lab: "laboratorio/", libro: "libro/",
          token: "laboratorio/vale-agm/", shield: "shield/", shieldc: "shield/#comprar", mercado: "#mercado" },
    pt: { escaneo: "br/escaneo/", ciber: "br/ciberseguranca/", pyme: "br/ciberseguranca/#plan-pyme", pqc: "br/pos-quantico/",
          auto: "br/automacao/", audit: "br/auditoria-robos/", lab: "br/laboratorio/", libro: "br/livro/",
          token: "laboratorio/vale-agm/", shield: "br/#shield", shieldc: "br/#shield", mercado: "br/#mercado" },
    en: { escaneo: "escaneo/", ciber: "ciberseguridad/", pyme: "ciberseguridad/#plan-pyme", pqc: "en/post-quantum/",
          auto: "en/automation/", audit: "en/bot-audit/", lab: "en/lab/", libro: "en/book/",
          token: "laboratorio/vale-agm/", shield: "en/shield/", shieldc: "en/shield/#comprar" }
  }[idioma];

  var T = {
    es: {
      boton: "¿Te ayudo a elegir?", titulo: "Asistente WIQON", cerrar: "Cerrar", volver: "← Volver", inicio: "Empezar de nuevo",
      nota: "Asistente guiado: no usa IA ni guarda lo que elegís.",
      hola: "Hola. ¿Qué te trae por WIQON?",
      o: [["mercado", "🪙 Ver precios y datos del mercado cripto"],
          ["aprender", "📈 Aprender trading con datos reales"], ["bot", "🤖 Evaluar un bot o estrategia de trading"],
          ["inv", "📉 Proteger mi bitcoin de las caídas grandes"], ["seg", "🛡️ Proteger mi sitio o mi empresa"],
          ["auto", "⚙️ Automatizar tareas de mi negocio"], ["token", "🏪 Vales, garantías o puntos para mi comercio"],
          ["humano", "💬 Hablar con una persona"]],
      seg: "¿Qué te preocupa?",
      so: [["seg_sitio", "Saber si mi sitio es seguro"], ["seg_pc", "Vigilar las computadoras de mi empresa"],
           ["seg_hack", "Mi sitio fue hackeado o reparte estafas"], ["seg_pqc", "Datos que deben seguir secretos por años"]],
      r: {
        seg_sitio: ["Empezá por el escaneo gratis: en segundos ves un semáforo de tu sitio. Si querés el informe completo con cómo corregir cada punto, está la revisión externa.",
                    "Escaneo gratis · revisión externa US$ 120", [["Escanear mi sitio gratis", "escaneo"], ["Ver planes", "ciber"]]],
        seg_pc: ["Te conviene la vigilancia pyme: un agente en cada computadora y te avisamos si pasa algo grave.",
                 "US$ 45 por mes, hasta 5 computadoras", [["Ver el plan", "pyme"]]],
        seg_hack: ["Eso hay que verlo cuanto antes. Escribinos y lo revisamos con vos; después conviene una revisión externa para cerrar la puerta de entrada.",
                   "Revisión externa US$ 120", [["Hablar ahora por WhatsApp", "wa:Hola WIQON, creo que mi sitio fue hackeado."], ["Ver Ciberseguridad", "ciber"]]],
        seg_pqc: ["Te sirve la puesta a punto postcuántica: el cifrado del estándar NIST que protege lo que guardás hoy de las computadoras cuánticas de mañana.",
                  "US$ 190 por servidor o sitio", [["Ver cómo funciona", "pqc"]]],
        auto: ["Armamos circuitos que trabajan solos y esperan tu aprobación cuando importa. Mirá los que usamos todos los días, con números reales.",
               "Presupuesto gratis", [["Ver circuitos reales", "auto"], ["Contar mi caso por WhatsApp", "wa:Hola WIQON, quiero automatizar algo en mi negocio."]]],
        inv: ["WIQON Shield, para MetaTrader 5, sale de BTC cuando se rompe la tendencia y vuelve cuando retoma. Con costos reales de broker (2022–2026), la caída máxima fue 39 % contra 67 % de mantener. No garantiza ganancias.",
              "Demo gratis · licencia desde USD 59/año · pago automático con USDT", [["Comprar con USDT", "shieldc"], ["Ver resultados y demo gratis", "shield"]]],
        bot: ["Antes de pagarle a un bot, medimos si de verdad gana: con costos reales y contra comprar y mantener.",
              "Auditoría desde USD 80", [["Ver la auditoría", "audit"], ["Ver el laboratorio", "lab"]]],
        aprender: ["En el laboratorio ves más de 20 estrategias probadas con costos reales, gratis y sin registro. El libro explica cómo distinguir una estrategia real de una racha.",
                   "Laboratorio gratis · libro USD 9,99", [["Ver el laboratorio", "lab"], ["Ver el libro", "libro"]]],
        mercado: ["Mirá en vivo el precio de Bitcoin y otras criptos, acciones, divisas y el flujo de compras y ventas en Binance, sin crear cuenta.",
                  "Datos gratis, en vivo", [["Ver el mercado en vivo", "mercado"]]],
        token: ["Tokenizamos vales, garantías y puntos de tu comercio en blockchain, dentro de lo que permite la Ley 7572.",
                "Presupuesto gratis", [["Ver cómo funciona", "token"]]],
        humano: ["Escribinos por WhatsApp y te responde una persona.", "", [["Abrir WhatsApp", "wa:Hola WIQON, quiero hacer una consulta."]]]
      }
    , mercado: "en/#mercado" },
    pt: {
      boton: "Posso ajudar a escolher?", titulo: "Assistente WIQON", cerrar: "Fechar", volver: "← Voltar", inicio: "Começar de novo",
      nota: "Assistente guiado: não usa IA nem guarda o que você escolhe.",
      hola: "Olá. O que traz você à WIQON?",
      o: [["mercado", "🪙 Ver preços e dados do mercado cripto"],
          ["aprender", "📈 Aprender trading com dados reais"], ["bot", "🤖 Avaliar um robô ou estratégia de trading"],
          ["inv", "📉 Proteger meu bitcoin das quedas grandes"], ["seg", "🛡️ Proteger meu site ou minha empresa"],
          ["auto", "⚙️ Automatizar tarefas do meu negócio"], ["token", "🏪 Vales, garantias ou pontos para minha loja"],
          ["humano", "💬 Falar com uma pessoa"]],
      seg: "O que preocupa você?",
      so: [["seg_sitio", "Saber se meu site é seguro"], ["seg_pc", "Monitorar os computadores da empresa"],
           ["seg_hack", "Meu site foi invadido ou espalha golpes"], ["seg_pqc", "Dados que precisam continuar secretos por anos"]],
      r: {
        seg_sitio: ["Comece pelo escaneamento grátis: em segundos você vê um semáforo do seu site. Se quiser o relatório completo com como corrigir cada ponto, existe a revisão externa.",
                    "Escaneamento grátis · revisão externa US$ 120", [["Escanear meu site grátis", "escaneo"], ["Ver planos", "ciber"]]],
        seg_pc: ["O ideal é o monitoramento PME: um agente em cada computador e avisamos se algo grave acontecer.",
                 "US$ 45 por mês, até 5 computadores", [["Ver o plano", "pyme"]]],
        seg_hack: ["Isso precisa ser visto o quanto antes. Escreva para nós e revisamos com você; depois vale uma revisão externa para fechar a porta de entrada.",
                   "Revisão externa US$ 120", [["Falar agora pelo WhatsApp", "wa:Olá WIQON, acho que meu site foi invadido."], ["Ver Cibersegurança", "ciber"]]],
        seg_pqc: ["Serve o ajuste pós-quântico: a criptografia do padrão NIST que protege o que você guarda hoje dos computadores quânticos de amanhã.",
                  "US$ 190 por servidor ou site", [["Ver como funciona", "pqc"]]],
        auto: ["Montamos circuitos que trabalham sozinhos e esperam sua aprovação quando importa. Veja os que usamos todos os dias, com números reais.",
               "Orçamento sem custo", [["Ver circuitos reais", "auto"], ["Contar meu caso pelo WhatsApp", "wa:Olá WIQON, quero automatizar algo no meu negócio."]]],
        inv: ["O WIQON Shield, para MetaTrader 5, sai do BTC quando a tendência quebra e volta quando ela retoma. No Brasil ainda não está à venda (consulta jurídica em andamento), mas a demo é grátis.",
              "Demo grátis · lista de espera", [["Entrar na lista de espera", "shieldc"]]],
        bot: ["Antes de pagar um robô, medimos se ele ganha de verdade: com custos reais e contra comprar e segurar.",
              "Auditoria a partir de USD 80", [["Ver a auditoria", "audit"], ["Ver o laboratório", "lab"]]],
        aprender: ["No laboratório você vê mais de 20 estratégias testadas com custos reais, grátis com sua conta. O livro explica como distinguir uma estratégia real de uma sequência de sorte.",
                   "Laboratório grátis · livro USD 9,99", [["Ver o laboratório", "lab"], ["Ver o livro", "libro"]]],
        mercado: ["Veja ao vivo o preço do Bitcoin e de outras criptos, ações, moedas e o fluxo de compras e vendas na Binance, sem criar conta.",
                  "Dados grátis, ao vivo", [["Ver o mercado ao vivo", "mercado"]]],
        token: ["Tokenizamos vales, garantias e pontos da sua loja em blockchain.",
                "Orçamento sem custo", [["Ver como funciona", "token"]]],
        humano: ["Escreva pelo WhatsApp e uma pessoa responde.", "", [["Abrir WhatsApp", "wa:Olá WIQON, quero fazer uma consulta."]]]
      }
    },
    en: {
      boton: "Need help choosing?", titulo: "WIQON assistant", cerrar: "Close", volver: "← Back", inicio: "Start over",
      nota: "Guided assistant: no AI, and nothing you choose is stored.",
      hola: "Hi. What brings you to WIQON?",
      o: [["mercado", "🪙 See crypto prices and market data"],
          ["aprender", "📈 Learn trading with real data"], ["bot", "🤖 Evaluate a trading bot or strategy"],
          ["inv", "📉 Protect my bitcoin from big drops"], ["seg", "🛡️ Protect my website or business"],
          ["auto", "⚙️ Automate tasks in my business"], ["token", "🏪 Vouchers, warranties or points for my store"],
          ["humano", "💬 Talk to a person"]],
      seg: "What worries you?",
      so: [["seg_sitio", "Find out if my website is secure"], ["seg_pc", "Monitor my company's computers"],
           ["seg_hack", "My site was hacked or is spreading scams"], ["seg_pqc", "Data that must stay secret for years"]],
      r: {
        seg_sitio: ["Start with the free scan: in seconds you get a traffic light for your site. For the full report with how to fix each point, there's the external review.",
                    "Free scan · external review US$ 120", [["Scan my site for free", "escaneo"], ["See plans", "ciber"]]],
        seg_pc: ["The SME monitoring plan fits: an agent on each computer, and we alert you if something serious happens.",
                 "US$ 45 a month, up to 5 computers", [["See the plan", "pyme"]]],
        seg_hack: ["That needs a look as soon as possible. Write to us and we'll check it with you; afterwards an external review closes the way in.",
                   "External review US$ 120", [["Talk now on WhatsApp", "wa:Hi WIQON, I think my site was hacked."], ["See Cybersecurity", "ciber"]]],
        seg_pqc: ["The post-quantum tune-up fits: NIST-standard encryption that protects what you store today from tomorrow's quantum computers.",
                  "US$ 190 per server or site", [["See how it works", "pqc"]]],
        auto: ["We build workflows that run on their own and wait for your approval when it matters. See the ones we use every day, with real numbers.",
               "Free quote", [["See real workflows", "auto"], ["Tell us your case on WhatsApp", "wa:Hi WIQON, I'd like to automate something in my business."]]],
        inv: ["WIQON Shield, for MetaTrader 5, exits BTC when the trend breaks and comes back when it resumes. With real broker costs (2022–2026), the maximum drawdown was 39% versus 67% for buy and hold. It does not guarantee profits.",
              "Free demo · license from USD 59/year · automatic USDT payment", [["Buy with USDT", "shieldc"], ["See results and free demo", "shield"]]],
        bot: ["Before you pay for a bot, we measure whether it really wins: with real costs and against buy-and-hold.",
              "Audit from USD 80", [["See the audit", "audit"], ["See the lab", "lab"]]],
        aprender: ["The lab shows 20+ strategies tested with real costs, free with your account. The book explains how to tell a real strategy from a lucky streak.",
                   "Free lab · book USD 9.99", [["See the lab", "lab"], ["See the book", "libro"]]],
        mercado: ["See live Bitcoin and other crypto prices, stocks, currencies and the buy/sell flow on Binance, no account needed.",
                  "Free data, live", [["See the live market", "mercado"]]],
        token: ["We tokenize your store's vouchers, warranties and points on blockchain.",
                "Free quote", [["See how it works", "token"]]],
        humano: ["Write to us on WhatsApp and a person will answer.", "", [["Open WhatsApp", "wa:Hi WIQON, I have a question."]]]
      }
    }
  }[idioma];

  var css = [
    ".wqa-b{position:fixed;right:18px;bottom:18px;z-index:60;display:flex;align-items:center;gap:8px;padding:12px 16px;border-radius:999px;",
    "border:1px solid rgba(42,212,255,.55);background:var(--sup,#081129);color:var(--texto,#eaf3ff);font:600 .92rem var(--sans,system-ui);",
    "cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.35);transition:transform .2s ease,border-color .2s ease}",
    ".wqa-b:hover{transform:translateY(-2px);border-color:var(--cian,#2ad4ff)}",
    ".wqa-b svg{width:20px;height:20px;color:var(--cian,#2ad4ff);flex:none}",
    ".wqa-p{position:fixed;right:18px;bottom:78px;z-index:61;width:min(380px,calc(100vw - 24px));max-height:min(560px,calc(100vh - 110px));",
    "display:flex;flex-direction:column;border:1px solid var(--borde2,#1e3260);border-radius:18px;background:var(--fondo2,#050a18);",
    "color:var(--texto,#eaf3ff);box-shadow:0 24px 60px rgba(0,0,0,.45);overflow:hidden;font-family:var(--sans,system-ui)}",
    ".wqa-p[hidden]{display:none}",
    ".wqa-cab{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;border-bottom:1px solid var(--borde,#152447)}",
    ".wqa-cab b{font-size:.95rem}",
    ".wqa-x{background:none;border:0;color:var(--suave,#b4c3dd);font-size:1.4rem;line-height:1;cursor:pointer;padding:4px 8px;border-radius:8px}",
    ".wqa-cu{padding:14px;overflow:auto}",
    ".wqa-msg{margin:0 0 12px;font-size:.95rem;line-height:1.5}",
    ".wqa-pr{display:inline-block;margin:0 0 12px;padding:6px 10px;border-radius:9px;border:1px solid var(--borde2,#1e3260);font-weight:700;font-size:.9rem}",
    ".wqa-op{display:flex;flex-direction:column;gap:8px}",
    ".wqa-op button,.wqa-op a{display:block;width:100%;text-align:left;padding:11px 12px;border-radius:11px;border:1px solid var(--borde2,#1e3260);",
    "background:transparent;color:inherit;font:inherit;font-size:.92rem;cursor:pointer;text-decoration:none;box-sizing:border-box;transition:border-color .15s}",
    ".wqa-op button:hover,.wqa-op a:hover{border-color:var(--cian,#2ad4ff)}",
    ".wqa-op a.p{background:var(--cian,#2ad4ff);border-color:var(--cian,#2ad4ff);color:#04121c;font-weight:700;text-align:center}",
    ":root[data-tema=claro] .wqa-op a.p{color:#fff}",   // igual que .btn.p del sitio: en tema claro el cian es azul
    ".wqa-pie{display:flex;justify-content:space-between;gap:8px;align-items:center;padding:10px 14px;border-top:1px solid var(--borde,#152447);font-size:.76rem;color:var(--suave,#b4c3dd)}",
    ".wqa-pie button{background:none;border:0;color:var(--cian,#2ad4ff);font:inherit;cursor:pointer;padding:2px 0;white-space:nowrap}",
    ".wqa-b:focus-visible,.wqa-p button:focus-visible,.wqa-p a:focus-visible{outline:2px solid var(--cian,#2ad4ff);outline-offset:2px}",
    "@media (max-width:560px){.wqa-b span{display:none}.wqa-b{padding:5px}.wqa-p{right:12px;bottom:84px}}",
    // Mascota: cabeza oficial del robot WIQON con ojos redibujados (parpadeo + mirada) y la cabeza que se inclina
    ".wqa-av{display:block;border-radius:50%;overflow:hidden;flex:none;background:#04102e;box-shadow:0 0 0 2px rgba(42,212,255,.55)}",
    ".wqa-b .wqa-av{width:46px;height:46px}.wqa-cab .wqa-av{width:34px;height:34px}",
    ".wqa-b:has(.wqa-av){padding:5px 16px 5px 5px}",
    "@media (max-width:560px){.wqa-b:has(.wqa-av){padding:5px}.wqa-b .wqa-av{width:54px;height:54px}}",
    ".wqa-av svg{width:100%;height:100%;display:block}",
    ".wqa-cabeza{transform-box:view-box;transform-origin:538px 392px;animation:wqa-incl 7s ease-in-out infinite}",
    ".wqa-ojos{animation:wqa-mira 9s ease-in-out infinite}",
    ".wqa-ojo{transform-box:fill-box;transform-origin:50% 100%;animation:wqa-parp 4.2s infinite}",
    ".wqa-b:hover .wqa-cabeza{animation-duration:2.2s}",
    "@keyframes wqa-incl{0%,100%{transform:rotate(0)}25%{transform:rotate(-5deg)}55%{transform:rotate(4deg)}80%{transform:rotate(-1deg)}}",
    "@keyframes wqa-mira{0%,30%,100%{transform:translateX(0)}38%,50%{transform:translateX(-16px)}58%,72%{transform:translateX(14px)}80%{transform:translateX(0)}}",
    "@keyframes wqa-parp{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.12)}}",
    "@media (prefers-reduced-motion:reduce){.wqa-b{transition:none}.wqa-cabeza,.wqa-ojos,.wqa-ojo{animation:none}}"
  ].join("");

  // Coordenadas de la imagen original 1536x1024 (las mismas que usa el motor de videos de la mascota)
  var nAv = 0;
  function avatar() {
    var k = "wqa" + (++nAv);
    return '<span class="wqa-av" aria-hidden="true"><svg viewBox="296 -4 476 476" preserveAspectRatio="xMidYMid slice">' +
      '<defs><filter id="' + k + 's" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>' +
      '<filter id="' + k + 'b" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5" result="g"/>' +
      '<feMerge><feMergeNode in="g"/><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>' +
      '<g class="wqa-cabeza"><image href="' + raiz + 'assets/mascota/cabeza.webp" x="278" y="28" width="520" height="364"/>' +
      '<g fill="rgb(5,9,30)" filter="url(#' + k + 's)"><ellipse cx="489" cy="198" rx="66" ry="50"/><ellipse cx="664" cy="242" rx="54" ry="50"/></g>' +
      '<g class="wqa-ojos" filter="url(#' + k + 'b)" fill="none" stroke="#56d6ff" stroke-linecap="round">' +
      '<path class="wqa-ojo" d="M442 222 Q489 100 537 226" stroke-width="21"/>' +
      '<path class="wqa-ojo" d="M627 245 Q660 148 700 274" stroke-width="18"/></g></g></svg></span>';
  }
  var st = document.createElement("style");
  st.textContent = css;
  document.head.appendChild(st);

  var ICONO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v10H9l-5 4z"/><path d="M8 9h8M8 12h5"/></svg>';
  var b = document.createElement("button");
  b.type = "button"; b.className = "wqa-b";
  b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-controls", "wqa-p");
  b.innerHTML = avatar() + "<span>" + T.boton + "</span>";
  b.setAttribute("aria-label", T.boton);

  var p = document.createElement("div");
  p.className = "wqa-p"; p.id = "wqa-p"; p.hidden = true;
  p.setAttribute("role", "dialog"); p.setAttribute("aria-labelledby", "wqa-t");
  p.innerHTML = '<div class="wqa-cab"><span style="display:flex;align-items:center;gap:10px">' + avatar() + '<b id="wqa-t">' + T.titulo + '</b></span><button type="button" class="wqa-x" aria-label="' + T.cerrar + '">×</button></div>' +
    '<div class="wqa-cu" aria-live="polite"></div>' +
    '<div class="wqa-pie"><span>' + T.nota + '</span><button type="button" class="wqa-ini">' + T.inicio + '</button></div>';
  document.body.appendChild(p);
  document.body.appendChild(b);
  var cu = p.querySelector(".wqa-cu");
  var pila = [];

  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt) e.textContent = txt; return e; }
  function url(dest) {
    if (dest.indexOf("wa:") === 0) return WA + encodeURIComponent(dest.slice(3));
    return raiz + R[dest];
  }
  function pantalla(id) {
    cu.innerHTML = "";
    var ops = el("div", "wqa-op");
    if (id === "inicio" || id === "seg") {
      cu.appendChild(el("p", "wqa-msg", id === "inicio" ? T.hola : T.seg));
      (id === "inicio" ? T.o : T.so).forEach(function (o) {
        var x = el("button", "", o[1]); x.type = "button";
        x.addEventListener("click", function () { pila.push(id); pantalla(o[0]); });
        ops.appendChild(x);
      });
    } else {
      var r = T.r[id];
      cu.appendChild(el("p", "wqa-msg", r[0]));
      if (r[1]) cu.appendChild(el("p", "wqa-pr", r[1]));
      r[2].forEach(function (acc, k) {
        var a = el("a", k === 0 ? "p" : "", acc[0]);
        a.href = url(acc[1]);
        if (acc[1].indexOf("wa:") === 0) { a.target = "_blank"; a.rel = "noopener"; }
        ops.appendChild(a);
      });
    }
    if (pila.length) {
      var v = el("button", "", T.volver); v.type = "button";
      v.addEventListener("click", function () { pantalla(pila.pop()); });
      ops.appendChild(v);
    }
    cu.appendChild(ops);
    var primero = ops.querySelector("button,a");
    if (primero && !p.hidden) primero.focus({ preventScroll: true });
  }
  function abrir() { p.hidden = false; b.setAttribute("aria-expanded", "true"); pila = []; pantalla("inicio"); }
  function cerrar() { p.hidden = true; b.setAttribute("aria-expanded", "false"); b.focus(); }
  b.addEventListener("click", function () { if (p.hidden) abrir(); else cerrar(); });
  p.querySelector(".wqa-x").addEventListener("click", cerrar);
  p.querySelector(".wqa-ini").addEventListener("click", function () { pila = []; pantalla("inicio"); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !p.hidden) cerrar(); });
})();
