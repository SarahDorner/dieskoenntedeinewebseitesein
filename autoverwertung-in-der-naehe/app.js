/* autoverwertung-in-der-naehe.de: Bühne mit einfahrenden Autos, Ort aus der Adresse, Kontaktleiste. */
(function () {
  "use strict";
  var doc = document;

  // Ort aus der Adresse, zum Beispiel ?ort=Krefeld aus einer Google-Anzeige. Wird nur angezeigt, nicht gespeichert.
  var ort = null;
  try {
    var roh = new URLSearchParams(window.location.search).get("ort");
    if (roh) {
      roh = roh.replace(/\+/g, " ").replace(/\s+/g, " ").trim();
      if (/^[A-Za-zÄÖÜäöüßÀ-ÿ .'()\-]{2,32}$/.test(roh)) ort = roh.charAt(0).toUpperCase() + roh.slice(1);
    }
  } catch (e) { ort = null; }
  if (ort) {
    [].forEach.call(doc.querySelectorAll("[data-ort-satz]"), function (el) {
      el.textContent = el.getAttribute("data-ort-satz").replace("{ort}", ort);
    });
  }

  var szene = doc.querySelector(".szene");
  if (szene) buehne();

  function buehne() {
    var autos = [].slice.call(szene.querySelectorAll(".auto"));
    var typen = [].slice.call(doc.querySelectorAll(".typ"));
    var wort = szene.querySelector(".wort");
    var schild = doc.querySelector(".ortsschild");
    var name = doc.querySelector(".ortsschild-name");
    var wahl = doc.querySelector(".wahl");
    var pause = doc.querySelector(".pause");
    var ansage = doc.getElementById("ansage");
    var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var jetzt = 0, zug = 0, uhr = null;
    var spielt = !ruhig, sichtbar = true, drueber = false;

    autos.forEach(function (a) { a.hidden = false; });

    function setzeName(t, sofort) {
      if (sofort) { name.textContent = t; name.style.setProperty("--m", t.length); return; }
      schild.classList.add("wechsel");
      setTimeout(function () {
        name.textContent = t;
        name.style.setProperty("--m", t.length);
        schild.classList.remove("wechsel");
      }, 240);
    }
    function setzeWort(t) {
      wort.classList.add("wechsel");
      setTimeout(function () {
        wort.textContent = t;
        szene.style.setProperty("--n", t.length);
        wort.classList.remove("wechsel");
      }, 330);
    }
    function bereitstellen(a) {
      a.classList.add("ohne");
      a.classList.remove("weg", "da", "steht", "faehrt");
      void a.offsetWidth;
      a.classList.remove("ohne");
    }
    function einfahren(a, z, warten) {
      setTimeout(function () {
        if (a._z !== z) return;
        a.classList.add("da", "faehrt");
        setTimeout(function () {
          if (a._z !== z) return;
          a.classList.remove("faehrt");
          a.classList.add("steht");
        }, ruhig ? 0 : 1120);
      }, warten);
    }

    function zeige(n, vomNutzer) {
      if (n === jetzt) return;
      var alt = autos[jetzt], neu = autos[n], z = ++zug;
      jetzt = n;
      alt._z = z;
      alt.classList.remove("da", "steht");
      alt.classList.add("weg", "faehrt");
      setTimeout(function () { if (alt._z === z) bereitstellen(alt); }, ruhig ? 420 : 900);
      neu._z = z;
      bereitstellen(neu);
      einfahren(neu, z, ruhig ? 0 : 260);
      setzeWort(neu.getAttribute("data-wort"));
      setzeName(ort || neu.getAttribute("data-ort"));
      typen.forEach(function (b, i) { b.setAttribute("aria-pressed", i === n ? "true" : "false"); });
      if (vomNutzer) ansage.textContent = neu.getAttribute("aria-label") + ". Auch das kaufen wir.";
    }

    function plane() {
      clearTimeout(uhr);
      if (spielt && sichtbar && !drueber && !doc.hidden) {
        uhr = setTimeout(function () { zeige((jetzt + 1) % autos.length, false); plane(); }, 4600);
      }
    }
    function pauseZeigen() {
      pause.setAttribute("data-spielt", spielt ? "ja" : "nein");
      pause.setAttribute("aria-label", spielt ? "Wechsel anhalten" : "Wechsel fortsetzen");
      pause.querySelector(".pause-text").textContent = spielt ? "Anhalten" : "Weiter";
    }

    typen.forEach(function (b, i) {
      b.addEventListener("click", function () {
        spielt = false;
        pauseZeigen();
        plane();
        zeige(i, true);
      });
    });
    if (!ruhig) {
      pause.hidden = false;
      pauseZeigen();
      pause.addEventListener("click", function () {
        spielt = !spielt;
        pauseZeigen();
        if (spielt) zeige((jetzt + 1) % autos.length, false);
        plane();
      });
    }
    [szene, wahl].forEach(function (el) {
      el.addEventListener("mouseenter", function () { drueber = true; plane(); });
      el.addEventListener("mouseleave", function () { drueber = false; plane(); });
    });
    wahl.addEventListener("focusin", function () { drueber = true; plane(); });
    wahl.addEventListener("focusout", function () { drueber = false; plane(); });
    doc.addEventListener("visibilitychange", plane);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (eintraege) {
        sichtbar = eintraege[0].isIntersecting;
        plane();
      }, { threshold: 0.25 }).observe(szene);
    }

    if (ort) setzeName(ort, true);
    // Auftakt: das erste Auto fährt beim Laden ein
    if (!ruhig) {
      var erstes = autos[0];
      erstes._z = ++zug;
      bereitstellen(erstes);
      einfahren(erstes, zug, 380);
    }
    plane();
  }

  // Kontaktleiste auf dem Handy, sobald die Knöpfe oben aus dem Bild sind
  var leiste = doc.querySelector(".leiste");
  var oben = doc.querySelector(".held-knoepfe");
  if (leiste && oben && "IntersectionObserver" in window) {
    new IntersectionObserver(function (eintraege) {
      var e = eintraege[0];
      leiste.classList.toggle("zeigen", !e.isIntersecting && e.boundingClientRect.top < 0);
    }).observe(oben);
  }
})();
