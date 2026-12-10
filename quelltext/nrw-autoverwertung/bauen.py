#!/usr/bin/env python3
"""Baut den Entwurf für nrw-autoverwertung.de (Thema: Verwertung mit Papieren, Region NRW).

Aufruf im Repo-Hauptordner:  python3 quelltext/nrw-autoverwertung/bauen.py
Schreibt nach /nrw-autoverwertung/ (Startseite, Muster-Stadtseite /siegen/, Impressum).
Vorschau: https://entwurf.snackable-ads.de/nrw-autoverwertung/

Abgrenzung zu Adams anderen Seiten (mit Sarah abgestimmt am 10.12.2026):
- auto-schrottplatz.de: Abholen und Verschrotten, Stadtseiten für die Großstädte.
- autoverwertung.de.com: Ankauf von allem, was auf Rädern steht.
- nrw-autoverwertung.de: die Verwertung selbst (Ablauf, Abmeldung, Verwertungsnachweis), Stadtseiten nur
  für NRW-Städte, die auto-schrottplatz.de NICHT hat.
Wunsch Adam (10.12.2026): Bochum soll nicht im Vordergrund stehen, weil er überall abholt.
Bochum steht deshalb nur im Impressum.
Anrede Du. Keine Sterne, keine erfundenen Zahlen. Aussagen zu Abholung, Bezahlung und Papieren
wie auf autoverwertung.de.com (dort von Adam bestätigt).
Im Entwurf öffnet das Formular WhatsApp. Fertige Seite: Netlify-Formular wie bei den anderen beiden.
"""
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[2]
ZIEL = REPO / "nrw-autoverwertung"
TEL = "0152 313 444 44"
TEL_LINK = "tel:+4915231344444"
WA_NR = "4915231344444"
WA_LINK = f"https://wa.me/{WA_NR}?text=Hallo%2C%20ich%20m%C3%B6chte%20ein%20Auto%20verwerten%20lassen."
WA_FOTO = f"https://wa.me/{WA_NR}?text=Hallo%2C%20ich%20schicke%20euch%20ein%20Foto%20von%20meinem%20Auto."
MAIL = "info@auto-schrottplatz.de"   # von Sarah bestätigt am 10.12.2026: bleibt so
# Autoteile macht Adams Bruder Jusef über eine eigene Nummer, wie auf den beiden anderen Seiten
# (dort bestätigt am 07.12.2026: alle Marken, je nach Bestand, Abholen oder Versand, 9 bis 18 Uhr).
# Sarah am 10.12.2026: auf jeder Seite übernehmen. Texte hier bewusst neu formuliert, Fakten gleich.
TEILE_TEL = "0173 7000334"
TEILE_TEL_LINK = "tel:+491737000334"
TEILE_WA = "https://wa.me/491737000334?text=Hallo%2C%20ich%20suche%20ein%20Autoteil."

