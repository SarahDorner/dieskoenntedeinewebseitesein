#!/usr/bin/env python3
"""Baut die Landingpage für autoverwertung-in-der-naehe.de (nur Autoankauf, eine Seite).

Aufruf im Repo-Hauptordner:  python3 quelltext/autoverwertung-in-der-naehe/bauen.py
Schreibt nach /autoverwertung-in-der-naehe/ (Startseite, Impressum, Datenschutz, 404).
Vorschau: https://entwurf.snackable-ads.de/autoverwertung-in-der-naehe/
Der Ordner ist zugleich die spätere Netlify-Basis der Live-Seite (wie bei nrw-autoverwertung.de).

Vorgaben (Projekt-Doc claude/adam-domain-umzug-autoverwertung-in-der-naehe.md):
- Adam, 22.12.2026: nur eine Startseite, keine Unterseiten. Nur Ankauf, 250 bis 5.000 Euro pro Auto.
  "Wir verkaufen keine Autoteile" muss deutlich drinstehen. Suchbegriff "Autoverwertung in der Nähe".
  Die Leute sollen anrufen. Richtig schöne, besondere Seite.
- Sarah, 22.12.2026: Nummer 0152 313 444 44 mit WhatsApp-Knopf, kostenlose Abholung überall, kauft alles.
- Sarah, 27.12.2026: Anrede du.
- Adam, 28.12.2026: Der Kunde soll fühlen, dass wir in seiner Stadt sind. Keine Herkunft, keine Anreise betonen,
  Bochum nur im Impressum. Aber kein erfundener Standort: Partner-Annahmestellen sind nicht bestätigt,
  deshalb keine "nächste Station" und keine Adresse vor Ort.
- Adam, 28.12.2026: Bezahlung bar. Vorhandene Hoffotos verwenden. Nur Anruf und WhatsApp, kein Formular.
  Google-Bewertungen dürfen gezeigt werden.
- Sarah, 30.12.2026: auch in den strukturierten Daten (JSON-LD) keine Bochum-Adresse und kein "Bochumer Autohandel",
  nur Gebiet Deutschland. Schritte im Ablauf bleiben immer voll lesbar (Kontrast), nur Ziffer und Strich animieren.
Aussagen zu Preis, Abholung, Papieren und Abmeldung wie auf autoverwertung.de.com (dort von Adam bestätigt).

Gestaltung (Sarah: soll nicht nach KI aussehen): Bildsprache der Straße. Die Bühne oben ist hell wie Beton,
davor fahren sechs selbst gezeichnete Autos ein, hinter ihnen steht groß die Fahrzeugart.
Rechts steht ein gelbes Ortsschild mit wechselnden Orten und dem Zusatzzeichen "Wir holen hier ab".
Sarah, 28.12.2026: farblich neutraler (vorher Autobahnschild-Blau). Jetzt Beton, Asphaltgrau und Weiß,
Gelb nur noch für Ortsschild, Preis-Markierung und Sterne. WhatsApp behält sein Grün.
Sarah, 28.12.2026: weiter unten mehr Bewegung, aber mit Sinn: Abschleppwagen fährt beim Scrollen durch den
Ablauf und schaltet die Schritte frei, der Preis zählt von 250 auf 5.000 € hoch, die Sterne füllen sich.
Alles in app.js, nur mit JavaScript und ohne reduzierte Bewegung; sonst steht alles fertig da.
Schrift Overpass (Open Font License), liegt auf dem eigenen Speicher.

Ort aus der Adresse: ?ort=Krefeld setzt den Ort fest aufs Ortsschild und in den Satz unter der Überschrift.
Gedacht für Google-Anzeigen mit eigener Anzeigengruppe je Stadt. Ohne ?ort wechseln die Beispielorte.

Livegang: Die leere Datei LIVE neben dieses Skript legen und neu bauen. Dann fallen Google-Sperre (noindex)
und Vorschau-Hinweis weg, robots.txt erlaubt das Lesen und sitemap.xml wird geschrieben.
"""
import html
import json
import pathlib
import shutil

import autos

