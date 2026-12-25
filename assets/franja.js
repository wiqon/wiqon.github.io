/* Franja de mercado bajo la cabecera: precio, variación 24 h y minigráfico de 24 horas de las criptos principales.
   Datos públicos de Binance (data-api.binance.vision). Se actualiza cada 20 s y cada hoja de la franja lleva al panel de mercados. */
(function () {
  "use strict";
  var host = document.getElementById("franja");
  if (!host) return;
  var API = "https://data-api.binance.vision/api/v3";
  var PARES = [["BTC", "BTCUSDT"], ["ETH", "ETHUSDT"], ["SOL", "SOLUSDT"], ["XRP", "XRPUSDT"], ["BNB", "BNBUSDT"], ["DOGE", "DOGEUSDT"], ["ADA", "ADAUSDT"], ["LINK", "LINKUSDT"]];
  var lang = (document.documentElement.lang || "es").toLowerCase();
  var LOC = lang.indexOf("pt") === 0 ? "pt-BR" : lang.indexOf("en") === 0 ? "en-US" : "es-PY";
  var destino = host.getAttribute("data-destino") || "#mercado";
  var serie = {};

  function fmt(v) {
    var d = v >= 1000 ? 0 : v >= 10 ? 2 : v >= 1 ? 3 : 4;
    return "US$ " + Number(v).toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  }
  function linea(cierres) {
    if (!cierres || cierres.length < 2) return "";
    var mn = Math.min.apply(null, cierres), mx = Math.max.apply(null, cierres), r = mx - mn || 1;
    var pts = cierres.map(function (c, i) { return (i / (cierres.length - 1) * 80).toFixed(1) + "," + (22 - (c - mn) / r * 20).toFixed(1); }).join(" ");
    return '<svg viewBox="0 0 80 24" preserveAspectRatio="none" aria-hidden="true"><polyline points="' + pts + '" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></svg>';
  }
  function pintar(datos) {
    host.innerHTML = PARES.map(function (p) {
      var t = datos[p[1]];
      if (!t) return "";
      var c = +t.priceChangePercent, sube = c >= 0;
      return '<a class="fr-i ' + (sube ? "sube" : "baja") + '" href="' + destino + '" aria-label="' + p[0] + " " + fmt(+t.lastPrice) + ", " + (sube ? "+" : "") + c.toFixed(2) + '% 24 h">' +
        '<span class="fr-s">' + p[0] + '</span><span class="fr-p">' + fmt(+t.lastPrice) + '</span>' +
        '<span class="fr-c">' + (sube ? "▲ +" : "▼ ") + c.toFixed(2).replace(".", LOC === "en-US" ? "." : ",") + '%</span>' +
        '<span class="fr-g">' + linea(serie[p[1]]) + '</span></a>';
    }).join("");
    host.classList.add("lista");
  }
  function cargar() {
    var simbolos = encodeURIComponent(JSON.stringify(PARES.map(function (p) { return p[1]; })));
    return fetch(API + "/ticker/24hr?symbols=" + simbolos).then(function (r) { return r.json(); }).then(function (a) {
      var d = {}; a.forEach(function (t) { d[t.symbol] = t; }); pintar(d);
      window.WIQON_FRANJA = d;
    }).catch(function () { host.classList.remove("lista"); });
  }
  // minigráficos: 24 velas de 1 h por par (una sola vez; el precio sí se refresca)
  Promise.all(PARES.map(function (p) {
    return fetch(API + "/klines?symbol=" + p[1] + "&interval=1h&limit=24").then(function (r) { return r.json(); })
      .then(function (k) { serie[p[1]] = k.map(function (v) { return +v[4]; }); }).catch(function () {});
  })).then(cargar);
  cargar();
  setInterval(function () { if (!document.hidden) cargar(); }, 20000);
})();