# Stadtseiten: nur Orte, die auto-schrottplatz.de nicht als eigene Seite hat.
# Bewusst wenige Orte (Sarah, 10.12.2026): lieber 8 Seiten mit echtem Ortsinhalt als viele fast gleiche.
# Viele ähnliche Stadtseiten wertet Google als Brückenseiten.
# Die Angaben zur Zulassungsstelle stammen von den Websites der Kreise, abgerufen am 10.12.2026.
# Vor dem Livegang und danach etwa halbjährlich gegen die Quelle prüfen (Termine und Gebühren ändern sich).
STAEDTE = [
    dict(slug="siegen", name="Siegen", kreis="Kreis Siegen-Wittgenstein", im="im Kreis Siegen-Wittgenstein", kz="SI",
         nachbarn=["Kreuztal", "Netphen", "Freudenberg", "Wilnsdorf", "Hilchenbach", "Neunkirchen", "Burbach"],
         stelle="Kfz-Zulassungsstelle des Kreises", adresse="St.-Johann-Straße 23, 57074 Siegen", tel="0271 333 1040",
         termin="Termine für die Zulassungsstelle in Siegen buchst du online über die Website des Kreises.",
         online="Der Kreis bietet die Abmeldung auch online an.",
         extra="In der Zulassungsstelle kannst du nur mit Karte zahlen. Wer bar zahlen möchte, geht zur Servicestelle im Kreishaus an der Koblenzer Straße 73.",
         kurz="Termin online buchen, vor Ort nur Kartenzahlung",
         quelle="https://www.siegen-wittgenstein.de/termine", quelle_name="siegen-wittgenstein.de"),
    dict(slug="guetersloh", name="Gütersloh", kreis="Kreis Gütersloh", im="im Kreis Gütersloh", kz="GT",
         nachbarn=["Rheda-Wiedenbrück", "Verl", "Harsewinkel", "Rietberg", "Halle (Westfalen)", "Steinhagen", "Schloß Holte-Stukenbrock"],
         stelle="Kfz-Zulassung im Kreishaus Gütersloh, Bauteil 7", adresse="Herzebrocker Straße 140, 33334 Gütersloh", tel="05241 85 1200",
         termin="Der Kreis empfiehlt, vorher einen Termin zu reservieren. Du kannst aber auch ohne Termin kommen und eine Wartemarke ziehen.",
         online="Abmelden geht im Kreis Gütersloh auch online über das Portal i-Kfz.",
         extra="Für die Abmeldung brauchst du keine Vollmacht. Es kann also auch jemand anderes für dich hingehen.",
         kurz="Termin empfohlen, Wartemarke geht auch",
         quelle="https://www.kreis-guetersloh.de/themen/auto-verkehr-mobilitaet/kfz-und-fuehrerschein/kfz-zulassung/", quelle_name="kreis-guetersloh.de"),
    dict(slug="minden", name="Minden", kreis="Kreis Minden-Lübbecke", im="im Kreis Minden-Lübbecke", kz="MI",
         nachbarn=["Porta Westfalica", "Bad Oeynhausen", "Petershagen", "Hille", "Lübbecke", "Espelkamp", "Rahden"],
         stelle="Straßenverkehrsamt Minden", adresse="Portastraße 21, 32423 Minden", tel="0571 807 29000",
         termin="Einen Termin kannst du online buchen, nötig ist er aber nicht. Du kannst während der Öffnungszeiten einfach hingehen.",
         online="Die Abmeldung bietet der Kreis auch online an.",
         extra="Wohnst du im Altkreis Lübbecke, ist die zweite Zulassungsstelle an der Westerbachstraße 31 in Lübbecke oft der kürzere Weg.",
         kurz="Ohne Termin möglich, zweite Stelle in Lübbecke",
         quelle="https://www.minden-luebbecke.de/unsere-aemter/strassenverkehrsamt/zulassungstelle/", quelle_name="minden-luebbecke.de"),
    dict(slug="dueren", name="Düren", kreis="Kreis Düren", im="im Kreis Düren", kz="DN",
         nachbarn=["Jülich", "Kreuzau", "Niederzier", "Langerwehe", "Merzenich", "Nörvenich", "Linnich"],
         stelle="Straßenverkehrsamt Düren", adresse="Kölner Landstraße 271, 52351 Düren", tel="02421 22 1036900",
         termin="Für einen Besuch im Straßenverkehrsamt brauchst du vorher einen Termin. Den reservierst du online beim Kreis.",
         online="Einige Abmeldungen kannst du über das i-Kfz-Portal des Kreises online erledigen.",
         extra="Der Kreis Düren arbeitet mit der Städteregion Aachen zusammen. Du kannst deshalb wahlweise das Straßenverkehrsamt in Düren oder das in Aachen nutzen.",
         kurz="Nur mit Termin, Aachen geht auch",
         quelle="https://www.kreis-dueren.de/zulassung", quelle_name="kreis-dueren.de"),
    dict(slug="kleve", name="Kleve", kreis="Kreis Kleve", im="im Kreis Kleve", kz="KLE",
         nachbarn=["Goch", "Emmerich am Rhein", "Kalkar", "Bedburg-Hau", "Kevelaer", "Geldern", "Rees"],
         stelle="Zulassungsstelle Kleve", adresse="Fleischhauerstraße 10, 47533 Kleve", tel="02821 85 521",
         termin="Die Zulassungsstellen arbeiten grundsätzlich mit Terminen. Für Abmeldungen gibt es montags bis freitags aber durchgehend Tickets ohne Termin.",
         online="Über i-Kfz kannst du dein Auto im Kreis Kleve auch online abmelden.",
         extra="Im Südkreis liegt die Nebenstelle am Boeckelter Weg 2 in Geldern meist näher.",
         kurz="Abmelden ohne Termin, Nebenstelle in Geldern",
         quelle="https://www.kreis-kleve.de/aufgaben/auto-mobilitaet-strassenverkehr/kfz-zulassung", quelle_name="kreis-kleve.de"),
    dict(slug="luedenscheid", name="Lüdenscheid", kreis="Märkischer Kreis", im="im Märkischen Kreis", kz="MK",
         nachbarn=["Altena", "Werdohl", "Halver", "Kierspe", "Meinerzhagen", "Plettenberg", "Schalksmühle"],
         stelle="Bürgerbüro Lüdenscheid des Märkischen Kreises", adresse="Heedfelder Straße 45, 58509 Lüdenscheid", tel="02351 966 60",
         termin="Im Bürgerbüro geht es nur mit Termin. Den buchst du online beim Märkischen Kreis.",
         online="Online ist die Abmeldung deutlich günstiger: Der Kreis nennt 3,30 Euro statt 17,40 Euro vor Ort.",
         extra="Der Märkische Kreis nimmt Abmeldungen nach eigenen Angaben auch per Post an. Das Antragsformular steht auf seiner Website.",
         kurz="Nur mit Termin, online günstiger, auch per Post",
         quelle="https://www.maerkischer-kreis.de/service/dienstleistungen-a-z/dienstleistung/show/kfz-abmeldung", quelle_name="maerkischer-kreis.de"),
    dict(slug="euskirchen", name="Euskirchen", kreis="Kreis Euskirchen", im="im Kreis Euskirchen", kz="EU",
         nachbarn=["Mechernich", "Zülpich", "Weilerswist", "Bad Münstereifel", "Kall", "Schleiden", "Blankenheim"],
         stelle="Kfz-Zulassungsstelle im Kreishaus", adresse="Jülicher Ring 32, 53879 Euskirchen", tel="02251 15 850",
         termin="Für eine reine Abmeldung brauchst du in Euskirchen keinen Termin, außer samstags. Du meldest dich am Infoschalter Zulassung.",
         online="Der Kreis bietet die Abmeldung auch online an.",
         extra="Für die Eifel gibt es eine Nebenstelle im Rathaus Schleiden an der Blankenheimer Straße 2.",
         kurz="Abmelden ohne Termin, Nebenstelle in Schleiden",
         quelle="https://www.kreis-euskirchen.de/serviceportal/dienstleistungen/detail/ausserbetriebsetzung-abmeldung-eines-fahrzeuges-264/", quelle_name="kreis-euskirchen.de"),
    dict(slug="detmold", name="Detmold", kreis="Kreis Lippe", im="im Kreis Lippe", kz="LIP",
         nachbarn=["Lage", "Lemgo", "Horn-Bad Meinberg", "Blomberg", "Bad Salzuflen", "Barntrup", "Oerlinghausen"],
         stelle="Zulassungsstelle Detmold im Kreishaus", adresse="Felix-Fechenbach-Straße 5, 32756 Detmold", tel="05231 62 1800",
         termin="An den Schalter kommst du nur mit einem online gebuchten Termin. Der Kreis rät, mehrmals am Tag nachzusehen, weil abgesagte Termine wieder frei werden.",
         online="Die Online-Zulassungsbehörde des Kreises Lippe ist rund um die Uhr erreichbar.",
         extra="Im Straßenverkehrsamt steht ein Service-Terminal, an dem du dein Auto ohne Termin selbst abmeldest. Laut Kreis kostet das 2,60 Euro Grundgebühr statt 15,90 Euro am Schalter.",
         kurz="Schalter nur mit Termin, Terminal ohne",
         quelle="https://www.kreis-lippe.de/ikfz", quelle_name="kreis-lippe.de"),
]
SCHWESTERN = [("auto-schrottplatz.de", "https://auto-schrottplatz.de/", "Auto verschrotten und abholen lassen, deutschlandweit"),
              ("autoverwertung.de.com", "https://autoverwertung.de.com/", "Ankauf von PKW, LKW, Bussen und Baumaschinen")]
REGIONEN = ["Ruhrgebiet", "Rheinland", "Niederrhein", "Münsterland", "Ostwestfalen-Lippe",
            "Sauerland", "Siegerland", "Bergisches Land"]

ABLAUF = [
    ("Du meldest dich", "Anruf, WhatsApp oder Formular. Marke, Baujahr, Zustand und Standort reichen."),
    ("Wir machen einen Termin", "Du bekommst eine klare Aussage, was wir für dein Auto zahlen oder ob wir es kostenlos mitnehmen. Dann legen wir den Tag fest."),
    ("Abholung bei dir", "Wir kommen mit dem Abschleppwagen, auch wenn das Auto nicht mehr rollt. Die Abholung kostet dich nichts."),
    ("Papiere und Geld", "Bei der Übergabe bekommst du den Kaufvertrag und dein Geld. Erst wird bezahlt, dann laden wir auf."),
    ("Verwertung und Nachweis", "Wird das Auto verwertet, bekommst du den Verwertungsnachweis. Damit ist die Sache für dich erledigt."),
]