HIER = pathlib.Path(__file__).resolve().parent
REPO = HIER.parents[1]
ZIEL = REPO / "autoverwertung-in-der-naehe"
DOMAIN = "https://autoverwertung-in-der-naehe.de"
LIVE = (HIER / "LIVE").exists()
TEL = "0152 313 444 44"
TEL_LINK = "tel:+4915231344444"
WA_LINK = "https://wa.me/4915231344444?text=Hallo%2C%20ich%20m%C3%B6chte%20mein%20Auto%20verkaufen."
ABSCHLEPPER = (
    '<svg class="lkw" viewBox="0 0 200 82" focusable="false">'
    '<ellipse cx="100" cy="80" rx="94" ry="3" fill="#000" opacity=".14"/>'
    '<rect x="10" y="54" width="180" height="9" rx="2" fill="#2f3439"/>'
    '<path d="M4 45 H134 V54 H9 Z" fill="#6b737b"/>'
    '<path d="M18 45 C19 38 25 35 35 34 L48 26 C52 23 56 22 62 22 L90 22 C96 22 100 24 104 28 L112 34 '
    'C121 35 127 39 127 45 Z" fill="#d0473a"/>'
    '<path d="M52 28 L58 25 H74 V33 H45 Z M79 25 H92 C95 25 98 27 100 30 L103 33 H79 Z" fill="#41566a"/>'
    '<circle cx="40" cy="45" r="6.5" fill="#1a1e22"/><circle cx="108" cy="45" r="6.5" fill="#1a1e22"/>'
    '<path d="M137 63 V31 C137 26 140 23 145 23 H166 C170 23 173 25 175 29 L187 45 C189 47 191 50 191 54 V63 Z" '
    'fill="#f6f7f8" stroke="#9aa5b0" stroke-width="1.5"/>'
    '<path d="M147 29 H165 C167 29 169 30 170 32 L178 44 H147 Z" fill="#41566a"/>'
    '<rect class="rundum" x="151" y="18" width="11" height="5" rx="2" fill="#ff9d1c"/>'
    '<rect x="186" y="49" width="5" height="4" rx="1" fill="#f6f2d8"/>'
    + "".join(
        f'<g class="lkw-rad"><circle cx="{x}" cy="70" r="11" fill="#1a1e22"/><circle cx="{x}" cy="70" r="6" fill="#c9ced4"/>'
        f'<rect x="{x - 1.2}" y="65" width="2.4" height="10" rx="1" fill="#7d8690"/>'
        f'<rect x="{x - 5}" y="68.8" width="10" height="2.4" rx="1" fill="#7d8690"/>'
        f'<circle cx="{x}" cy="70" r="2" fill="#5a626b"/></g>' for x in (36, 62, 164))
    + '</svg>')
MAIL = "info@auto-schrottplatz.de"   # wie auf nrw-autoverwertung.de, von Sarah bestätigt
ZEITEN = "Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr"   # seit 19.12.2026 auf allen Seiten von Adam
GOOGLE = "https://www.google.com/maps/place/?q=place_id:ChIJBVyOATIfuUcR5EKjoBRwzWU"

HOERER = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M6.6 10.8a15.1 '
          '15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 '
          '4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>')
WA_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2a9.9 9.9 0 0 '
           '0-8.5 15l-1.4 5 5.1-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 '
           '12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3a.5.5 '
           '0 0 0 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 '
           '4.5 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>')

# Echte Google-Rezensionen, wörtlich aus Google Maps (am 17.12.2026 für die anderen Seiten übernommen).
# Hier nur die drei zu Ankauf und Abholung. Die Rezension zu Ersatzteilen bewusst nicht (Seite verkauft keine Teile).
STIMMEN = [
    ("… Mein Auto hatte einen Motorschaden und ich bin liegengeblieben. Die Jungs haben sofort einen Transport "
     "organisiert und mein Auto abgeholt und mir einen mehr als fairen Ankaufspreis gemacht und noch obendrauf die "
     "Abmeldung übernommen …", "maikglm"),
    ("Wir hatten einen alten Nissan abzugeben und haben uns an diesen Verwerter gewandt. Sie kamen noch am selben Tag "
     "und haben den Wagen abgeholt. Einfach, schnell und unkompliziert. Wir sind zufrieden, vielen Dank!", "Pascal C."),
    ("… Ich hatte früh morgens eine Anfrage gestellt und war überrascht, wie schnell dann alles ablief. Zwei Stunden "
     "später kam ein sehr freundlicher Mitarbeiter und holte das Auto wie versprochen ab. Den Verwertungsnachweis "
     "bekam ich sofort ausgehändigt. Sehr seriös und zuverlässig.", "Günter K."),
]

