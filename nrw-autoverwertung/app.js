// Entwurf: Das Formular öffnet WhatsApp mit den Angaben. Fertige Seite: Netlify-Formular mit Mail an Adam.
(function () {
  var form = document.getElementById("anfrage");
  if (!form) return;
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var w = function (n) { return (form.elements[n].value || "").trim(); };
    var zeilen = ["Hallo, ich möchte ein Auto verwerten lassen.", "Fahrzeug: " + w("marke")];
    if (w("baujahr")) zeilen.push("Baujahr: " + w("baujahr"));
    zeilen.push("Zustand: " + w("zustand"), "Standort: " + w("ort"), "Telefon: " + w("telefon"));
    form.querySelector(".status").textContent = "WhatsApp öffnet sich mit deinen Angaben.";
    window.open("https://wa.me/" + form.dataset.wa + "?text=" + encodeURIComponent(zeilen.join("\n")), "_blank", "noopener");
  });
})();