VERWERTUNG = [
    ("Trockenlegen", "Zuerst kommen Öl, Kraftstoff, Kühl- und Bremsflüssigkeit heraus. Auch Batterie und Airbags werden gesichert ausgebaut."),
    ("Teile ausbauen", "Was noch gut ist, wird ausgebaut und als Gebrauchtteil weiterverwendet. Das spart Rohstoffe und anderen Fahrern Geld."),
    ("Sortieren", "Reifen, Glas, Kunststoffe und Katalysator werden getrennt, weil jedes Material seinen eigenen Weg geht."),
    ("Karosse verwerten", "Die leere Karosse wird gepresst und als Stahlschrott eingeschmolzen. Aus dem alten Auto wird neues Metall."),
]

PAPIERE = [
    ("Kaufvertrag", "Schwarz auf weiß, wem das Auto ab der Übergabe gehört. Du unterschreibst vor Ort und behältst dein Exemplar."),
    ("Verwertungsnachweis", "Der Beleg, dass dein Auto ordnungsgemäß verwertet wurde. Ausgestellt wird er vom anerkannten Demontagebetrieb."),
    ("Abmeldung", "Erst mit der Abmeldung enden Kfz-Steuer und Versicherung. Wir melden dein Auto kostenlos für dich ab. Du kannst es auch selbst erledigen, wenn dir das lieber ist."),
]

FRAGEN = [
    ("Muss ich für die Abholung etwas bezahlen?", "Nein. Der Abschleppwagen kommt auf unsere Kosten, egal wo in NRW dein Auto steht."),
    ("Bekomme ich noch Geld für mein Auto?", "Das hängt von Modell, Zustand und Gewicht ab. Ruf an oder schick uns die Eckdaten, dann sagen wir dir vorab, womit du rechnen kannst."),
    ("Wozu brauche ich den Verwertungsnachweis?", "Er ist dein Beleg, dass das Auto fachgerecht verwertet wurde. Für die Abmeldung wird er in der Zulassungsstelle vorgelegt. Das übernehmen wir kostenlos für dich. Mehr dazu steht im <a href=\"{W}ratgeber/verwertungsnachweis/\">Ratgeber zum Verwertungsnachweis</a>."),
    ("Mein Auto springt nicht mehr an. Könnt ihr es trotzdem holen?", "Ja, dafür ist der Abschleppwagen da. Ob der Motor kaputt ist, der TÜV lange abgelaufen oder das Auto seit Jahren im Hof steht, spielt keine Rolle."),
    ("Was muss ich bereitlegen?", "Den Fahrzeugschein, den Fahrzeugbrief und deinen Ausweis. Ist ein Papier nicht mehr auffindbar, sag es uns am Telefon, dann besprechen wir, wie es trotzdem geht."),
    ("Kann ich bei euch auch gebrauchte Teile kaufen?", f"Ja. Um die Autoteile kümmert sich Jusef. Du erreichst ihn von 9 bis 18 Uhr unter {TEILE_TEL}, per Anruf oder WhatsApp."),
    ("Wie schnell bekomme ich einen Termin?", "Oft schon in den nächsten Tagen. Nenn uns deinen Wunschtag, wir richten uns nach dir."),
]

HOERER = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'


def kopf(titel, meta, tiefe=0):
    wurzel = "../" * tiefe
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{meta}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#1c2230">
<link rel="preload" href="{wurzel}fonts/zilla-slab-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{wurzel}style.css">
</head>
<body>
<p class="vorschau">Entwurf von Snackable Ads für nrw-autoverwertung.de. Diese Seite ist noch nicht online.</p>
<header class="oben">
  <a class="marke" href="{wurzel or './'}"><span class="schild">NRW</span><span>Autoverwertung</span></a>
  <nav aria-label="Hauptmenü">
    <a href="{wurzel}#ablauf">Ablauf</a>
    <a href="{wurzel}#verwertung">Was passiert mit dem Auto</a>
    <a href="{wurzel}#papiere">Papiere</a>
    <a href="{wurzel}#orte">Orte</a>
    <a class="nav-teile" href="#teile">Autoteile</a>
  </nav>
  <a class="ruf" href="{TEL_LINK}">{HOERER}<span>{TEL}</span></a>
</header>
<main>
'''


def fuss(tiefe=0):
    wurzel = "../" * tiefe
    return f'''</main>
<footer class="unten">
  <div class="innen">
    <p class="marke"><span class="schild">NRW</span><span>Autoverwertung</span></p>
    <p>Autoverwertung mit kostenloser Abholung in ganz Nordrhein-Westfalen.</p>
    <p><a href="{TEL_LINK}">{TEL}</a> · <a href="{WA_LINK}">WhatsApp</a> · Autoteile (Jusef): <a href="{TEILE_TEL_LINK}" data-klick="teile">{TEILE_TEL}</a> · <a href="{wurzel}ratgeber/verwertungsnachweis/">Ratgeber</a> · <a href="{wurzel}impressum/">Impressum</a></p>
    <p class="schwestern">Vom selben Betrieb: {" · ".join(f'<a href="{u}">{n}</a> ({t})' for n, u, t in SCHWESTERN)}</p>
  </div>
