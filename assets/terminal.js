/* Panel «Miralo funcionando»: precio y gráfico de Bitcoin de las últimas 24 horas (Binance, datos públicos) y tiempo hasta el
   cierre de la vela diaria (00:00 UTC). El estado de la regla lo escribe vivo.js desde estado.json. */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  if (!$("terminal")) return;
  var API = "https://data-api.binance.vision/api/v3", lang = document.documentElement.lang.toLowerCase();
  var loc = lang.indexOf("en") === 0 ? "en-US" : "de-DE", inicio = null, serie = [];
  function precio(v) {
    $("t-precio").textContent = "US$ " + Math.round(v).toLocaleString(loc);
    if (!inicio) return;
    var c = (v / inicio - 1) * 100, el = $("t-cambio");
    el.textContent = (c >= 0 ? "+" : "−") + Math.abs(c).toLocaleString(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + "%";
    el.className = c >= 0 ? "sube" : "baja"; $("t-graf").className = "term-g " + el.className;
  }
  function dibujar() {
    var mn = Math.min.apply(null, serie), r = Math.max.apply(null, serie) - mn || 1, n = serie.length - 1;
    var p = serie.map(function (v, i) { return (i / n * 600).toFixed(1) + "," + (124 - (v - mn) / r * 112).toFixed(1); }).join(" ");
    $("t-graf").innerHTML = '<svg viewBox="0 0 600 130" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,130 ' + p + ' 600,130" fill="currentColor" opacity=".12"/><polyline points="' + p + '" fill="none" stroke="currentColor" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>';
  }
  function cargar() {
    fetch(API + "/klines?symbol=BTCUSDT&interval=15m&limit=96").then(function (r) { return r.json(); }).then(function (k) {
      serie = k.map(function (v) { return +v[4]; }); dibujar(); precio(serie[serie.length - 1]);
    }).catch(function () {});
    // misma referencia de 24 h que la franja de arriba, para que las dos variaciones coincidan
    fetch(API + "/ticker/24hr?symbol=BTCUSDT").then(function (r) { return r.json(); }).then(function (t) {
      inicio = +t.openPrice; precio(+t.lastPrice);
    }).catch(function () {});
  }
  cargar(); setInterval(function () { if (!document.hidden) cargar(); }, 300000);
  document.addEventListener("wiqon:btc", function (e) { if (e.detail) precio(e.detail.precio); });
  function reloj() {
    var s = 86400 - Math.floor(Date.now() / 1000) % 86400, d = function (n) { return (n < 10 ? "0" : "") + n; };
    $("t-reloj").textContent = d(Math.floor(s / 3600)) + ":" + d(Math.floor(s / 60) % 60) + ":" + d(s % 60);
  }
  reloj(); setInterval(reloj, 1000);
})();
