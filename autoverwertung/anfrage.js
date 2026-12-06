// Entwurf autoverwertung.de.com: Fahrzeugart wählen und Anfrage per WhatsApp vorbereiten.
// In der fertigen Seite geht die Anfrage zusätzlich mit Fotos per Mail raus (wie bei auto-schrottplatz.de).
(function () {
  var form = document.getElementById("anfrage");
  if (!form) return;
  var art = form.querySelector("#art");
  var status = form.querySelector(".status");
  var WHATSAPP = "https://wa.me/" + form.getAttribute("data-wa") + "?text=";

  function waehle(wert, springen) {
    if (art) art.value = wert;
    document.querySelectorAll("[data-art]").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-art") === wert ? "true" : "false");
    });
    var titel = form.querySelector("[data-titel]");
    if (titel) titel.textContent = "Was ist dein " + (ARTWORT[wert] || "Fahrzeug") + " noch wert?";
    if (springen) {
      form.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
      var erstes = form.querySelector("#marke");
      if (erstes) setTimeout(function () { erstes.focus({ preventScroll: true }); }, 350);
    }
  }
  var ARTWORT = { "PKW": "Auto", "Transporter oder Wohnmobil": "Transporter", "LKW": "LKW", "Bus": "Bus", "Baumaschine": "Gerät" };

  document.querySelectorAll("[data-art]").forEach(function (b) {
    b.addEventListener("click", function () { waehle(b.getAttribute("data-art"), true); });
  });
  if (art) art.addEventListener("change", function () { waehle(art.value, false); });

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var f = function (n) { var e = form.elements[n]; return e && e.value ? String(e.value).trim() : ""; };
    var zeilen = [
      "Hallo, ich möchte ein Fahrzeug verkaufen.",
      "Fahrzeugart: " + f("art"),
      "Marke und Modell: " + f("marke"),
      f("baujahr") ? "Baujahr: " + f("baujahr") : "",
      "Zustand: " + f("zustand"),
      "Standort: " + f("ort"),
      f("name") ? "Name: " + f("name") : "",
      "Telefon: " + f("telefon")
    ].filter(Boolean);
    if (status) status.textContent = "WhatsApp öffnet sich mit deinen Angaben. Fotos kannst du dort direkt anhängen.";
    window.open(WHATSAPP + encodeURIComponent(zeilen.join("\n")), "_blank", "noopener");
  });
})();