</footer>
<div class="leiste"><a href="{TEL_LINK}">{HOERER} Anrufen</a><a class="wa" href="{WA_LINK}">WhatsApp</a><a class="wa" href="#teile">Autoteile</a></div>
<script src="{wurzel}app.js" defer></script>
</body>
</html>
'''


def formular(ort=""):
    wert = f' value="{ort}"' if ort else ""
    zust = "".join(f"<option>{z}</option>" for z in ["Fährt noch", "Fährt nicht mehr", "Motorschaden", "Unfallschaden", "Ohne TÜV", "Lange gestanden"])
    return f'''<form class="karte" id="anfrage" data-wa="{WA_NR}" autocomplete="on">
      <p class="stempel" aria-hidden="true">Anfrage</p>
      <h2>Auto zur Verwertung anmelden</h2>
      <p class="sub">Vier Angaben reichen. Wir melden uns mit Termin und Preis.</p>
      <div class="feld"><label for="marke">Marke und Modell</label><input id="marke" name="marke" placeholder="z. B. Opel Astra" required></div>
      <div class="zwei">
        <div class="feld"><label for="baujahr">Baujahr</label><input id="baujahr" name="baujahr" inputmode="numeric" placeholder="z. B. 2007"></div>
        <div class="feld"><label for="zustand">Zustand</label><select id="zustand" name="zustand">{zust}</select></div>
      </div>
      <div class="zwei">
        <div class="feld"><label for="ort">PLZ oder Ort</label><input id="ort" name="ort" placeholder="Wo steht das Auto?" required autocomplete="postal-code"{wert}></div>
        <div class="feld"><label for="telefon">Telefon</label><input id="telefon" name="telefon" type="tel" inputmode="tel" placeholder="Für den Rückruf" required autocomplete="tel"></div>
      </div>
      <button class="knopf" type="submit">Anfrage senden</button>
      <p class="status" role="status" aria-live="polite"></p>
      <p class="klein">Lieber sprechen? <a href="{TEL_LINK}">{TEL}</a>. Wir nutzen deine Angaben nur für deine Anfrage.</p>
    </form>'''


def teile_html():
    """Autoteile: steht auf jeder Seite direkt unter dem Kopfbereich, Nummer und Knöpfe sind sofort sichtbar
    (Sarah, 10.12.2026: soll präsenter sein). Die Einzelheiten klappen darunter auf."""
    return f'''<section class="teile" id="teile">
  <div class="innen">
    <div class="teile-kopf">
      <div>
        <p class="ober">Autoteile</p>
        <h2>Du suchst ein gebrauchtes Ersatzteil?</h2>
        <p>Dafür ist Jusef da. Er weiß, was gerade im Regal liegt, und nennt dir gleich den Preis. Erreichbar von 9 bis 18 Uhr.</p>
      </div>
      <div class="teile-ruf">
        <a class="knopf" href="{TEILE_TEL_LINK}" data-klick="teile">{HOERER} Teile anfragen: {TEILE_TEL}</a>
        <a class="knopf hell" href="{TEILE_WA}" data-klick="teile">WhatsApp an Jusef</a>
      </div>
    </div>
    <details>
      <summary>So läuft die Teile-Anfrage</summary>
      <ul class="haken">
        <li>Teile für alle Automarken, je nachdem, was da ist</li>
        <li>Du holst ab oder wir verschicken</li>
        <li>Rücknahme nach Absprache</li>
        <li>Am schnellsten geht es mit Marke, Modell, Baujahr und einem Foto oder der Teilenummer per WhatsApp</li>
      </ul>
    </details>
  </div>
</section>'''


def siegel_html():
    punkte = [("Anerkannter Demontagebetrieb", "Den Verwertungsnachweis stellen wir selbst aus."),
              ("Abholung kostenlos", "Überall in NRW, auch wenn das Auto nicht mehr rollt."),
              ("Geld bei Übergabe", "Erst wird bezahlt, dann laden wir auf."),
              ("Kaufvertrag vor Ort", "Du behältst dein Exemplar.")]
    return '<section class="siegel"><div class="innen">' + "".join(f"<div><b>{t}</b><span>{x}</span></div>" for t, x in punkte) + "</div></section>"


def kosten_html():
    return '''<section id="kosten" class="abschnitt hell">
  <div class="innen">
    <p class="ober">Kosten</p>
    <h2>Was kostet das, und wann gibt es Geld?</h2>
    <div class="kurz">
      <div><b>Abholung: 0 Euro</b>Der Abschleppwagen kommt auf unsere Kosten. Das gilt für jeden Ort in NRW.</div>
      <div><b>Geld für dein Auto</b>Ob und wie viel wir zahlen, hängt von Modell, Zustand und Gewicht ab. Du erfährst es vor dem Termin, nicht erst auf dem Hof.</div>
      <div><b>Abmeldung: 0 Euro</b>Wir melden dein Auto kostenlos für dich ab. Den Weg zur Zulassungsstelle kannst du dir sparen.</div>
    </div>
  </div>
</section>'''


def ablauf_html():
    teile = "".join(f'<li><span class="nr">{i}</span><div><h3>{t}</h3><p>{x}</p></div></li>' for i, (t, x) in enumerate(ABLAUF, 1))
    return f'<ol class="ablauf">{teile}</ol>'


def verwertung_html():
    return "".join(f'<article><span class="nr">{i:02d}</span><h3>{t}</h3><p>{x}</p></article>' for i, (t, x) in enumerate(VERWERTUNG, 1))


def papiere_html():
    return "".join(f'<article class="beleg"><h3>{t}</h3><p>{x}</p></article>' for t, x in PAPIERE)


def fragen_html(fragen, wurzel=""):
    return "".join(f'<details><summary>{f}</summary><p>{a.replace("{W}", wurzel)}</p></details>' for f, a in fragen)


def startseite():
    orte_links = "".join(f'<li><a href="{o["slug"]}/">{o["name"]}</a></li>' for o in STAEDTE)
    regionen = ", ".join(REGIONEN[:-1]) + " und " + REGIONEN[-1]
    meta = ("Autoverwertung in NRW: kostenlose Abholung, Geld bei Übergabe, Kaufvertrag und "
            "Verwertungsnachweis. Auch ohne TÜV, mit Motorschaden oder nach Unfall.")
    return kopf("Autoverwertung in NRW: Abholung, Papiere, Verwertungsnachweis | NRW-Autoverwertung.de", meta) + f'''
<section class="buehne">
  <div class="innen zweispaltig">
    <div>
      <p class="ober">Autoverwertung in Nordrhein-Westfalen</p>
      <h1>Dein altes Auto ordentlich verwertet. Mit allen Papieren.</h1>
      <p class="lead">Wir holen dein Auto kostenlos bei dir ab, überall in NRW. Du bekommst den Kaufvertrag, dein Geld bei der Übergabe und, wenn das Auto verwertet wird, den Verwertungsnachweis.</p>
      <div class="knoepfe">
        <a class="knopf" href="{TEL_LINK}">{HOERER} Jetzt anrufen: {TEL}</a>
        <a class="knopf hell" href="{WA_FOTO}">Foto per WhatsApp schicken</a>
      </div>
      <ul class="haken">
        <li>Abholung kostenlos, auch wenn das Auto nicht mehr rollt</li>
        <li>Erst wird bezahlt, dann laden wir auf</li>
        <li>Wir melden dein Auto kostenlos für dich ab</li>
      </ul>
    </div>
    {formular()}
  </div>
</section>

{siegel_html()}

{teile_html()}

<section id="ablauf" class="abschnitt">
  <div class="innen">
    <p class="ober">Ablauf</p>
    <h2>Vom Anruf bis zum Nachweis in fünf Schritten</h2>
    {ablauf_html()}
  </div>
</section>

<section id="verwertung" class="abschnitt dunkel">
  <div class="innen">
    <p class="ober">Was passiert mit dem Auto</p>
    <h2>So wird ein Altfahrzeug verwertet</h2>
    <p class="einleitung">Ein Auto landet nicht einfach in der Presse. Es wird Schritt für Schritt zerlegt, damit Schadstoffe sicher entsorgt und Rohstoffe wiederverwendet werden.</p>
    <div class="stationen">{verwertung_html()}</div>
  </div>