FRAGEN = [
    ("Was zahlt ihr für mein Auto?",
     "Zwischen 250 und 5.000 €. Wie viel genau, hängt von Marke, Modell, Baujahr, Kilometerstand und Zustand ab. "
     "Ruf an oder schick uns ein paar Fotos per WhatsApp, dann nennen wir dir deinen Preis."),
    ("Was kostet die Abholung?",
     "Gar nichts. Aufladen und Abtransport sind für dich kostenlos, auch wenn das Auto nicht mehr fährt."),
    ("Holt ihr auch bei mir ab?",
     "Ja. Sag uns, wo das Auto steht, ob in der Stadt oder auf dem Land. Dort holen wir es ab, den Termin stimmen wir "
     "mit dir ab."),
    ("Wie bekomme ich mein Geld?",
     "In bar, direkt bei der Abholung. Das Geld hast du in der Hand, bevor dein Auto aufgeladen wird."),
    ("Kauft ihr auch Autos, die nicht mehr fahren?",
     "Ja, genau dafür sind wir da. Springt es nicht mehr an, hatte es einen Unfall oder steht es seit Jahren in der Garage, laden wir es auf und nehmen es mit."),
    ("Welche Unterlagen brauche ich?",
     "Die beiden Fahrzeugpapiere, alle Schlüssel und deinen Ausweis. Fehlt eins davon, sag es uns vorher am "
     "Telefon, dann klären wir das gemeinsam."),
    ("Was ist mit der Abmeldung?",
     "Dabei helfen wir dir. So zahlst du für das verkaufte Auto keine Kfz-Steuer und keine Versicherung mehr."),
    ("Ich habe mehrere Autos. Geht das auch?",
     "Klar. Nenn uns am Telefon alle Autos, dann bekommst du einen Preis für alle auf einmal."),
    ("Verkauft ihr auch Autoteile?",
     "Nein. Wir verkaufen keine Autoteile. Hier geht es nur um den Ankauf von Autos."),
]

TITEL = "Autoverwertung in der Nähe: 250 bis 5.000 € für dein Auto"
META = ("Wir kaufen dein Auto für 250 bis 5.000 €, holen es kostenlos bei dir ab und zahlen bar. Auch mit "
        "Motorschaden, Unfall oder ohne TÜV. Ruf an: " + TEL)

e = html.escape


def kopf(titel, meta, tiefe=0, index=True, pfad="", body_klasse=""):
    wurzel = "../" * tiefe
    sperre = "" if (LIVE and index) else '<meta name="robots" content="noindex, nofollow">\n'
    kanon = f'<link rel="canonical" href="{DOMAIN}/{pfad}">\n' if (LIVE and index) else ""
    bing = '<meta name="msvalidate.01" content="112D91FB7B50BC539776B4D797F401CD">\n' if (LIVE and index and pfad == "") else ""
    google = '<meta name="google-site-verification" content="2f8cwlBAKDNneCAqGiJ3vK205wpR9lWUuzMTyfE2afQ">\n' if (LIVE and index and pfad == "") else ""
    hinweis = ("" if LIVE else '<p class="vorschau">Entwurf von Snackable Ads für autoverwertung-in-der-naehe.de. '
               'Diese Seite ist noch nicht online.</p>\n')
    og = (f'<meta property="og:type" content="website">\n<meta property="og:title" content="{e(titel)}">\n'
          f'<meta property="og:description" content="{e(meta)}">\n<meta property="og:locale" content="de_DE">\n')
    if LIVE and index:
        og += f'<meta property="og:url" content="{DOMAIN}/{pfad}">\n<meta property="og:image" content="{DOMAIN}/bilder/teilen.jpg">\n'
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(meta)}">
{sperre}{kanon}{bing}{google}{og}<meta name="theme-color" content="#e7e4df">
<link rel="icon" href="{wurzel}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{wurzel}apple-touch-icon.png">
<link rel="preload" href="{wurzel}fonts/overpass-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{wurzel}style.css">
</head>
<body{f' class="{body_klasse}"' if body_klasse else ''}>
{hinweis}'''


def marke(wurzel="./", hell=False):
    return (f'<a class="marke{" marke-hell" if hell else ""}" href="{wurzel}"><span class="marke-schild" aria-hidden="true">'
            f'</span>Autoverwertung in der Nähe</a>')


def fuss(wurzel=""):
    jahr = 2026
    return f'''<footer class="fuss">
  <div class="innen fuss-innen">
    <div>
      {marke(wurzel or "./", hell=True)}
      <p>Ankauf von Autos für 250 bis 5.000 €, Abholung kostenlos, Bezahlung bar.<br>Wir verkaufen keine Autoteile.</p>
    </div>
    <div>
      <p><a class="fuss-tel" href="{TEL_LINK}">{TEL}</a><br>Erreichbar {ZEITEN}</p>
      <p class="fuss-links"><a href="{wurzel}impressum/">Impressum</a> <a href="{wurzel}datenschutz/">Datenschutz</a></p>
    </div>
  </div>
  <div class="innen"><p class="fuss-klein">© {jahr} Autoverwertung in der Nähe</p></div>
