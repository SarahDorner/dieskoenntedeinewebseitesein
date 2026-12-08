// Klick-Zähler für Anruf und WhatsApp. Zählt nur, dass geklickt wurde und auf welcher Seite.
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

// Weiche "Auto verschrotten oder Autoteile": Der Knopf "Autoteile" klappt den Bereich mit der Teile-Nummer auf.
(function () {
  var knopf = document.querySelector('[data-weiche="teile"]');
  var bereich = document.getElementById("teile");
  if (!knopf || !bereich) return;
  function zeige(offen) {
    bereich.hidden = !offen;
    knopf.setAttribute("aria-expanded", offen ? "true" : "false");
  }
  knopf.addEventListener("click", function () {
    zeige(bereich.hidden);
    if (!bereich.hidden) bereich.scrollIntoView({ block: "nearest" });
  });
  function ausAdresse() { if (location.hash === "#teile") zeige(true); }
  window.addEventListener("hashchange", ausAdresse);
  ausAdresse();
})();

// Anfrageformular von autoverwertung.de.com.
// 1) Fahrzeugart wählen: Die Kacheln oben belegen das Formular vor.
// 2) Anfrage mit Fotos an Netlify Forms senden, oder dieselben Angaben per WhatsApp schicken.
// Fotos werden im Browser verkleinert, weil Netlify pro Anfrage höchstens 8 MB annimmt.
(function () {
  var form = document.getElementById("anfrage");
  if (!form) return;

  var WHATSAPP = "https://wa.me/" + form.getAttribute("data-wa") + "?text=";
  var TEL = form.getAttribute("data-tel") || "";
  var TEL_LINK = form.getAttribute("data-tel-link") || "";
  var MAX_FOTOS = 3;
  var MAX_KANTE = 1600;             // längste Bildkante nach dem Verkleinern
  var MAX_GESAMT = 7 * 1024 * 1024; // Sicherheitsabstand zur 8-MB-Grenze
  var ARTWORT = { "PKW": "Auto", "Transporter oder Wohnmobil": "Transporter", "LKW": "LKW", "Bus": "Bus", "Baumaschine": "Gerät" };
  var art = form.querySelector("#art");
  var status = form.querySelector(".status");
  var fotoFeld = form.querySelector("#fotos");
  var sendeKnopf = form.querySelector('button[type="submit"]');

  function melde(text, fehler) {
    if (!status) return;
    status.textContent = text;
    status.className = "status" + (fehler ? " fehler" : "");
  }

  function waehle(wert, springen) {
    if (art) art.value = wert;
    document.querySelectorAll("[data-art]").forEach(function (knopf) {
      knopf.setAttribute("aria-pressed", knopf.getAttribute("data-art") === wert ? "true" : "false");
    });
    var titel = form.querySelector("[data-titel]");
    if (titel) titel.textContent = "Was ist dein " + (ARTWORT[wert] || "Fahrzeug") + " noch wert?";
    if (springen) {
      var ruhig = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      form.scrollIntoView({ behavior: ruhig ? "auto" : "smooth", block: "start" });
      var erstes = form.querySelector("#marke");
      if (erstes) setTimeout(function () { erstes.focus({ preventScroll: true }); }, 350);
    }
  }
  document.querySelectorAll("[data-art]").forEach(function (knopf) {
    knopf.addEventListener("click", function () { waehle(knopf.getAttribute("data-art"), true); });
  });
  if (art) art.addEventListener("change", function () { waehle(art.value, false); });

  function angaben() {
    var f = new FormData(form);
    var feld = function (n) { return (f.get(n) || "").toString().trim(); };
    return { art: feld("art"), marke: feld("marke"), baujahr: feld("baujahr"), zustand: feld("zustand"),
             ort: feld("ort"), name: feld("name"), telefon: feld("telefon") };
  }

  // WhatsApp: braucht nur die Fahrzeugangaben, Telefon und Fotos laufen dort über den Chat.
  var waKnopf = form.querySelector(".per-whatsapp");
  if (waKnopf) {
    waKnopf.addEventListener("click", function () {
      var a = angaben();
      if (!a.marke || !a.ort) {
        melde("Bitte trag Marke und Modell und PLZ oder Ort ein.", true);
        return;
      }
      var zeilen = [
        "Hallo, ich möchte ein Fahrzeug verkaufen.",
        "Fahrzeugart: " + a.art,
        "Marke und Modell: " + a.marke,
        "Baujahr: " + (a.baujahr || "unbekannt"),
        "Zustand: " + a.zustand,
        "Standort (PLZ / Ort): " + a.ort,
        "Bitte um ein Angebot."
      ];
      melde("WhatsApp öffnet sich mit deinen Angaben. Fotos kannst du dort direkt anhängen.", false);
      window.open(WHATSAPP + encodeURIComponent(zeilen.join("\n")), "_blank", "noopener");
    });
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
    var a = angaben();
    var dateien = fotoFeld ? Array.prototype.slice.call(fotoFeld.files, 0, MAX_FOTOS) : [];
    sendeKnopf.disabled = true;
    melde(dateien.length ? "Fotos werden vorbereitet …" : "Anfrage wird gesendet …", false);

    Promise.all(dateien.map(verkleinere)).then(function (blobs) {
      var fd = new FormData();
      fd.append("form-name", form.getAttribute("name"));
      fd.append("website", (form.querySelector('[name="website"]') || {}).value || "");
      Object.keys(a).forEach(function (k) { fd.append(k, a[k]); });
      fd.append("seite", location.pathname);
      var gesamt = 0, gesendet = 0;
      blobs.forEach(function (blob, i) {
        // Ließ sich ein Bild nicht verkleinern, das Original nehmen, wenn es klein genug ist.
        var teil = blob || (dateien[i].size < 2.5 * 1024 * 1024 ? dateien[i] : null);
        if (!teil || gesamt + teil.size > MAX_GESAMT) return;
        gesamt += teil.size;
        gesendet += 1;
        fd.append("foto" + gesendet, teil, "foto" + gesendet + ".jpg");
      });
      melde("Anfrage wird gesendet …", false);
      return fetch(new URL("./", document.baseURI), { method: "POST", body: fd }).then(function (r) {
        if (!r.ok) throw new Error("Status " + r.status);
        var weg = dateien.length - gesendet;
        form.innerHTML = "<h2>Danke, deine Anfrage ist da.</h2>" +
          '<p class="schein-sub">Wir melden uns so schnell wie möglich bei dir, meist per Anruf oder WhatsApp.</p>' +
          (weg > 0 ? '<p class="klein">' + weg + (weg === 1 ? " Foto war" : " Fotos waren") + " zu groß und wurde nicht mitgesendet. Schick es uns gern per WhatsApp.</p>" : "") +
          '<p class="eilig">Eilig? Ruf an: <a href="' + TEL_LINK + '">' + TEL + "</a></p>";
        form.scrollIntoView({ block: "nearest" });
      });
    }).catch(function () {
      sendeKnopf.disabled = false;
      melde("Das Senden hat nicht geklappt. Bitte schick uns die Anfrage per WhatsApp oder ruf an: " + TEL + ".", true);
    });
  });
})();