</section>

<section id="papiere" class="abschnitt">
  <div class="innen">
    <p class="ober">Papiere</p>
    <h2>Drei Unterlagen, die dich absichern</h2>
    <div class="belege">{papiere_html()}</div>
    <p class="hinweis"><strong>Gut zu wissen:</strong> Wird ein Auto verwertet, zieht die Zulassungsstelle Fahrzeugschein und Fahrzeugbrief ein. Dafür legst du dort den Verwertungsnachweis vor. Wie das genau läuft, steht im <a href="ratgeber/verwertungsnachweis/">Ratgeber zum Verwertungsnachweis</a>.</p>
  </div>
</section>

{kosten_html()}

<section id="orte" class="abschnitt">
  <div class="innen">
    <p class="ober">Orte</p>
    <h2>Wir holen in ganz NRW ab</h2>
    <p class="einleitung">{regionen}: Wir kommen zu dir, egal ob Großstadt oder Dorf. Die Abmeldung übernehmen wir. Für diese Orte haben wir außerdem zusammengetragen, wie sie vor Ort läuft, falls du sie selbst machen möchtest.</p>
    <ul class="orte">{orte_links}</ul>
  </div>
</section>

<section id="fragen" class="abschnitt">
  <div class="innen schmal">
    <p class="ober">Fragen</p>
    <h2>Das wollen die meisten vorher wissen</h2>
    {fragen_html(FRAGEN)}
  </div>
</section>

<section class="abschnitt ruf-block">
  <div class="innen">
    <h2>Auto loswerden? Ein Anruf genügt.</h2>
    <div class="knoepfe mitte">
      <a class="knopf" href="{TEL_LINK}">{HOERER} {TEL}</a>
      <a class="knopf hell" href="{WA_LINK}">WhatsApp schreiben</a>
    </div>
  </div>
</section>
''' + fuss()


def stadtseite(o):
    name, kreis, im, kz, nachbarn = o["name"], o["kreis"], o["im"], o["kz"], o["nachbarn"]
    im_ganzen = im.replace("im ", "im ganzen ", 1)
    nachbar_text = ", ".join(nachbarn[:-1]) + " und " + nachbarn[-1]
    fragen = [
        (f"Wo melde ich mein Auto in {name} ab?", f"Das musst du nicht selbst tun: Wir melden dein Auto kostenlos für dich ab. Möchtest du es selbst machen, gehst du zur Zulassungsstelle {im}: {o['stelle']}, {o['adresse']}. {o['termin']}"),
        (f"Muss ich zur Abmeldung selbst nach {name} fahren?", f"Nein. Wir melden dein Auto kostenlos für dich ab. Willst du es doch selbst erledigen: {o['online']} Frag bei einem Auto, das verwertet wird, vorher kurz bei der Zulassungsstelle nach, ob der Online-Weg dafür passt."),
        (f"Holt ihr auch in den Orten rund um {name} ab?", f"Ja. Wir kommen auch nach {nachbar_text} und in die anderen Orte {im}."),
        (f"Mein Auto steht in {name} in einer Tiefgarage oder im Hinterhof. Kommt ihr da ran?", "In den meisten Fällen ja. Schick uns am besten ein Foto vom Stellplatz und von der Zufahrt, dann wissen wir vorher, welches Fahrzeug wir mitbringen."),
    ]
    meta = (f"Autoverwertung {name}: kostenlose Abholung {im}, Verwertungsnachweis vom anerkannten "
            f"Demontagebetrieb, Abmeldung kostenlos durch uns.")
    return kopf(f"Autoverwertung {name}: Abholung, Nachweis und Abmeldung | NRW-Autoverwertung.de", meta, 1) + f'''
<section class="buehne">
  <div class="innen zweispaltig">
    <div>
      <p class="ober"><a href="../#orte">NRW</a> · {kreis} · Kennzeichen {kz}</p>
      <h1>Autoverwertung in {name}. Wir holen ab, du bekommst die Papiere.</h1>
      <p class="lead">Dein Auto steht in {name} oder im Umland und soll weg? Wir holen es kostenlos bei dir ab, zahlen bei der Übergabe und kümmern uns um Kaufvertrag und Verwertungsnachweis.</p>
      <div class="knoepfe">
        <a class="knopf" href="{TEL_LINK}">{HOERER} Jetzt anrufen: {TEL}</a>
        <a class="knopf hell" href="{WA_FOTO}">Foto per WhatsApp schicken</a>
      </div>
      <ul class="haken">
        <li>Abholung in {name} und {im_ganzen}</li>
        <li>Auch ohne TÜV, mit Motorschaden oder nach Unfall</li>
        <li>Abmeldung kostenlos durch uns</li>
      </ul>
    </div>
    {formular(name)}
  </div>
</section>

<section id="abmeldung" class="abschnitt">
  <div class="innen">
    <p class="ober">Abmeldung</p>
    <h2>Abmeldung in {name}: Wir erledigen das für dich</h2>
    <p class="einleitung">Wir melden dein Auto kostenlos ab, du musst dafür nirgends hin. Wenn du es lieber selbst machst, findest du hier alles zur Zulassungsstelle {im}.</p>
    <div class="amt">
      <address>
        <b>{o["stelle"]}</b>
        {o["adresse"]}<br>
        Telefon {o["tel"]}
      </address>
      <dl>
        <dt>Termin</dt><dd>{o["termin"]}</dd>
        <dt>Online</dt><dd>{o["online"]}</dd>
        <dt>Gut zu wissen</dt><dd>{o["extra"]}</dd>
        <dt>Mitbringen</dt><dd>Fahrzeugschein, Fahrzeugbrief, die Kennzeichen und den Verwertungsnachweis, den du von uns bekommst.</dd>
      </dl>
    </div>
    <p class="klein">Angaben von der Website des Kreises (<a href="{o["quelle"]}" rel="noopener">{o["quelle_name"]}</a>), Stand Dezember 2026. Termine und Gebühren können sich ändern, verbindlich ist die Auskunft der Zulassungsstelle.</p>
  </div>
</section>

{teile_html()}

<section class="abschnitt hell">
  <div class="innen">
    <p class="ober">Abholgebiet</p>
    <h2>{name} und Umgebung</h2>
    <p class="einleitung">Wir holen in {name} ab und genauso in {nachbar_text}. Der Abschleppwagen kommt zu dir nach Hause, auf den Firmenhof oder zur Werkstatt, in der das Auto gerade steht.</p>
    <ul class="orte">{"".join(f"<li>{n}</li>" for n in [name] + nachbarn)}</ul>
    <p class="klein">Den ganzen Ablauf in fünf Schritten findest du auf der <a href="../#ablauf">Übersicht für NRW</a>, alles zum Nachweis im <a href="../ratgeber/verwertungsnachweis/">Ratgeber zum Verwertungsnachweis</a>.</p>
  </div>