</footer>
'''


def knoepfe(klasse=""):
    return f'''<div class="knoepfe {klasse}">
      <a class="knopf knopf-anruf" href="{TEL_LINK}" data-klick="anruf">{HOERER}<span>Anrufen: {TEL}</span></a>
      <a class="knopf knopf-wa" href="{WA_LINK}" target="_blank" rel="noopener" data-klick="whatsapp">{WA_ICON}<span>WhatsApp schreiben</span></a>
    </div>'''


def buehne():
    erster = autos.AUTOS[0]
    wagen = []
    for nr, (wort, ort, svg, beschreibung) in enumerate(autos.AUTOS):
        klasse = "auto da" if nr == 0 else "auto"
        wagen.append(f'<div class="{klasse}" data-wort="{e(wort)}" data-ort="{e(ort)}" role="img" '
                     f'aria-label="{e(beschreibung)}"{"" if nr == 0 else " hidden"}>{svg}</div>')
    chips = "".join(
        f'<button type="button" class="typ" aria-pressed="{"true" if nr == 0 else "false"}" data-nr="{nr}">{e(w)}</button>'
        for nr, (w, *_r) in enumerate(autos.AUTOS))
    return f'''<div class="szene" style="--n:{len(erster[0])}">
    <p class="wort" aria-hidden="true">{e(erster[0])}</p>
    <div class="spur">{"".join(wagen)}</div>
    <div class="strasse" aria-hidden="true"></div>
  </div>
  <div class="wahl">
    <div class="innen wahl-innen">
      <p class="wahl-frage" id="wahl-frage">Was steht bei dir vor der Tür?</p>
      <div class="typen" role="group" aria-labelledby="wahl-frage">{chips}</div>
      <button type="button" class="pause" aria-label="Wechsel anhalten" hidden><span class="pause-zeichen" aria-hidden="true"></span><span class="pause-text">Anhalten</span></button>
    </div>
    <p class="nur-sr" id="ansage" aria-live="polite"></p>
  </div>'''


def schild():
    ort = autos.AUTOS[0][1]
    return f'''<div class="pfosten" aria-hidden="true">
      <div class="ortsschild"><span class="ortsschild-name" style="--m:{len(ort)}">{e(ort)}</span></div>
      <div class="zusatzzeichen">Wir holen hier ab</div>
    </div>'''


def startseite():
    sterne = "".join(f'<span class="stern" style="--i:{k}">★</span>' for k in range(5))
    stimmen = "".join(
        f'<blockquote class="stimme" style="--v:{v}"><p>„{e(t)}“</p><footer><span class="sterne" role="img" '
        f'aria-label="5 von 5 Sternen"><span aria-hidden="true">{sterne}</span></span> '
        f'{e(n)}, Google-Rezension 2026</footer></blockquote>' for v, (t, n) in enumerate(STIMMEN))
    fragen = "".join(f'<div class="frage"><dt>{e(f)}</dt><dd>{e(a)}</dd></div>' for f, a in FRAGEN)
    daten = {
        "@context": "https://schema.org",
        "@type": "AutomotiveBusiness",
        "name": "Autoverwertung in der Nähe",
        "url": DOMAIN + "/",
        "telephone": "+49 152 31344444",
        "priceRange": "250 bis 5.000 €",
        "areaServed": {"@type": "Country", "name": "Deutschland"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
             "opens": "09:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "16:00"},
        ],
    }
    ld = f'<script type="application/ld+json">{json.dumps(daten, ensure_ascii=False)}</script>\n' if LIVE else ""
    return kopf(TITEL, META, body_klasse="start") + f'''<header class="buehne">
  <div class="innen kopf">
    {marke()}
    <a class="kopf-tel" href="{TEL_LINK}" data-klick="anruf">{HOERER}<span>{TEL}</span></a>
  </div>
  <div class="innen held">
   <div class="held-text">
    <h1>Autoverwertung <span class="h1-zeile">in der Nähe</span></h1>
    <p class="unter" data-ort-satz="Wir kaufen dein Auto für 250 bis 5.000 € und holen es kostenlos in {{ort}} ab. Das Geld bekommst du bar.">Wir kaufen dein Auto für 250 bis 5.000 € und holen es kostenlos bei dir ab. Das Geld bekommst du bar.</p>
    {knoepfe(klasse="held-knoepfe")}
    <div class="held-zeile"><p class="zusatz">Wir verkaufen keine Autoteile</p><p class="zeiten">Erreichbar {ZEITEN}</p></div>
   </div>
   {schild()}
  </div>
  {buehne()}
