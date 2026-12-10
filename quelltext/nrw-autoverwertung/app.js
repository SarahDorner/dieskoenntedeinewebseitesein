// Klick-Zähler für Anruf und WhatsApp auf nrw-autoverwertung.de. Zählt nur, dass geklickt wurde und auf welcher Seite.
// Keine Cookies, keine Nummern, keine Namen. Ausgewertet wird im Netlify-Protokoll der Funktion "klick".
(function () {
  document.addEventListener("click", function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href^="tel:"],a[href^="https://wa.me"]') : null;
    if (!a) return;
    var art = a.getAttribute("href").indexOf("tel:") === 0 ? "tel" : "whatsapp";
    if (a.getAttribute("data-klick") === "teile") art = "teile-" + art; // Nummer für Autoteile getrennt zählen
    var url = "/.netlify/functions/klick?a=" + art + "&s=" + encodeURIComponent(location.pathname);
    try {
      if (navigator.sendBeacon) navigator.sendBeacon(url);
      else fetch(url, { method: "POST", keepalive: true });
    } catch (e) {}
  }, true);
})();

// Anfrageformular: sendet an Netlify Forms, Fotos werden vorher im Browser verkleinert,
// weil Netlify pro Anfrage höchstens 8 MB annimmt. Danach schickt die Funktion
// "submission-created" eine Mail an Adam.
(function () {
  var form = document.getElementById("anfrage");
  if (!form) return;

  var TEL = form.getAttribute("data-tel") || "";
  var TEL_LINK = form.getAttribute("data-tel-link") || "";
  var WA = form.getAttribute("data-wa-link") || "";
  var MAX_FOTOS = 3;
  var MAX_KANTE = 1600;
  var MAX_GESAMT = 7 * 1024 * 1024;
  var status = form.querySelector(".status");
  var fotoFeld = form.querySelector("#fotos");
  var sendeKnopf = form.querySelector('button[type="submit"]');

  function melde(text, fehler) {
    if (!status) return;
    status.textContent = text;
    status.className = "status" + (fehler ? " fehler" : "");
  }

  function verkleinere(datei) {
    return new Promise(function (fertig) {
      if (!/^image\//.test(datei.type)) { fertig(null); return; }
      var url = URL.createObjectURL(datei);
      var bild = new Image();
      bild.onload = function () {
        var faktor = Math.min(1, MAX_KANTE / Math.max(bild.width, bild.height));
        var c = document.createElement("canvas");
        c.width = Math.round(bild.width * faktor);
        c.height = Math.round(bild.height * faktor);
        c.getContext("2d").drawImage(bild, 0, 0, c.width, c.height);
        URL.revokeObjectURL(url);
        c.toBlob(function (blob) { fertig(blob); }, "image/jpeg", 0.8);
      };
      bild.onerror = function () { URL.revokeObjectURL(url); fertig(null); };
      bild.src = url;
    });
  }

  if (fotoFeld) {
    fotoFeld.addEventListener("change", function () {
      var n = fotoFeld.files.length;
      if (n > MAX_FOTOS) melde("Es werden die ersten " + MAX_FOTOS + " Fotos gesendet.", false);
      else melde(n ? n + (n === 1 ? " Foto" : " Fotos") + " ausgewählt." : "", false);
    });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var f = new FormData(form);
    var dateien = fotoFeld ? Array.prototype.slice.call(fotoFeld.files, 0, MAX_FOTOS) : [];
    sendeKnopf.disabled = true;
    melde(dateien.length ? "Fotos werden vorbereitet …" : "Anfrage wird gesendet …", false);

    Promise.all(dateien.map(verkleinere)).then(function (blobs) {
      var fd = new FormData();
      fd.append("form-name", form.getAttribute("name"));
      fd.append("website", (f.get("website") || "").toString());
      ["marke", "baujahr", "zustand", "ort", "telefon"].forEach(function (k) { fd.append(k, (f.get(k) || "").toString().trim()); });
      fd.append("seite", location.pathname);
      var gesamt = 0, gesendet = 0;
      blobs.forEach(function (blob, i) {
        var teil = blob || (dateien[i].size < 2.5 * 1024 * 1024 ? dateien[i] : null);
        if (!teil || gesamt + teil.size > MAX_GESAMT) return;
        gesamt += teil.size;
        gesendet += 1;
        fd.append("foto" + gesendet, teil, "foto" + gesendet + ".jpg");
      });
      melde("Anfrage wird gesendet …", false);
      return fetch("/", { method: "POST", body: fd }).then(function (r) {
        if (!r.ok) throw new Error("Status " + r.status);
        var weg = dateien.length - gesendet;
        form.innerHTML = "<h2>Danke, deine Anfrage ist da.</h2>" +
          '<p class="sub">Wir rufen dich so schnell wie möglich zurück.</p>' +
          (weg > 0 ? '<p class="klein">' + weg + (weg === 1 ? " Foto war" : " Fotos waren") + " zu groß und wurde nicht mitgesendet. Schick es uns gern per WhatsApp.</p>" : "") +
          '<p>Eilig? Ruf an: <a href="' + TEL_LINK + '">' + TEL + "</a></p>";
        form.scrollIntoView({ block: "nearest" });
      });
    }).catch(function () {
      sendeKnopf.disabled = false;
      melde("Das Senden hat nicht geklappt. Bitte ruf an (" + TEL + ") oder schreib uns per WhatsApp.", true);
      if (WA && status) {
        var link = document.createElement("a");
        link.href = WA;
        link.textContent = " WhatsApp öffnen";
        status.appendChild(link);
      }
    });
  });
})();