</section>

<section id="fragen" class="abschnitt">
  <div class="innen schmal">
    <p class="ober">Fragen aus {name}</p>
    <h2>Kurz beantwortet</h2>
    {fragen_html(fragen, "../")}
    <p class="klein"><a href="../">Zur Übersicht: Autoverwertung in NRW</a></p>
  </div>
</section>
''' + fuss(1)


def ratgeber_verwertungsnachweis():
    meta = ("Verwertungsnachweis einfach erklärt: wer ihn ausstellen darf, wozu du ihn bei der Abmeldung "
            "brauchst und was mit Fahrzeugschein und Fahrzeugbrief passiert.")
    return kopf("Verwertungsnachweis: was er ist und wozu du ihn brauchst | NRW-Autoverwertung.de", meta, 2) + f'''
<section class="abschnitt">
  <div class="innen text">
    <p class="ober"><a href="../../">NRW-Autoverwertung</a> · Ratgeber</p>
    <h1>Der Verwertungsnachweis: was er ist und wozu du ihn brauchst</h1>
    <p class="lead">Wenn ein Auto endgültig von der Straße verschwindet, will der Staat wissen, wo es geblieben ist. Der Verwertungsnachweis ist das Papier, das genau das belegt.</p>

    <div class="merke">
      <h2>Das Wichtigste in drei Sätzen</h2>
      <p>Der Verwertungsnachweis bestätigt, dass dein Auto in einem anerkannten Demontagebetrieb gelandet ist. Du legst ihn bei der Abmeldung in der Zulassungsstelle vor. Ohne ihn musst du dort schriftlich erklären, wo das Auto geblieben ist.</p>
    </div>

    <h2>Wer darf den Nachweis ausstellen?</h2>
    <p>Nur ein anerkannter Demontagebetrieb. So steht es in der Altfahrzeug-Verordnung. Ein Händler, eine Werkstatt oder ein Schrottsammler ohne diese Anerkennung darf das nicht. Frag deshalb immer nach, bevor du dein Auto abgibst, ob du am Ende wirklich einen Verwertungsnachweis bekommst.</p>

    <h2>Für welche Fahrzeuge gilt das?</h2>
    <p>Für PKW und für leichte Nutzfahrzeuge wie Transporter. Bei schweren LKW, Bussen oder Anhängern läuft die Abmeldung ohne Verwertungsnachweis.</p>

    <h2>Was passiert bei der Abmeldung?</h2>
    <ol>
      <li>Du gehst mit dem Verwertungsnachweis zur Zulassungsstelle deines Kreises oder deiner Stadt. Vielerorts geht das inzwischen auch online.</li>
      <li>Die Behörde prüft die Angaben auf dem Nachweis und setzt das Auto außer Betrieb.</li>
      <li>Fahrzeugschein und Fahrzeugbrief werden eingezogen und vernichtet.</li>
      <li>Mit der Abmeldung enden Kfz-Steuer und Versicherungspflicht.</li>
    </ol>

    <h2>Und wenn das Auto gar nicht verwertet wird?</h2>
    <p>Nicht jedes alte Auto wird zerlegt. Manche sind zu schade dafür und werden weiterverkauft. Dann gibt es keinen Verwertungsnachweis, sondern einen Kaufvertrag, und du meldest das Auto ganz normal ab. Wir sagen dir vor der Abholung, welcher Weg für dein Auto der richtige ist.</p>

    <h2>So läuft es bei uns</h2>
    <p>Wir holen dein Auto in NRW kostenlos ab. Wird es verwertet, bekommst du von uns den Verwertungsnachweis. Die Abmeldung übernehmen wir kostenlos für dich.</p>
    <div class="knoepfe">
      <a class="knopf" href="{TEL_LINK}">{HOERER} {TEL}</a>
      <a class="knopf hell" href="../../#anfrage">Zum Formular</a>
    </div>
    <p class="klein">Stand: Dezember 2026. Diese Seite erklärt den üblichen Ablauf und ersetzt keine Rechtsberatung. Verbindlich ist, was deine Zulassungsstelle sagt.</p>
  </div>
</section>
''' + fuss(2)


def impressum():
    return kopf("Impressum | NRW-Autoverwertung.de", "Impressum von NRW-Autoverwertung.de.", 1) + f'''
<section class="abschnitt">
  <div class="innen schmal recht">
    <h1>Impressum</h1>
    <p>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</p>
    <p>Bochumer Autohandel<br>Inhaber: Adam El Lahib<br>Dieselstraße 33<br>44805 Bochum<br>Deutschland</p>
    <h2>Kontakt</h2>
    <p>Telefon: <a href="{TEL_LINK}">{TEL}</a><br>E-Mail: {MAIL}</p>
    <h2>Umsatzsteuer-ID</h2>
    <p>Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz: DE453941222</p>
    <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
    <p>Adam El Lahib, Dieselstraße 33, 44805 Bochum</p>
    <p class="klein">Angaben wie auf auto-schrottplatz.de. Vor dem Livegang mit Adam abgleichen, die Datenschutzerklärung folgt mit der fertigen Seite.</p>
  </div>