</header>
<main>
<section class="teil" id="ablauf" aria-labelledby="ablauf-titel">
  <div class="innen">
    <h2 id="ablauf-titel">So verkaufst du dein Auto</h2>
    <div class="strecke" aria-hidden="true"><div class="abschlepper">{ABSCHLEPPER}</div></div>
    <ol class="schritte">
      <li><h3>Du rufst an oder schreibst</h3><p>Sag uns Marke, Modell, Baujahr, Zustand und wo das Auto steht. Per WhatsApp gehen auch gleich ein paar Fotos mit.</p></li>
      <li><h3>Du hörst deinen Preis</h3><p>Wir sagen dir direkt, was wir zahlen. Passt dir der Preis, suchst du dir einen Abholtermin aus.</p></li>
      <li><h3>Wir holen ab, du bekommst dein Geld</h3><p>Wir laden dein Auto auf, auch wenn es nicht mehr fährt. Du bekommst den Kaufpreis bar, bevor wir losfahren. Für die Abholung zahlst du nichts.</p></li>
    </ol>
  </div>
</section>

<section class="teil teil-grau" id="ankauf" aria-labelledby="ankauf-titel">
  <div class="innen zwei">
    <div>
      <h2 id="ankauf-titel">Wir kaufen jedes Auto</h2>
      <p class="gross">Kleinwagen, Kombi, SUV oder Transporter. Ob noch zugelassen oder längst abgemeldet, ob mit frischem TÜV oder ohne. Auch mit Motorschaden, Getriebeschaden oder nach einem Unfall, und auch wenn es seit Jahren steht.</p>
      <p>Reparieren oder sauber machen musst du vorher nichts. Je genauer du den Zustand beschreibst, desto genauer ist auch dein Preis.</p>
    </div>
    <div class="preis">
      <p class="preis-satz">Für jedes Auto zahlen wir zwischen <strong class="preis-wert"><span class="nur-sr">250 und 5.000 €</span><span aria-hidden="true">250 und <span class="ohne-umbruch"><span class="zaehler" data-von="250" data-bis="5000">5.000</span>&nbsp;€</span></span></strong>.</p>
      <p>Wie viel es genau wird, hängt von Marke, Modell, Baujahr, Kilometerstand und Zustand ab.</p>
      <h3>Zur Abholung legst du bereit</h3>
      <p>Fahrzeugschein und Fahrzeugbrief (Zulassungsbescheinigung Teil I und II), die Schlüssel und deinen Personalausweis.</p>
      <h3>Kaufvertrag und Abmeldung</h3>
      <p>Du bekommst einen Kaufvertrag, in dem steht, ab wann das Auto uns gehört. Bei der Abmeldung helfen wir dir.</p>
    </div>
  </div>
