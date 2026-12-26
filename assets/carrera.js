/* La carrera (portada): al mover el puntero, el dedo o las flechas del teclado, muestra cuánto valían US$ 10.000 en cada estrategia ese día.
   Las curvas ya vienen dibujadas desde el build; acá solo se agrega el recorrido. */
(function () {
  "use strict";
  var caja = document.getElementById("carrera"), crudo = document.getElementById("carrera-datos");
  if (!caja || !crudo) return;
  var d = JSON.parse(crudo.textContent), n = d.f.length - 1;
  var rango = caja.querySelector(".ca-rango"), cursor = caja.querySelector(".ca-cursor"), fecha = document.getElementById("ca-fecha");
  var en = document.documentElement.lang.toLowerCase().indexOf("en") === 0;
  var fmt = new Intl.NumberFormat(en ? "en-US" : "de-DE", { maximumFractionDigits: 0 });
  var celdas = {}, puntos = {};
  Object.keys(d.s).forEach(function (k) {
    celdas[k] = document.querySelector('.ca-filas [data-k="' + k + '"]');
    var p = document.createElement("i"); p.className = "ca-p ca-" + k; cursor.appendChild(p); puntos[k] = p;
  });
  function ver(i) {
    var f = en ? d.f[i] : d.f[i].split("-").reverse().join("/");
    fecha.textContent = f; rango.setAttribute("aria-valuetext", f);
    cursor.hidden = i === n; cursor.style.left = (i / n * 100) + "%";
    Object.keys(d.s).forEach(function (k) {
      var v = d.s[k][i];
      celdas[k].textContent = "US$ " + fmt.format(v);
      puntos[k].style.top = ((1 - (Math.log10(Math.max(v, 1000)) - d.min) / (d.max - d.min)) * 100) + "%";
    });
  }
  function ir(ev) {
    var r = rango.getBoundingClientRect(), i = Math.round(Math.min(1, Math.max(0, (ev.clientX - r.left) / r.width)) * n);
    rango.value = i; ver(i);
  }
  rango.addEventListener("input", function () { ver(+rango.value); });
  rango.addEventListener("pointermove", function (ev) { if (ev.pointerType === "mouse") ir(ev); });
  rango.addEventListener("pointerleave", function (ev) { if (ev.pointerType === "mouse") { rango.value = n; ver(n); } });
})();