</section>
''' + fuss(1)


CSS = '''@font-face{font-family:"Zilla";src:url(fonts/zilla-slab-700.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Zilla";src:url(fonts/zilla-slab-600.woff2) format("woff2");font-weight:600;font-display:swap}
@font-face{font-family:"Figtree";src:url(fonts/figtree.woff2) format("woff2");font-weight:300 900;font-display:swap}
:root{--nacht:#1c2230;--nacht-2:#262e40;--papier:#f7f2ea;--karton:#efe7da;--weiss:#fffdf9;--text:#3a3f4b;--leise:#6b7080;--linie:#d9cfbf;--ziegel:#c2401f;--ziegel-tief:#a23318;--breite:1120px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;font:400 17.5px/1.6 "Figtree",system-ui,sans-serif;color:var(--text);background:var(--papier);-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Zilla",Georgia,serif;color:var(--nacht);line-height:1.1;margin:0}
h1{font-size:clamp(34px,5vw,58px);font-weight:700;letter-spacing:-.01em}
h2{font-size:clamp(27px,3.4vw,40px);font-weight:700}
h3{font-size:22px;font-weight:600}
p{margin:0}
a{color:var(--ziegel-tief)}
.innen{max-width:var(--breite);margin:0 auto;padding:0 24px}
.innen.schmal{max-width:780px}
.vorschau{background:#ffe08a;color:#3d2f00;text-align:center;font-size:14px;font-weight:600;padding:7px 14px}
.oben{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:28px;padding:14px max(24px,calc((100vw - var(--breite))/2 + 24px));background:rgba(247,242,234,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--linie)}
.marke{display:inline-flex;align-items:center;gap:10px;font:700 21px/1 "Zilla",serif;color:var(--nacht);text-decoration:none;margin:0}
.schild{background:var(--nacht);color:var(--papier);font:800 14px/1 "Figtree",sans-serif;letter-spacing:.08em;padding:7px 8px 6px;border-radius:5px;border:2px solid var(--nacht);box-shadow:inset 0 0 0 1.5px var(--papier)}
.oben nav{display:flex;gap:22px;margin-left:auto}
.oben nav a{color:var(--text);text-decoration:none;font-weight:600;font-size:15.5px}
.oben nav a:hover{color:var(--ziegel-tief)}
.ruf{display:inline-flex;align-items:center;gap:9px;background:var(--ziegel);color:#fff;text-decoration:none;font-weight:800;padding:11px 18px;border-radius:999px;white-space:nowrap}
.ruf:hover{background:var(--ziegel-tief)}
.ruf svg,.knopf svg,.leiste svg{width:19px;height:19px;flex:none}
.buehne{padding:64px 0 76px;background:linear-gradient(180deg,var(--papier),var(--karton))}
.zweispaltig{display:grid;grid-template-columns:1.1fr .9fr;gap:56px;align-items:start}
.ober{font-size:14px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ziegel-tief);margin-bottom:14px}
.ober a{color:inherit}
.lead{font-size:20px;line-height:1.55;margin-top:22px;max-width:36em}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.knoepfe.mitte{justify-content:center}
.knopf{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:58px;padding:0 26px;border:0;border-radius:12px;background:var(--ziegel);color:#fff;font:800 18.5px/1 "Figtree",sans-serif;text-decoration:none;cursor:pointer}
.knopf:hover{background:var(--ziegel-tief)}
.knopf.hell{background:transparent;color:var(--nacht);box-shadow:inset 0 0 0 2px var(--nacht)}
.knopf.hell:hover{background:var(--nacht);color:var(--papier)}
.haken{list-style:none;padding:0;margin:30px 0 0;display:grid;gap:10px}
.haken li{position:relative;padding-left:30px;font-weight:600;color:var(--nacht)}
.haken li::before{content:"";position:absolute;left:2px;top:.35em;width:14px;height:8px;border-left:3px solid var(--ziegel);border-bottom:3px solid var(--ziegel);transform:rotate(-45deg)}
.karte{position:relative;background:var(--weiss);border:1.5px solid var(--nacht);border-radius:6px;padding:30px 28px 26px;box-shadow:8px 8px 0 var(--nacht)}
.karte h2{font-size:27px}
.karte .sub{margin:8px 0 18px;color:var(--leise)}
.stempel{position:absolute;top:-15px;right:22px;transform:rotate(4deg);background:var(--weiss);border:2.5px solid var(--ziegel);color:var(--ziegel);font:800 13px/1 "Figtree",sans-serif;letter-spacing:.16em;text-transform:uppercase;padding:7px 12px;border-radius:4px}
.feld{display:grid;gap:5px;margin-bottom:13px}
.feld label{font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--nacht)}
.feld input,.feld select{width:100%;min-height:50px;padding:0 13px;border:0;border-bottom:2px solid var(--nacht);border-radius:4px 4px 0 0;background:var(--karton);font:500 17px "Figtree",sans-serif;color:var(--nacht)}
.feld input:focus,.feld select:focus{outline:3px solid rgba(194,64,31,.35);outline-offset:1px}
.zwei{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.karte .knopf{width:100%;margin-top:6px}
.status{min-height:1.2em;margin-top:10px;font-weight:700;color:var(--ziegel-tief)}
.klein{font-size:14.5px;color:var(--leise);margin-top:10px}
.teile{background:var(--nacht);color:#cfd3dc;padding:44px 0 30px}
.teile-kopf{display:grid;grid-template-columns:1.25fr auto;gap:40px;align-items:center}
.teile .ober{color:#ff9a7a}
.teile h2{color:var(--papier);font-size:34px;margin:0}
.teile-kopf p:not(.ober){margin-top:12px;max-width:36em}
.teile-ruf{display:grid;gap:12px}
.teile-ruf .knopf{justify-content:center;font-size:19px;padding:17px 26px}
.teile .knopf.hell{color:var(--papier);box-shadow:inset 0 0 0 2px var(--papier)}
.teile .knopf.hell:hover{background:var(--papier);color:var(--nacht)}
.teile details{border:0;margin:22px 0 0;border-top:1px solid #3b455c}
.teile summary{padding:14px 0;font:600 16px/1.4 "Figtree",sans-serif;color:var(--papier)}
.teile .haken{margin:4px 0 14px;grid-template-columns:1fr 1fr;gap:10px 40px}.teile .haken li{color:var(--papier);font-weight:500}
.teile .haken li::before{border-color:#ff9a7a}
.nav-teile{font-weight:800;color:var(--ziegel) !important}
.abschnitt{padding:84px 0}
.abschnitt.hell{background:var(--karton)}
.abschnitt.dunkel{background:var(--nacht);color:#cfd3dc}
.abschnitt.dunkel h2,.abschnitt.dunkel h3{color:var(--papier)}
.abschnitt.dunkel .ober{color:#ff9a7a}
.einleitung{font-size:19px;max-width:44em;margin-top:16px}
.ablauf{list-style:none;padding:0;margin:44px 0 0;display:grid;gap:0;border-left:3px solid var(--nacht);margin-left:22px}
.ablauf li{position:relative;display:flex;gap:22px;padding:0 0 34px 40px}
.ablauf li:last-child{padding-bottom:0}
.ablauf .nr{position:absolute;left:-24px;top:-4px;width:45px;height:45px;display:grid;place-items:center;background:var(--nacht);color:var(--papier);font:700 21px/1 "Zilla",serif;border-radius:50%;border:4px solid var(--papier)}
.abschnitt.hell .ablauf .nr{border-color:var(--karton)}
.ablauf li:last-child .nr{background:var(--ziegel)}
.ablauf p{margin-top:6px;max-width:40em}
.stationen{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#3b455c;border:1px solid #3b455c;margin-top:44px}
.stationen article{background:var(--nacht-2);padding:28px 24px 30px}
.stationen .nr{display:block;font:700 15px/1 "Figtree",sans-serif;letter-spacing:.14em;color:#ff9a7a;margin-bottom:18px}
.stationen p{margin-top:10px;font-size:16.5px}
.belege{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:40px}
.beleg{background:var(--weiss);border:1.5px solid var(--nacht);border-radius:6px;padding:26px 24px;border-top:9px solid var(--nacht)}
.beleg:nth-child(2){border-top-color:var(--ziegel)}
.beleg p{margin-top:10px}
.hinweis{margin-top:28px;padding:18px 22px;background:var(--karton);border-left:5px solid var(--ziegel);border-radius:0 6px 6px 0;max-width:52em}
.orte{list-style:none;padding:0;margin:32px 0 0;display:flex;flex-wrap:wrap;gap:10px}
.orte li{background:var(--weiss);border:1.5px solid var(--linie);border-radius:999px;padding:8px 18px;font-weight:600;color:var(--nacht)}
.orte li:has(a){border-color:var(--nacht);background:var(--nacht)}
.orte a{color:var(--papier);text-decoration:none}
details{border-bottom:1.5px solid var(--linie)}
details:first-of-type{margin-top:30px;border-top:1.5px solid var(--linie)}
summary{cursor:pointer;list-style:none;padding:20px 40px 20px 0;position:relative;font:600 21px/1.25 "Zilla",serif;color:var(--nacht)}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:4px;top:14px;font:400 30px/1 "Figtree",sans-serif;color:var(--ziegel)}
details[open] summary::after{content:"\\2212"}
details p{padding:0 0 22px;max-width:44em}
.ruf-block{background:var(--karton);text-align:center;border-top:1px solid var(--linie)}
.recht h1{margin-bottom:22px}.recht h2{font-size:23px;margin:30px 0 8px}.recht p{margin-top:8px}
.unten{background:var(--nacht);color:#b9bfcc;padding:46px 0 90px;font-size:16px}
.unten .marke{color:var(--papier);margin-bottom:12px}
.unten .schild{background:var(--papier);color:var(--nacht);border-color:var(--papier);box-shadow:inset 0 0 0 1.5px var(--nacht)}
.unten p{margin-top:6px}.unten a{color:var(--papier)}
.schwestern{margin-top:18px!important;padding-top:16px;border-top:1px solid #3b455c;font-size:14.5px}
.text{max-width:46em}.text h2{font-size:28px;margin:44px 0 12px}.text p{margin-top:14px}.text ul,.text ol{margin:14px 0 0;padding-left:22px}.text li{margin-top:8px}
.merke{margin-top:26px;padding:20px 24px;background:var(--weiss);border:1.5px solid var(--nacht);border-top:9px solid var(--ziegel);border-radius:6px}
.merke h2{margin:0 0 6px!important;font-size:23px!important}
.kurz{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:34px}
.kurz div{border-top:3px solid var(--nacht);padding-top:14px}.kurz b{display:block;font:600 21px/1.2 "Zilla",serif;color:var(--nacht);margin-bottom:6px}
.siegel{background:var(--nacht);color:var(--papier);padding:26px 0}
.siegel .innen{display:grid;grid-template-columns:repeat(4,1fr);gap:26px}
.siegel b{display:block;font:600 19px/1.2 "Zilla",serif;color:#fff;margin-bottom:4px;padding-left:16px;border-left:4px solid var(--ziegel)}
.siegel span{display:block;font-size:15px;opacity:.85;padding-left:20px}
.amt{display:grid;grid-template-columns:minmax(260px,1fr) 2fr;gap:34px;margin-top:34px;align-items:start}
.amt address{font-style:normal;background:var(--nacht);color:var(--papier);padding:26px;border-radius:8px;line-height:1.6}
.amt address b{display:block;font:600 22px/1.25 "Zilla",serif;color:#fff;margin-bottom:10px}
.amt dl{margin:0;display:grid;grid-template-columns:9em 1fr;gap:0}
.amt dt{font-weight:800;color:var(--nacht);padding:14px 0;border-top:1.5px solid var(--linie)}
.amt dd{margin:0;padding:14px 0;border-top:1.5px solid var(--linie)}
.leiste{display:none}
@media (max-width:900px){
  body{font-size:17px}
  .oben nav{display:none}
  .oben{gap:12px;padding:10px 16px}
  .ruf{margin-left:auto;padding:10px 14px;font-size:15px}
  .marke{font-size:18px}
  .zweispaltig{grid-template-columns:1fr;gap:44px}
  .buehne{padding:38px 0 56px}
  .abschnitt{padding:60px 0}
  .teile-kopf{grid-template-columns:1fr;gap:22px}.teile .haken{grid-template-columns:1fr}.teile h2{font-size:28px}
  .stationen{grid-template-columns:1fr 1fr}
  .belege,.kurz,.amt{grid-template-columns:1fr}
  .siegel .innen{grid-template-columns:1fr 1fr}
  .amt dl{grid-template-columns:1fr}.amt dt{padding-bottom:0}.amt dd{border-top:0;padding-top:4px}
  .karte{box-shadow:5px 5px 0 var(--nacht);padding:28px 20px 22px}
  .knoepfe .knopf{width:100%}
  .leiste{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1.2fr 1fr 1fr;background:var(--nacht);padding:8px;gap:8px}
  .leiste a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:50px;border-radius:10px;background:var(--ziegel);color:#fff;font-weight:800;text-decoration:none}
  .leiste a.wa{background:transparent;box-shadow:inset 0 0 0 2px var(--papier);color:var(--papier)}
}
@media (max-width:520px){.stationen{grid-template-columns:1fr}.zwei{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

JS = '''// Entwurf: Das Formular öffnet WhatsApp mit den Angaben. Fertige Seite: Netlify-Formular mit Mail an Adam.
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
    window.open("https://wa.me/" + form.dataset.wa + "?text=" + encodeURIComponent(zeilen.join("\\n")), "_blank", "noopener");
  });
})();
'''


def main():
    ZIEL.mkdir(exist_ok=True)
    (ZIEL / "style.css").write_text(CSS, encoding="utf-8")
    (ZIEL / "app.js").write_text(JS, encoding="utf-8")
    (ZIEL / "index.html").write_text(startseite(), encoding="utf-8")
    for o in STAEDTE:
        (ZIEL / o["slug"]).mkdir(exist_ok=True)
        (ZIEL / o["slug"] / "index.html").write_text(stadtseite(o), encoding="utf-8")
    (ZIEL / "impressum").mkdir(exist_ok=True)
    (ZIEL / "impressum" / "index.html").write_text(impressum(), encoding="utf-8")
    (ZIEL / "ratgeber" / "verwertungsnachweis").mkdir(parents=True, exist_ok=True)
    (ZIEL / "ratgeber" / "verwertungsnachweis" / "index.html").write_text(ratgeber_verwertungsnachweis(), encoding="utf-8")
    print("nrw-autoverwertung geschrieben (Entwurf, noindex):", 3 + len(STAEDTE), "Seiten")


if __name__ == "__main__":
    main()