</section>

<section class="teil" id="hof" aria-labelledby="hof-titel">
  <div class="innen">
    <h2 id="hof-titel">Wir kaufen selbst, wir vermitteln nicht</h2>
    <p class="hof-text">Hinter dieser Seite steht ein echter Verwertungsbetrieb mit eigenem Hof und eigenen Maschinen. Dein Auto geht nicht über drei Ecken, du verkaufst es direkt an uns.</p>
    <div class="fotos">
      <figure class="foto foto-breit"><img src="bilder/hof-bagger-1000.jpg" srcset="bilder/hof-bagger-700.jpg 700w, bilder/hof-bagger-1000.jpg 1000w" sizes="(max-width: 800px) 100vw, 640px" width="1000" height="667" loading="lazy" decoding="async" alt="Ein blaues Auto hängt am Greifer eines gelben Baggers über aufgestapelten Altautos."></figure>
      <figure class="foto"><img src="bilder/hof-panorama-1000.jpg" srcset="bilder/hof-panorama-700.jpg 700w, bilder/hof-panorama-1000.jpg 1000w" sizes="(max-width: 800px) 100vw, 520px" width="1000" height="667" loading="lazy" decoding="async" alt="Blick über den Hof mit gestapelten Altautos, einem Bagger und Containern."></figure>
    </div>
    <p class="foto-zeile">Fotos von unserem Hof, Dezember 2026.</p>
  </div>
</section>

<section class="teil teil-grau" id="stimmen" aria-labelledby="stimmen-titel">
  <div class="innen">
    <h2 id="stimmen-titel">Was Kunden bei Google schreiben</h2>
    <p class="wertung"><span class="sterne" aria-hidden="true">★</span> 4,6 von 5 Sternen bei <a href="{GOOGLE}" target="_blank" rel="noopener">236 Google-Bewertungen</a> <small>Stand: Dezember 2026</small></p>
    <div class="stimmen">{stimmen}</div>
    <p class="stimmen-hinweis">Wörtlich aus unserem Google-Profil übernommen, teils gekürzt (…). Ob die Verfasser bei uns Kunde waren, prüfen weder wir noch Google.</p>
  </div>
</section>

<section class="teil" id="fragen" aria-labelledby="fragen-titel">
  <div class="innen">
    <h2 id="fragen-titel">Häufige Fragen</h2>
    <dl class="fragen">{fragen}</dl>
  </div>
</section>

<section class="schluss" aria-labelledby="schluss-titel">
  <div class="innen">
    <h2 id="schluss-titel">Was bringt dein Auto?</h2>
    <p>Ein Anruf oder eine WhatsApp genügt, und du weißt, was wir dir zahlen.</p>
    {knoepfe()}
    <p class="zeiten">Erreichbar {ZEITEN}</p>
  </div>
</section>
</main>
{fuss()}<nav class="leiste" aria-label="Schnellkontakt">
  <a class="knopf knopf-anruf" href="{TEL_LINK}" data-klick="anruf">{HOERER}<span>Anrufen</span></a>
  <a class="knopf knopf-wa" href="{WA_LINK}" target="_blank" rel="noopener" data-klick="whatsapp">{WA_ICON}<span>WhatsApp</span></a>
</nav>
{ld}<script src="app.js" defer></script>
</body>
</html>
'''


def unterseite(titel, h1, inhalt, pfad):
    return kopf(titel, titel, tiefe=1, index=False, pfad=pfad, body_klasse="unter-seite") + f'''<header class="kopf-hell">
  <div class="innen kopf">
    {marke("../", hell=False)}
    <a class="kopf-tel" href="{TEL_LINK}">{HOERER}<span>{TEL}</span></a>
  </div>
</header>
<main class="innen recht">
<h1>{h1}</h1>
{inhalt}
</main>
{fuss("../")}</body>
</html>
'''


IMPRESSUM = f'''<p>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</p>
<p>Bochumer Autohandel<br>Inhaber: Adam El Lahib<br>Dieselstraße 33<br>44805 Bochum<br>Deutschland</p>
<h2>Kontakt</h2>
<p>Telefon: <a href="{TEL_LINK}">{TEL}</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>Umsatzsteuer-ID</h2>
<p>Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz: DE453941222</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>Adam El Lahib, Dieselstraße 33, 44805 Bochum</p>
'''

DATENSCHUTZ = f'''<p>Stand: Dezember 2026</p>
<p>Hier steht, welche Daten wir verarbeiten, wenn du diese Website besuchst oder dich bei uns meldest. Kurz gesagt: Wir setzen keine Cookies, nutzen keine Werbe- oder Statistikdienste und verwenden deine Angaben nur, um dein Auto anzukaufen und abzuholen.</p>
<h2>Wer ist verantwortlich?</h2>
<p>Adam El Lahib<br>Bochumer Autohandel<br>Dieselstraße 33<br>44805 Bochum<br>Telefon: {TEL}<br>E-Mail: {MAIL}</p>
<h2>Hosting und Server-Protokolle</h2>
<p>Diese Website liegt bei Netlify (Netlify, Inc., San Francisco, USA). Wenn du die Seite aufrufst, verarbeitet Netlify technisch notwendige Daten: deine IP-Adresse, Datum und Uhrzeit, die aufgerufene Adresse und Angaben zu Browser und Gerät. Das ist nötig, um die Seite auszuliefern und sie vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DS-GVO. Unser berechtigtes Interesse ist der sichere und stabile Betrieb der Website.</p>
<p>Netlify verarbeitet Daten auch auf Servern in den USA. Mit Netlify besteht ein Vertrag zur Auftragsverarbeitung.</p>
<h2>Telefon, WhatsApp und E-Mail</h2>
<p>Rufst du uns an, schreibst du per WhatsApp oder per E-Mail, verarbeiten wir deine Angaben (zum Beispiel Name, Telefonnummer, Angaben und Fotos zum Auto, Abholort), um dir einen Preis zu nennen und die Abholung abzustimmen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DS-GVO (Schritte vor einem Vertrag und der Kaufvertrag selbst).</p>
<p>Die WhatsApp-Knöpfe auf dieser Website sind einfache Links. Erst wenn du darauf tippst, öffnet sich WhatsApp. Ab dann gelten die Datenschutzregeln von WhatsApp (WhatsApp Ireland Limited). Wenn du das nicht möchtest, ruf uns einfach an.</p>
<h2>Cookies, Statistik und Schriften</h2>
<p>Diese Website setzt keine Cookies und nutzt keine Werbe- oder Statistikdienste. Deshalb gibt es auch kein Cookie-Banner. Schriften, Bilder und Skripte laden wir vom eigenen Speicherplatz, nicht von Servern Dritter.</p>
<p>Steht in der Adresse ein Ort (zum Beispiel aus einer Anzeige), zeigt die Seite diesen Ort an. Er wird nur in deinem Browser verwendet und nicht gespeichert.</p>
<h2>Google-Bewertungen</h2>
<p>Die Bewertungen auf der Startseite haben wir als Text aus unserem Google-Profil übernommen. Es wird dafür nichts von Google geladen. Erst wenn du auf den Link zu Google tippst, öffnet sich Google Maps, dann gelten die Datenschutzregeln von Google.</p>
<h2>Weitergabe von Daten</h2>
<p>Wir verkaufen deine Daten nicht und geben sie nicht zu Werbezwecken weiter. Eine Weitergabe gibt es nur, soweit sie für Ankauf, Abholung und Abmeldung deines Autos nötig ist (zum Beispiel an die Zulassungsstelle) oder ein Gesetz sie vorschreibt.</p>
<h2>Wie lange speichern wir?</h2>
<p>Anfragen, aus denen kein Kauf wird, löschen wir, sobald sie erledigt sind. Kaufverträge bewahren wir so lange auf, wie es Handels- und Steuerrecht verlangen.</p>
<h2>Deine Rechte</h2>
<p>Du kannst Auskunft über deine gespeicherten Daten verlangen, falsche Angaben berichtigen lassen, die Löschung oder Einschränkung der Verarbeitung verlangen, der Verarbeitung widersprechen und deine Daten in einem gängigen Format erhalten. Schreib uns dafür einfach an {MAIL}.</p>
<p>Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel bei der Landesbeauftragten für Datenschutz und Informationsfreiheit Nordrhein-Westfalen.</p>
<h2>Änderungen</h2>
<p>Wenn sich an der Website etwas ändert, passen wir diese Erklärung an. Hier steht immer die aktuelle Fassung.</p>
'''

FEHLER = kopf("Seite nicht gefunden", "Diese Adresse gibt es nicht.", index=False, body_klasse="unter-seite") + f'''<header class="kopf-hell">
  <div class="innen kopf">{marke("/")}<a class="kopf-tel" href="{TEL_LINK}">{HOERER}<span>{TEL}</span></a></div>
</header>
<main class="innen recht">
<h1>Diese Seite gibt es nicht</h1>
<p>Vielleicht hat sich ein Tippfehler eingeschlichen. Auf der <a href="/">Startseite</a> findest du alles zum Ankauf, oder du rufst direkt an: <a href="{TEL_LINK}">{TEL}</a>.</p>
</main>
</body>
</html>
'''

CSS = (HIER / "style.css").read_text(encoding="utf-8")
JS = (HIER / "app.js").read_text(encoding="utf-8")

NETLIFY = '''# Netlify-Einstellungen für autoverwertung-in-der-naehe.de.
# Im Netlify-Projekt als Basisordner "autoverwertung-in-der-naehe" eintragen. Kein Build-Befehl nötig.
[build]
  publish = "."

[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    X-Frame-Options = "DENY"
    Referrer-Policy = "strict-origin-when-cross-origin"

[[headers]]
  for = "/fonts/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
'''

# Die alte Seite bei All-Inkl hatte /Impressum.html und /Datenschutz.html (Bestandsaufnahme 22.12.2026).
REDIRECTS = '''# Weiterleitungen für autoverwertung-in-der-naehe.de (Netlify). Erzeugt von quelltext/autoverwertung-in-der-naehe/bauen.py.
/Impressum.html     /impressum/     301
/impressum.html     /impressum/     301
/Datenschutz.html   /datenschutz/   301
/datenschutz.html   /datenschutz/   301
/index.html         /               301
'''


def schreiben(pfad, inhalt):
    ziel = ZIEL / pfad
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(inhalt, encoding="utf-8")


def main():
    if ZIEL.exists():
        shutil.rmtree(ZIEL)
    ZIEL.mkdir()
    schreiben("index.html", startseite())
    schreiben("impressum/index.html", unterseite("Impressum", "Impressum", IMPRESSUM, "impressum/"))
    schreiben("datenschutz/index.html", unterseite("Datenschutz", "Datenschutz", DATENSCHUTZ, "datenschutz/"))
    schreiben("404.html", FEHLER)
    schreiben("style.css", CSS)
    schreiben("app.js", JS)
    schreiben("netlify.toml", NETLIFY)
    schreiben("_redirects", REDIRECTS)
    if LIVE:
        schreiben("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
        schreiben("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                  f'  <url><loc>{DOMAIN}/</loc></url>\n</urlset>\n')
    else:
        schreiben("robots.txt", "User-agent: *\nDisallow: /\n")
    (ZIEL / "fonts").mkdir()
    shutil.copy(HIER / "overpass-latin-wght-normal.woff2", ZIEL / "fonts/overpass-latin.woff2")
    shutil.copy(HIER / "overpass-latin-ext-wght-normal.woff2", ZIEL / "fonts/overpass-latin-ext.woff2")
    shutil.copy(HIER / "OFL-overpass.txt", ZIEL / "fonts/OFL-overpass.txt")
    (ZIEL / "bilder").mkdir()
    for name in ["hof-bagger-700.jpg", "hof-bagger-1000.jpg", "hof-panorama-700.jpg", "hof-panorama-1000.jpg"]:
        shutil.copy(REPO / "auto-schrottplatz/bilder" / name, ZIEL / "bilder" / name)
    for name in ["favicon.svg", "apple-touch-icon.png", "teilen.jpg"]:
        quelle = HIER / name
        if quelle.exists():
            shutil.copy(quelle, ZIEL / ("bilder/" + name if name == "teilen.jpg" else name))
    print(f"autoverwertung-in-der-naehe geschrieben ({'LIVE' if LIVE else 'Entwurf, noindex'})")


if __name__ == "__main__":
    main()
