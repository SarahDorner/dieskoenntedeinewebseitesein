#!/usr/bin/env python3
"""Baut den Entwurf für nrw-autoverwertung.de (Thema: Verwertung mit Papieren, Region NRW).

Aufruf im Repo-Hauptordner:  python3 quelltext/nrw-autoverwertung/bauen.py
Schreibt nach /nrw-autoverwertung/ (Startseite, 8 Stadtseiten, Ratgeber, Impressum).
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
Der Ordner /nrw-autoverwertung/ ist zugleich die Netlify-Basis der Live-Seite (wie bei autoverwertung.de.com).
Formular: Netlify Forms, danach schickt die Funktion submission-created eine Mail (Einstellungen wie bei der
Ankauf-Seite). Klick-Zähler: Funktion klick.

Livegang: Die leere Datei LIVE neben dieses Skript legen und neu bauen. Dann fallen die Google-Sperre
(noindex) und der gelbe Vorschau-Hinweis weg, robots.txt erlaubt das Lesen und sitemap.xml wird geschrieben.
Impressum, Datenschutz und Danke-Seite bleiben immer auf noindex.
"""
import pathlib
import shutil

HIER = pathlib.Path(__file__).resolve().parent
REPO = HIER.parents[1]
ZIEL = REPO / "nrw-autoverwertung"
DOMAIN = "https://nrw-autoverwertung.de"
LIVE = (HIER / "LIVE").exists()
TEL = "0152 313 444 44"
TEL_LINK = "tel:+4915231344444"
WA_NR = "4915231344444"
WA_LINK = f"https://wa.me/{WA_NR}?text=Hallo%2C%20ich%20m%C3%B6chte%20ein%20Auto%20verwerten%20lassen."
WA_FOTO = f"https://wa.me/{WA_NR}?text=Hallo%2C%20ich%20schicke%20euch%20ein%20Foto%20von%20meinem%20Auto."
MAIL = "info@auto-schrottplatz.de"   # von Sarah bestätigt am 10.12.2026: bleibt so
# Autoteile macht Adams Bruder Jusef über eine eigene Nummer, wie auf den beiden anderen Seiten
# (dort bestätigt am 07.12.2026: alle Marken, je nach Bestand, Abholen oder Versand, 9 bis 18 Uhr; seit 19.12.2026 Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr).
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
    ("Du rufst an oder schreibst uns", "Am Telefon, per WhatsApp oder über das Formular. Marke, Baujahr, Zustand und Standort reichen uns."),
    ("Wir nennen dir Preis und Termin", "Du erfährst vorher, ob wir für dein Auto etwas zahlen oder es kostenlos mitnehmen. Dann legen wir den Tag fest."),
    ("Wir holen das Auto ab", "Mit dem Abschleppwagen, auch wenn das Auto nicht mehr fährt. Die Abholung kostet dich nichts."),
    ("Du bekommst Vertrag und Geld", "Bei der Übergabe unterschreibst du den Kaufvertrag. Zahlen wir etwas für dein Auto, bekommst du das Geld, bevor wir aufladen."),
    ("Wir verwerten und melden ab", "Wird das Auto verwertet, stellen wir den Verwertungsnachweis aus und melden das Auto kostenlos für dich ab."),
]

KOSTEN = [
    ("Abholung, überall in NRW", "kostenlos"),
    ("Abmeldung bei der Zulassungsstelle", "kostenlos, das machen wir für dich"),
    ("Verwertungsnachweis", "kostenlos"),
    ("Dein Auto", "Ob wir etwas dafür zahlen und wie viel, hängt von Modell, Zustand und Gewicht ab. Das erfährst du vor dem Termin."),
]

PAPIERE = [
    ("Kaufvertrag", "Regelt, wem das Auto ab der Übergabe gehört. Du unterschreibst vor Ort und behältst ein Exemplar."),
    ("Verwertungsnachweis", "Belegt, dass dein Auto ordnungsgemäß verwertet wurde. Wir stellen ihn als anerkannter Demontagebetrieb selbst aus."),
    ("Abmeldebescheinigung", "Zeigt, dass das Auto abgemeldet ist. Ab dann enden Kfz-Steuer und Versicherung."),
]

FRAGEN = [
    ("Muss ich für die Abholung etwas bezahlen?", "Nein. Der Abschleppwagen kommt auf unsere Kosten, egal wo in NRW dein Auto steht."),
    ("Bekomme ich noch Geld für mein Auto?", "Das hängt von Modell, Zustand und Gewicht ab. Ruf an oder schick uns die Eckdaten, dann sagen wir dir vorab, womit du rechnen kannst."),
    ("Wozu brauche ich den Verwertungsnachweis?", "Er belegt, dass das Auto fachgerecht verwertet wurde, und wird bei der Abmeldung in der Zulassungsstelle vorgelegt. Das übernehmen wir kostenlos für dich. Mehr dazu steht im <a href=\"{W}ratgeber/verwertungsnachweis/\">Ratgeber zum Verwertungsnachweis</a>."),
    ("Mein Auto springt nicht mehr an. Könnt ihr es trotzdem holen?", "Ja, dafür ist der Abschleppwagen da. Ob der Motor kaputt ist, der TÜV lange abgelaufen oder das Auto seit Jahren im Hof steht, spielt keine Rolle."),
    ("Was muss ich bereitlegen?", "Den Fahrzeugschein, den Fahrzeugbrief und deinen Ausweis. Ist ein Papier nicht mehr auffindbar, sag es uns am Telefon, dann besprechen wir, wie es trotzdem geht."),
    ("Kann ich bei euch auch gebrauchte Teile kaufen?", f"Ja. Um die Autoteile kümmert sich Jusef. Du erreichst ihn Montag bis Freitag von 9 bis 18 Uhr und samstags von 9 bis 16 Uhr unter {TEILE_TEL}, per Anruf oder WhatsApp."),
    ("Wie schnell bekomme ich einen Termin?", "Oft schon in den nächsten Tagen. Nenn uns deinen Wunschtag, wir richten uns nach dir."),
]

HOERER = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'

# Gestaltung (Sarah, 10.12.2026: soll nicht nach KI aussehen). Bewusst schlicht wie der Auftritt eines Betriebs:
# Moosgrün und Weiß, Signalgelb nur für die Telefonnummer (wie die Beschriftung am Abschleppwagen),
# Schrift Barlow und Barlow Condensed (Verkehrsschild-Anmutung). Keine Kartenraster, keine Großbuchstaben-
# Etiketten über Überschriften, keine Häkchenlisten, keine Aufklapp-Fragen, keine Mittelpunkte als Trenner.
# Das eine auffällige Element ist die große Telefonnummer im Kopfbereich.


def kopf(titel, meta, tiefe=0, teile_anker=None, pfad="", index=True):
    """pfad = Adresse ab der Startseite (für canonical), index=False hält die Seite immer aus Google raus."""
    wurzel = "../" * tiefe
    teile_anker = teile_anker or f"{wurzel}#teile"
    sperre = "" if (LIVE and index) else '<meta name="robots" content="noindex, nofollow">\n'
    kanon = f'<link rel="canonical" href="{DOMAIN}/{pfad}">\n' if (LIVE and index) else ""
    bing = '<meta name="msvalidate.01" content="112D91FB7B50BC539776B4D797F401CD">\n' if (LIVE and index and pfad == "") else ""
    hinweis = "" if LIVE else '<p class="vorschau">Entwurf von Snackable Ads für nrw-autoverwertung.de. Diese Seite ist noch nicht online.</p>\n'
    og = (f'<meta property="og:type" content="website">\n<meta property="og:title" content="{titel}">\n'
          f'<meta property="og:description" content="{meta}">\n<meta property="og:locale" content="de_DE">\n')
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{meta}">
{bing}{sperre}{kanon}{og}<meta name="theme-color" content="#1f4a3a">
<link rel="icon" href="{wurzel}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{wurzel}apple-touch-icon.png">
<link rel="preload" href="{wurzel}fonts/barlow-condensed-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{wurzel}style.css">
</head>
<body>
{hinweis}<header class="kopf">
  <div class="innen">
    <a class="marke" href="{wurzel or './'}">NRW-Autoverwertung</a>
    <nav aria-label="Hauptmenü">
      <a href="{wurzel}#ablauf">Ablauf</a>
      <a href="{wurzel}#kosten">Kosten</a>
      <a href="{teile_anker}">Autoteile</a>
      <a href="{wurzel}#orte">Orte</a>
      <a href="{wurzel}#fragen">Fragen</a>
    </nav>
    <a class="kopf-tel" href="{TEL_LINK}">{TEL}</a>
  </div>
</header>
<main>
'''


def fuss(tiefe=0):
    wurzel = "../" * tiefe
    schwestern = " und ".join(f'<a href="{u}">{n}</a> ({t})' for n, u, t in SCHWESTERN)
    return f'''</main>
<footer class="fuss">
  <div class="innen fuss-raster">
    <div>
      <p class="marke">NRW-Autoverwertung</p>
      <p>Autoverwertung mit kostenloser Abholung in ganz Nordrhein-Westfalen.</p>
    </div>
    <div>
      <p>Autos: <a href="{TEL_LINK}">{TEL}</a>, Anruf oder <a href="{WA_LINK}">WhatsApp</a></p>
      <p>Autoteile bei Jusef: <a href="{TEILE_TEL_LINK}" data-klick="teile">{TEILE_TEL}</a>, Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr</p>
    </div>
    <div>
      <p><a href="{wurzel}ratgeber/verwertungsnachweis/">Ratgeber Verwertungsnachweis</a><br><a href="{wurzel}impressum/">Impressum</a><br><a href="{wurzel}datenschutz/">Datenschutz</a></p>
      <p class="klein">Vom selben Betrieb: {schwestern}.</p>
    </div>
  </div>
</footer>
<div class="leiste"><a class="gelb" href="{TEL_LINK}">{HOERER} Anrufen</a><a href="{WA_LINK}">WhatsApp</a><a href="{wurzel}#teile">Autoteile</a></div>
<script src="{wurzel}app.js" defer></script>
</body>
</html>
'''


def ruf_gross():
    return f'''<p class="ruf-gross"><span>Anruf oder WhatsApp</span><a href="{TEL_LINK}">{TEL}</a></p>
      <p class="ruf-zusatz">Erreichbar Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr. Am schnellsten geht es mit einem <a href="{WA_FOTO}">Foto per WhatsApp</a>.</p>'''


def formular(ort="", tiefe=0):
    wurzel = "../" * tiefe
    wert = f' value="{ort}"' if ort else ""
    zust = "".join(f"<option>{z}</option>" for z in ["Fährt noch", "Fährt nicht mehr", "Motorschaden", "Unfallschaden", "Ohne TÜV", "Lange gestanden"])
    return f'''<form class="anfrage" id="anfrage" name="anfrage" method="POST" action="/danke/" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="website" data-tel="{TEL}" data-tel-link="{TEL_LINK}" data-wa-link="{WA_FOTO}" autocomplete="on">
      <input type="hidden" name="form-name" value="anfrage">
      <p class="falle"><label>Bitte leer lassen <input name="website" tabindex="-1" autocomplete="off"></label></p>
      <h2>Auto anmelden</h2>
      <p class="sub">Wir rufen dich zurück und nennen dir Preis und Termin.</p>
      <div class="feld"><label for="marke">Marke und Modell</label><input id="marke" name="marke" placeholder="z. B. Opel Astra" required></div>
      <div class="zwei">
        <div class="feld"><label for="baujahr">Baujahr</label><input id="baujahr" name="baujahr" inputmode="numeric" placeholder="z. B. 2007"></div>
        <div class="feld"><label for="zustand">Zustand</label><select id="zustand" name="zustand">{zust}</select></div>
      </div>
      <div class="zwei">
        <div class="feld"><label for="ort">PLZ oder Ort</label><input id="ort" name="ort" placeholder="Wo steht das Auto?" required autocomplete="postal-code"{wert}></div>
        <div class="feld"><label for="telefon">Telefon</label><input id="telefon" name="telefon" type="tel" inputmode="tel" placeholder="Für den Rückruf" required autocomplete="tel"></div>
      </div>
      <div class="feld">
        <label for="fotos">Fotos vom Auto (bis zu 3, freiwillig)</label>
        <input id="fotos" type="file" accept="image/*" multiple>
        <input class="falle" type="file" name="foto1" tabindex="-1" aria-hidden="true"><input class="falle" type="file" name="foto2" tabindex="-1" aria-hidden="true"><input class="falle" type="file" name="foto3" tabindex="-1" aria-hidden="true">
        <input type="hidden" name="seite" value="">
      </div>
      <button class="knopf" type="submit">Anfrage senden</button>
      <p class="status" role="status" aria-live="polite"></p>
      <p class="klein">Wir nutzen deine Angaben nur für deine Anfrage. Mehr dazu im <a href="{wurzel}datenschutz/">Datenschutz</a>.</p>
    </form>'''


def teile_html(wurzel=""):
    """Autoteile: auf jeder Seite direkt unter dem Kopfbereich, Nummer und Knöpfe sofort sichtbar
    (Sarah, 10.12.2026: soll präsent sein)."""
    return f'''<section class="teile" id="teile">
  <div class="innen teile-raster">
    {foto("reifen", wurzel, "teile-foto", "14rem")}
    <div>
      <h2>Gebrauchte Autoteile</h2>
      <p>Für Ersatzteile ist Jusef zuständig, er hat eine eigene Nummer. Er sagt dir gleich, ob dein Teil da ist und was es kostet. Du erreichst ihn Montag bis Freitag von 9 bis 18 Uhr und samstags von 9 bis 16 Uhr.</p>
      <p class="klein">Teile für alle Marken, je nachdem, was da ist. Abholen oder Versand, Rücknahme nach Absprache. Am schnellsten geht es per WhatsApp mit Marke, Modell, Baujahr und einem Foto oder der Teilenummer.</p>
    </div>
    <div class="teile-knoepfe">
      <a class="knopf" href="{TEILE_TEL_LINK}" data-klick="teile">{HOERER} Jusef anrufen: {TEILE_TEL}</a>
      <a class="knopf rand" href="{TEILE_WA}" data-klick="teile">WhatsApp an Jusef</a>
    </div>
  </div>
</section>'''


# Fotos von Adam (Drive-Ordner, aufgenommen am 10.12.2026 auf seinem Hof). Zugeschnitten, Metadaten entfernt,
# auf dem Stapel-Foto der Schriftzug einer fremden Pizzeria verwischt, beim Reifenlager der Mitarbeiter
# im Hintergrund herausgeschnitten. Bewusst ohne Filter, Schatten oder runde Ecken: echte Betriebsfotos.
FOTOS = {
    "hof": ("hof-altautos", (700, 467), (1200, 800), "Gestapelte Altautos auf dem Hof vor einer Betonwand, oben ein gelbes Auto",
            "Altautos auf unserem Hof, bevor sie zerlegt werden."),
    "bagger": ("bagger-hof", (900, 397), (1600, 706), "Ein gelber Umschlagbagger hebt ein dunkelblaues Auto über einen Berg aus Autoschrott",
               "Auf dem Hof bewegt der Umschlagbagger die Fahrzeuge."),
    "oel": ("trockenlegen", (500, 625), (800, 1000), "Altes Öl läuft aus einem Auto auf der Hebebühne in einen Auffangtrichter",
            "Trockenlegen: Das Öl läuft in den Auffangtrichter, nicht in den Boden."),
    # Neue Fotos vom 21.12.2026 (per WhatsApp von Adam). Firmenaufschrift auf einem fremden Auto verwischt.
    "greifer": ("greifer-stapel", (700, 467), (1200, 800), "Ein blauer Greifer packt eine leere Karosse aus einem Stapel bunter, flach gedrückter Autos",
                "Die leeren Karossen werden gestapelt und gehen als Stahlschrott zum Einschmelzen."),
    "hof2": ("hof-bagger-lada", (700, 467), (1200, 800), "Ein alter grüner Geländewagen ohne Räder vor gestapelten Altautos, dahinter ein gelber Bagger und ein blauer Greifer",
             "Zwischen den Schrottbergen: Hier wird jedes Auto zerlegt und sortiert."),
    "lada": ("lada-verwertung", (700, 467), (1200, 800), "Ein alter grüner Geländewagen ohne Räder steht auf dem Hof, daneben liegen ausgebaute Teile",
             "Ein Altauto auf dem Hof, bereit zum Zerlegen. Nach der Verwertung gibt es den Verwertungsnachweis."),
    "reifen": ("teilelager-reifen", (500, 375), (800, 600), "Gestapelte gebrauchte Reifen und Felgen in einer Halle",
               "Aus dem Teilelager: Reifen und Felgen."),
}


def foto(schluessel, wurzel="", klasse="", sizes="(max-width: 900px) 100vw, 440px"):
    datei, (kb, kh), (gb, gh), alt, unterschrift = FOTOS[schluessel]
    return (f'<figure class="foto {klasse}"><img src="{wurzel}bilder/{datei}-{kb}.jpg" '
            f'srcset="{wurzel}bilder/{datei}-{kb}.jpg {kb}w, {wurzel}bilder/{datei}-{gb}.jpg {gb}w" sizes="{sizes}" '
            f'width="{kb}" height="{kh}" alt="{alt}" loading="lazy" decoding="async">'
            f'<figcaption>{unterschrift}</figcaption></figure>')


def stadt_foto(slug):
    # Fest nach der Reihenfolge der Städte verteilt, damit nicht alle Stadtseiten dasselbe Bild zeigen.
    # Das Hof-Foto der Startseite kommt dabei am seltensten vor.
    wahl = ("greifer", "hof2", "hof")
    return wahl[[o["slug"] for o in STAEDTE].index(slug) % len(wahl)]


def schritte_html():
    return '<ol class="schritte">' + "".join(f"<li><div><h3>{t}</h3><p>{x}</p></div></li>" for t, x in ABLAUF) + "</ol>"


def tabelle(zeilen, kopf_links, kopf_rechts):
    rumpf = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in zeilen)
    return f'<table class="liste"><thead><tr><th scope="col">{kopf_links}</th><th scope="col">{kopf_rechts}</th></tr></thead><tbody>{rumpf}</tbody></table>'


def fragen_html(fragen, wurzel=""):
    return "".join(f'<div class="frage"><h3>{f}</h3><p>{a.replace("{W}", wurzel)}</p></div>' for f, a in fragen)


def startseite():
    orte_links = "".join(f'<li><a href="{o["slug"]}/">{o["name"]}</a></li>' for o in STAEDTE)
    regionen = ", ".join(REGIONEN[:-1]) + " oder " + REGIONEN[-1]
    meta = ("Autoverwertung in NRW: kostenlose Abholung, Verwertungsnachweis vom anerkannten Demontagebetrieb, "
            "Abmeldung kostenlos. Auch ohne TÜV oder mit Motorschaden.")
    return kopf("Autoverwertung in NRW: Abholung, Papiere, Verwertungsnachweis", meta) + f'''
<section class="buehne">
  <div class="innen buehne-raster">
    <div>
      <h1>Autoverwertung in NRW</h1>
      <p class="lead">Wir holen dein altes Auto kostenlos ab, überall in Nordrhein-Westfalen und auch, wenn es nicht mehr fährt. Als anerkannter Demontagebetrieb stellen wir den Verwertungsnachweis selbst aus und melden das Auto kostenlos für dich ab.</p>
      {ruf_gross()}
    </div>
    {formular()}
  </div>
</section>

{teile_html()}

<section id="ablauf" class="abschnitt">
  <div class="innen mit-foto">
    <div class="mit-text">
      <h2>So läuft es ab</h2>
      {schritte_html()}
    </div>
    {foto("hof")}
  </div>
</section>

<section id="verwertung" class="abschnitt grau">
  <div class="innen mit-foto">
    <div class="mit-text">
    <h2>Was mit deinem Auto passiert</h2>
    <p>Zuerst lassen wir alles ab, was nicht in die Umwelt darf: Öl, Kraftstoff, Kühl- und Bremsflüssigkeit. Batterie und Airbags werden gesichert ausgebaut. Danach bauen wir aus, was noch gut ist. Diese Teile gehen als Gebrauchtteile an andere Autofahrer.</p>
    <p>Reifen, Glas, Kunststoffe und Katalysator werden getrennt, weil jedes Material anders verwertet wird. Die leere Karosse wird am Ende gepresst und als Stahlschrott eingeschmolzen.</p>
    <p>Wer den Verwertungsnachweis ausstellen darf und was bei der Abmeldung passiert, steht im <a href="ratgeber/verwertungsnachweis/">Ratgeber zum Verwertungsnachweis</a>.</p>
    </div>
    {foto("oel", "", "hoch", "(max-width: 900px) 100vw, 360px")}
  </div>
  <div class="innen">
    {foto("bagger", "", "breit", "(max-width: 1150px) 100vw, 1104px")}
  </div>
</section>

<section id="kosten" class="abschnitt">
  <div class="innen spalte">
    <h2>Kosten</h2>
    {tabelle(KOSTEN, "Was", "Was es dich kostet")}
    <h2 id="papiere">Diese Papiere bekommst du</h2>
    {tabelle(PAPIERE, "Papier", "Wozu es gut ist")}
  </div>
</section>

<section id="orte" class="abschnitt grau">
  <div class="innen spalte">
    <h2>Hier holen wir ab</h2>
    <p>Überall in Nordrhein-Westfalen, ob im {regionen}, in der Großstadt oder auf dem Dorf. Für diese Orte haben wir aufgeschrieben, wie die Abmeldung vor Ort läuft, falls du sie selbst machen möchtest:</p>
    <ul class="ortliste">{orte_links}</ul>
  </div>
</section>

<section id="fragen" class="abschnitt">
  <div class="innen spalte">
    <h2>Häufige Fragen</h2>
    {fragen_html(FRAGEN)}
  </div>
</section>
''' + fuss()


def stadtseite(o):
    name, kreis, im, nachbarn = o["name"], o["kreis"], o["im"], o["nachbarn"]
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
    return kopf(f"Autoverwertung {name}: Abholung, Nachweis und Abmeldung", meta, 1, "#teile", f"{o['slug']}/") + f'''
<section class="buehne">
  <div class="innen buehne-raster">
    <div>
      <p class="pfad"><a href="../">NRW-Autoverwertung</a> / {name}</p>
      <h1>Autoverwertung in {name}</h1>
      <p class="lead">Wir holen dein Auto in {name} und {im_ganzen} kostenlos ab, auch wenn es nicht mehr fährt. Den Verwertungsnachweis stellen wir selbst aus, die Abmeldung machen wir kostenlos für dich.</p>
      {ruf_gross()}
    </div>
    {formular(name, 1)}
  </div>
</section>

{teile_html("../")}

<section id="abmeldung" class="abschnitt">
  <div class="innen spalte">
    <h2>Abmeldung in {name}</h2>
    <p>Die Abmeldung übernehmen wir kostenlos, du musst dafür nirgends hin. Wenn du sie lieber selbst machst, findest du hier alles zur Zulassungsstelle {im}.</p>
    <dl class="amt">
      <dt>Stelle</dt><dd>{o["stelle"]}</dd>
      <dt>Adresse</dt><dd>{o["adresse"]}</dd>
      <dt>Telefon</dt><dd>{o["tel"]}</dd>
      <dt>Termin</dt><dd>{o["termin"]}</dd>
      <dt>Online</dt><dd>{o["online"]}</dd>
      <dt>Außerdem</dt><dd>{o["extra"]}</dd>
      <dt>Mitbringen</dt><dd>Fahrzeugschein, Fahrzeugbrief, die Kennzeichen und den Verwertungsnachweis, den du von uns bekommst.</dd>
    </dl>
    <p class="klein">Angaben von der Website des Kreises (<a href="{o["quelle"]}" rel="noopener">{o["quelle_name"]}</a>), Stand Dezember 2026. Termine und Gebühren können sich ändern, verbindlich ist die Auskunft der Zulassungsstelle.</p>
  </div>
</section>

<section class="abschnitt grau">
  <div class="innen mit-foto">
    <div class="mit-text">
    <h2>Abholung rund um {name}</h2>
    <p>Wir holen in {name} ab und genauso in {nachbar_text}. Der Abschleppwagen kommt zu dir nach Hause, auf den Firmenhof oder zur Werkstatt, in der das Auto gerade steht.</p>
    <p>Wie es nach deinem Anruf weitergeht, steht auf der <a href="../#ablauf">Übersichtsseite für NRW</a>. Alles zum Nachweis findest du im <a href="../ratgeber/verwertungsnachweis/">Ratgeber zum Verwertungsnachweis</a>.</p>
    </div>
    {foto(stadt_foto(o["slug"]), "../")}
  </div>
</section>

<section id="fragen" class="abschnitt">
  <div class="innen spalte">
    <h2>Häufige Fragen</h2>
    {fragen_html(fragen, "../")}
  </div>
</section>
''' + fuss(1)


def ratgeber_verwertungsnachweis():
    meta = ("Verwertungsnachweis einfach erklärt: wer ihn ausstellen darf, wozu du ihn bei der Abmeldung "
            "brauchst und was mit Fahrzeugschein und Fahrzeugbrief passiert.")
    return kopf("Verwertungsnachweis: was er ist und wozu du ihn brauchst", meta, 2, pfad="ratgeber/verwertungsnachweis/") + f'''
<section class="buehne schmal-buehne">
  <div class="innen spalte">
    <p class="pfad"><a href="../../">NRW-Autoverwertung</a> / Ratgeber</p>
    <h1>Der Verwertungsnachweis: was er ist und wozu du ihn brauchst</h1>
    <p class="lead">Wenn ein Auto endgültig von der Straße verschwindet, will der Staat wissen, wo es geblieben ist. Der Verwertungsnachweis ist das Papier, das genau das belegt.</p>
  </div>
</section>
<section class="abschnitt">
  <div class="innen spalte text">
    <p>Kurz gesagt: Der Verwertungsnachweis bestätigt, dass dein Auto in einem anerkannten Demontagebetrieb gelandet ist. Er wird bei der Abmeldung in der Zulassungsstelle vorgelegt. Ohne ihn musst du dort schriftlich erklären, wo das Auto geblieben ist.</p>
    {foto("lada", "../../", "im-text", "(max-width: 900px) 100vw, 704px")}

    <h2>Wer darf den Nachweis ausstellen?</h2>
    <p>Nur ein anerkannter Demontagebetrieb. So steht es in der Altfahrzeug-Verordnung. Ein Händler, eine Werkstatt oder ein Schrottsammler ohne diese Anerkennung darf das nicht. Frag deshalb immer nach, bevor du dein Auto abgibst, ob du am Ende wirklich einen Verwertungsnachweis bekommst.</p>

    <h2>Für welche Fahrzeuge gilt das?</h2>
    <p>Für PKW und für leichte Nutzfahrzeuge wie Transporter. Bei schweren LKW, Bussen oder Anhängern läuft die Abmeldung ohne Verwertungsnachweis.</p>

    <h2>Was passiert bei der Abmeldung?</h2>
    <ol>
      <li>Der Verwertungsnachweis wird bei der Zulassungsstelle vorgelegt. Vielerorts geht das inzwischen auch online.</li>
      <li>Die Behörde prüft die Angaben auf dem Nachweis und setzt das Auto außer Betrieb.</li>
      <li>Fahrzeugschein und Fahrzeugbrief werden eingezogen und vernichtet.</li>
      <li>Mit der Abmeldung enden Kfz-Steuer und Versicherungspflicht.</li>
    </ol>

    <h2>Und wenn das Auto gar nicht verwertet wird?</h2>
    <p>Nicht jedes alte Auto wird zerlegt. Manche sind zu schade dafür und werden weiterverkauft. Dann gibt es keinen Verwertungsnachweis, sondern einen Kaufvertrag, und das Auto wird ganz normal abgemeldet. Wir sagen dir vor der Abholung, welcher Weg für dein Auto der richtige ist.</p>

    <h2>So läuft es bei uns</h2>
    <p>Wir holen dein Auto in NRW kostenlos ab. Wird es verwertet, bekommst du von uns den Verwertungsnachweis. Die Abmeldung übernehmen wir kostenlos für dich.</p>
    <p class="knoepfe"><a class="knopf" href="{TEL_LINK}">{HOERER} {TEL} anrufen</a> <a class="knopf rand" href="../../#anfrage">Zum Formular</a></p>
    <p class="klein">Stand: Dezember 2026. Diese Seite erklärt den üblichen Ablauf und ersetzt keine Rechtsberatung. Verbindlich ist, was deine Zulassungsstelle sagt.</p>
  </div>
</section>
''' + fuss(2)


def impressum():
    return kopf("Impressum | NRW-Autoverwertung.de", "Impressum von NRW-Autoverwertung.de.", 1, index=False) + f'''
<section class="abschnitt">
  <div class="innen spalte text">
    <h1>Impressum</h1>
    <p>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</p>
    <p>Bochumer Autohandel<br>Inhaber: Adam El Lahib<br>Dieselstraße 33<br>44805 Bochum<br>Deutschland</p>
    <h2>Kontakt</h2>
    <p>Telefon: <a href="{TEL_LINK}">{TEL}</a><br>E-Mail: {MAIL}</p>
    <h2>Umsatzsteuer-ID</h2>
    <p>Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz: DE453941222</p>
    <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
    <p>Adam El Lahib, Dieselstraße 33, 44805 Bochum</p>
  </div>
</section>
''' + fuss(1)


STAND = "Dezember 2026"


def datenschutz():
    return kopf("Datenschutz | NRW-Autoverwertung.de", "Datenschutzerklärung von NRW-Autoverwertung.de.", 1, index=False) + f"""
<section class="abschnitt">
  <div class="innen spalte text">
    <h1>Datenschutz</h1>
    <p class="klein">Stand: {STAND}</p>
    <p>Hier steht, welche Daten wir verarbeiten, wenn du diese Website besuchst oder uns eine Anfrage schickst. Kurz gesagt: Wir setzen keine Cookies, nutzen keine Werbedienste und verwenden deine Angaben nur, um dein Auto abzuholen, zu verwerten und abzumelden.</p>

    <h2>Wer ist verantwortlich?</h2>
    <p>Adam El Lahib<br>Bochumer Autohandel<br>Dieselstraße 33<br>44805 Bochum<br>Telefon: <a href="{TEL_LINK}">{TEL}</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>

    <h2>Hosting und Server-Protokolle</h2>
    <p>Diese Website liegt bei Netlify (Netlify, Inc., San Francisco, USA). Wenn du eine Seite aufrufst, verarbeitet Netlify technisch notwendige Daten: deine IP-Adresse, Datum und Uhrzeit, die aufgerufene Seite und Angaben zu Browser und Gerät. Das ist nötig, um die Seite auszuliefern und sie vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DS-GVO. Unser berechtigtes Interesse ist der sichere und stabile Betrieb der Website.</p>
    <p>Netlify verarbeitet Daten auch auf Servern in den USA. Mit Netlify besteht ein Vertrag zur Auftragsverarbeitung.</p>

    <h2>Anfrageformular</h2>
    <p>Wenn du das Anfrageformular nutzt, verarbeiten wir deine Angaben: Marke und Modell, Baujahr, Zustand, Ort, deine Telefonnummer und auf Wunsch bis zu drei Fotos. Wir brauchen sie, um dich zurückzurufen, dir einen Preis zu nennen und einen Abholtermin abzustimmen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DS-GVO (Schritte vor einem Vertrag).</p>
    <p>Technisch läuft das Formular über Netlify Forms. Deine Angaben und Fotos werden dort gespeichert und uns per E-Mail zugeschickt. Fotos verkleinert dein Browser vor dem Senden.</p>

    <h2>Telefon, E-Mail und WhatsApp</h2>
    <p>Rufst du uns an oder schreibst du uns eine E-Mail, verarbeiten wir deine Angaben, um dein Anliegen zu bearbeiten (Art. 6 Abs. 1 lit. b DS-GVO). Das gilt auch für Anfragen zu Autoteilen unter der Nummer von Jusef.</p>
    <p>Die WhatsApp-Knöpfe auf dieser Website sind einfache Links. Erst wenn du darauf tippst, öffnet sich WhatsApp. Ab dann gelten die Datenschutzregeln von WhatsApp (WhatsApp Ireland Limited). Wenn du das nicht möchtest, ruf uns an oder nutze das Formular.</p>

    <h2>Cookies, Statistik und Schriften</h2>
    <p>Diese Website setzt keine Cookies und nutzt keine Werbedienste. Deshalb gibt es auch kein Cookie-Banner. Schriften, Grafiken und Skripte laden wir vom eigenen Speicherplatz, nicht von Servern Dritter.</p>
    <p>Wir zählen, wie oft auf Anruf- und WhatsApp-Knöpfe getippt wird und auf welcher Seite. Dabei speichern wir nur die Art des Klicks und die Seite, keine Telefonnummer, keinen Namen und keine IP-Adresse. So sehen wir, ob die Kontaktwege gut zu finden sind. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DS-GVO.</p>

    <h2>Weitergabe von Daten</h2>
    <p>Wir verkaufen deine Daten nicht und geben sie nicht zu Werbezwecken weiter. Eine Weitergabe gibt es nur, soweit sie für Abholung, Verwertung und Abmeldung deines Autos nötig ist (zum Beispiel an die Zulassungsstelle) oder ein Gesetz sie vorschreibt.</p>

    <h2>Wie lange speichern wir?</h2>
    <p>Anfragen, aus denen kein Auftrag wird, löschen wir, sobald sie erledigt sind. Kaufverträge und Nachweise bewahren wir so lange auf, wie es Handels- und Steuerrecht verlangen.</p>

    <h2>Deine Rechte</h2>
    <p>Du kannst Auskunft über deine gespeicherten Daten verlangen, falsche Angaben berichtigen lassen, die Löschung oder Einschränkung der Verarbeitung verlangen, der Verarbeitung widersprechen und deine Daten in einem gängigen Format erhalten. Schreib uns dafür einfach an <a href="mailto:{MAIL}">{MAIL}</a>.</p>
    <p>Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel bei der Landesbeauftragten für Datenschutz und Informationsfreiheit Nordrhein-Westfalen.</p>

    <h2>Änderungen</h2>
    <p>Wenn sich an der Website etwas ändert, passen wir diese Erklärung an. Hier steht immer die aktuelle Fassung.</p>
  </div>
</section>
""" + fuss(1)


def danke():
    """Ziel des Formulars, falls das Skript nicht läuft (ohne Skript schickt der Browser das Formular klassisch ab)."""
    return kopf("Danke | NRW-Autoverwertung.de", "Deine Anfrage ist angekommen.", 1, index=False) + f"""
<section class="abschnitt">
  <div class="innen spalte text">
    <h1>Danke, deine Anfrage ist da.</h1>
    <p>Wir rufen dich so schnell wie möglich zurück.</p>
    <p class="knoepfe"><a class="knopf" href="{TEL_LINK}">{HOERER} Eilig? {TEL} anrufen</a> <a class="knopf rand" href="../">Zur Startseite</a></p>
  </div>
</section>
""" + fuss(1)


def nicht_gefunden():
    """404-Seite. Netlify liefert sie unter jeder Adresse aus, deshalb feste Pfade ab der Hauptadresse."""
    seite = kopf("Seite nicht gefunden | NRW-Autoverwertung.de", "Diese Seite gibt es nicht.", 0, index=False) + f"""
<section class="abschnitt">
  <div class="innen spalte text">
    <h1>Diese Seite gibt es nicht (mehr).</h1>
    <p>Vielleicht hat sich die Adresse geändert. Dein Auto holen wir trotzdem ab, überall in NRW und kostenlos.</p>
    <p class="knoepfe"><a class="knopf" href="{TEL_LINK}">{HOERER} {TEL} anrufen</a> <a class="knopf rand" href="/">Zur Startseite</a></p>
  </div>
</section>
""" + fuss(0)
    for alt, neu in (('href="style.css"', 'href="/style.css"'), ('href="favicon.svg"', 'href="/favicon.svg"'),
                     ('href="apple-touch-icon.png"', 'href="/apple-touch-icon.png"'), ('href="fonts/', 'href="/fonts/'),
                     ('src="app.js"', 'src="/app.js"'), ('href="./"', 'href="/"'), ('href="#', 'href="/#'),
                     ('href="ratgeber/', 'href="/ratgeber/'), ('href="impressum/', 'href="/impressum/'), ('href="datenschutz/', 'href="/datenschutz/')):
        seite = seite.replace(alt, neu)
    return seite


WEITERLEITUNGEN = """# Weiterleitungen für nrw-autoverwertung.de (Netlify). Erzeugt von quelltext/nrw-autoverwertung/bauen.py.
# Die frühere WordPress-Seite zeigte seit mindestens Januar 2025 nur noch "Wartungsarbeiten". Ihre alten Adressen
# sind unbekannt, deshalb landen alle Adressen ohne eigene Datei auf der Startseite (wie bei autoverwertung.de.com).
# Die Regeln greifen nur, wenn es unter der Adresse keine Datei gibt. Bewusst mit Platzhaltern statt /*,
# eine Regel /* nach / wertet Netlify als Schleife und wendet sie nicht an.
/kontakt            /#anfrage           301
/kontakt/           /#anfrage           301
/datenschutzerklaerung/  /datenschutz/  301
/:eins              /   301
/:eins/:zwei        /   301
/:eins/:zwei/:drei  /   301
"""

NETLIFY_TOML = """# Netlify-Einstellungen für nrw-autoverwertung.de.
# Im Netlify-Projekt als Basisordner "nrw-autoverwertung" eintragen. Kein Build-Befehl nötig.
[build]
  publish = "."

[functions]
  directory = "netlify/functions"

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
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="4" fill="#1f4a3a"/><path d="M8 25V7h3.6l7.2 11.2V7H22.4v18h-3.6L11.6 13.8V25z" fill="#f3c623"/></svg>
"""


def bilder():
    """favicon.ico und apple-touch-icon.png aus derselben Form wie favicon.svg (braucht Pillow)."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow fehlt, favicon.ico und apple-touch-icon.png nicht neu erzeugt")
        return
    def zeichne(groesse):
        f = groesse / 32
        bild = Image.new("RGB", (groesse, groesse), "#1f4a3a")
        punkte = [(8, 25), (8, 7), (11.6, 7), (18.8, 18.2), (18.8, 7), (22.4, 7), (22.4, 25), (18.8, 25), (11.6, 13.8), (11.6, 25)]
        ImageDraw.Draw(bild).polygon([(x * f, y * f) for x, y in punkte], fill="#f3c623")
        return bild
    zeichne(180).save(ZIEL / "apple-touch-icon.png")
    zeichne(64).save(ZIEL / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


CSS = '''@font-face{font-family:"Barlow";src:url(fonts/barlow-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Barlow";src:url(fonts/barlow-600.woff2) format("woff2");font-weight:600;font-display:swap}
@font-face{font-family:"Barlow Condensed";src:url(fonts/barlow-condensed-700.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Barlow Condensed";src:url(fonts/barlow-condensed-800.woff2) format("woff2");font-weight:800;font-display:swap}
:root{--gruen:#1f4a3a;--gruen-tief:#163829;--gruen-hell:#d5e3dc;--stahl:#edf0ef;--linie:#cbd4d0;--tinte:#1c2622;--grau:#4d5b56;--gelb:#f3c623}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;font:400 1.125rem/1.6 "Barlow",system-ui,sans-serif;color:var(--tinte);background:#fff}
h1,h2{font-family:"Barlow Condensed","Barlow",sans-serif;font-weight:700;line-height:1.08;margin:0}
h1{font-size:clamp(2.6rem,5.4vw,4rem)}
h2{font-size:clamp(1.9rem,3.2vw,2.5rem);margin-bottom:.9rem}
h3{font-size:1.15rem;font-weight:600;line-height:1.35;margin:0}
p{margin:0 0 1rem}
a{color:var(--gruen);text-underline-offset:3px}
a:focus-visible,button:focus-visible{outline:3px solid var(--tinte);outline-offset:2px}
.innen{max-width:72rem;margin:0 auto;padding:0 1.5rem}
.spalte>*{max-width:44rem}
.vorschau{margin:0;background:#fff4c2;color:#463900;text-align:center;font-size:.9rem;padding:.45rem 1rem}
.kopf{background:var(--gruen);color:#fff}
.kopf .innen{display:flex;align-items:center;gap:2rem;padding-top:1.1rem;padding-bottom:1.1rem;border-bottom:1px solid rgba(255,255,255,.18)}
.marke{font:700 1.65rem/1 "Barlow Condensed",sans-serif;color:#fff;text-decoration:none;margin:0;white-space:nowrap}
.kopf nav{display:flex;gap:1.5rem;margin-left:auto}
.kopf nav a{color:#fff;text-decoration:none;font-weight:600}
.kopf nav a:hover{text-decoration:underline}
.kopf-tel{color:var(--gelb);font:700 1.4rem/1 "Barlow Condensed",sans-serif;text-decoration:none;white-space:nowrap}
.kopf a:focus-visible,.buehne a:focus-visible,.fuss a:focus-visible{outline-color:var(--gelb)}
.buehne{background:var(--gruen);color:#fff;padding:2.8rem 0 4.5rem}
.buehne-raster{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:4rem;align-items:start}
.buehne h1{color:#fff}
.lead{font-size:1.25rem;line-height:1.55;max-width:32em;margin:1.1rem 0 0;color:var(--gruen-hell)}
.pfad{margin:0 0 .9rem;font-size:.98rem;color:var(--gruen-hell)}
.pfad a{color:#fff}
.ruf-gross{margin:2.4rem 0 0}
.ruf-gross span{display:block;font-weight:600;color:var(--gruen-hell)}
.ruf-gross a{display:inline-block;font:800 clamp(3.1rem,7.6vw,5.8rem)/1 "Barlow Condensed",sans-serif;color:var(--gelb);text-decoration:none;margin-top:.15rem}
.ruf-gross a:hover{text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:8px}
.ruf-zusatz{margin:.9rem 0 0;color:var(--gruen-hell)}
.ruf-zusatz a{color:#fff;font-weight:600}
.schmal-buehne{padding:2.4rem 0 3rem}
.anfrage{background:#fff;color:var(--tinte);padding:1.7rem 1.6rem 1.3rem;border-radius:4px}
.anfrage h2{font-size:2rem;margin:0}
.sub{margin:.35rem 0 1.2rem;color:var(--grau)}
.feld{margin-bottom:.9rem}
.feld label{display:block;font-weight:600;font-size:.95rem;margin-bottom:.25rem}
.feld input,.feld select{width:100%;font:inherit;font-size:1rem;padding:.65rem .7rem;border:1.5px solid var(--linie);border-radius:3px;background:#fff;color:var(--tinte)}
.feld input:focus,.feld select:focus{outline:3px solid var(--gelb);outline-offset:0;border-color:var(--gruen)}
.zwei{display:grid;grid-template-columns:1fr 1fr;gap:.9rem}
.knopf{display:inline-flex;align-items:center;gap:.55rem;font:600 1.05rem/1.2 "Barlow",sans-serif;padding:.95rem 1.3rem;border:0;border-radius:4px;background:var(--gruen);color:#fff;text-decoration:none;cursor:pointer}
.knopf:hover{background:var(--gruen-tief)}
.knopf svg{width:1.1em;height:1.1em;flex:none}
.knopf.rand{background:transparent;color:var(--gruen);box-shadow:inset 0 0 0 2px var(--gruen)}
.knopf.rand:hover{background:var(--gruen);color:#fff}
.anfrage .knopf{width:100%;justify-content:center;margin-top:.3rem}
.status{margin:.6rem 0 0;font-weight:600;color:var(--gruen)}
.status:empty{display:none}
.status.fehler{color:#a4281b}
.status a{margin-left:.3rem}
.falle{position:absolute!important;left:-9999px;width:1px;height:1px;overflow:hidden}
.feld input[type=file]{padding:.5rem;font-size:.95rem}
.knopf[disabled]{opacity:.6;cursor:progress}
.klein{font-size:.93rem;line-height:1.5;color:var(--grau)}
.anfrage .klein{margin:.7rem 0 0}
.teile{background:var(--stahl);border-bottom:1px solid var(--linie);padding:2.3rem 0}
.teile-raster{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:2.4rem;align-items:center}
.teile h2{font-size:2rem;margin-bottom:.4rem}
.teile p{max-width:40em}
.teile .klein{margin:0}
.teile-knoepfe{display:grid;gap:.7rem}
.teile-knoepfe .knopf{justify-content:center;font-size:1.1rem}
.abschnitt{padding:4.5rem 0}
.abschnitt.grau{background:var(--stahl)}
.schritte{list-style:none;counter-reset:schritt;padding:0;margin:.4rem 0 0}
.schritte li{counter-increment:schritt;display:grid;grid-template-columns:3.2rem minmax(0,1fr);gap:.8rem;padding:1.1rem 0;border-top:1px solid var(--linie)}
.schritte li:last-child{border-bottom:1px solid var(--linie)}
.schritte li::before{content:counter(schritt);font:800 2.6rem/.95 "Barlow Condensed",sans-serif;color:var(--gruen)}
.schritte h3{margin-bottom:.15rem}
.schritte p{margin:0}
.liste{width:100%;border-collapse:collapse;margin:0 0 3rem;font-size:1.05rem}
.liste thead th{font-size:.95rem;font-weight:600;color:var(--grau);border-bottom:2px solid var(--tinte)}
.liste th,.liste td{text-align:left;vertical-align:top;padding:.8rem .9rem .8rem 0;border-bottom:1px solid var(--linie)}
.liste tbody th{width:38%;font-weight:600}
.liste:last-child{margin-bottom:0}
.mit-foto{display:grid;grid-template-columns:minmax(0,38rem) minmax(0,1fr);gap:3.5rem;align-items:start}
.mit-foto .mit-text>*{max-width:44rem}
.foto{margin:0}
.foto img{display:block;width:100%;height:auto;border-radius:2px;background:var(--linie)}
.foto figcaption{margin-top:.55rem;font-size:.9rem;line-height:1.4;color:var(--grau)}
.mit-foto .foto{margin-top:.6rem}
.foto.hoch{max-width:22.5rem}
.foto.breit{margin-top:2.8rem}
.foto.im-text{margin:2rem 0 .4rem}
.teile-raster .teile-foto{width:14rem}
.teile-foto figcaption{display:none}
.ortliste{list-style:none;padding:0;margin:1.2rem 0 0;columns:2;column-gap:2rem}
.ortliste li{padding:.35rem 0;font-size:1.2rem;font-weight:600}
.frage{margin:0 0 1.7rem}
.frage h3{margin-bottom:.25rem}
.frage p{margin:0}
.amt{display:grid;grid-template-columns:9rem minmax(0,1fr);margin:1.4rem 0 1rem}
.amt dt{font-weight:600;padding:.75rem 0;border-top:1px solid var(--linie)}
.amt dd{margin:0;padding:.75rem 0;border-top:1px solid var(--linie)}
.text h2{margin-top:2.6rem}
.text ol{padding-left:1.3rem;margin:0 0 1rem}
.text li{margin-bottom:.5rem}
.knoepfe{display:flex;flex-wrap:wrap;gap:.7rem}
.fuss{background:var(--gruen);color:var(--gruen-hell);padding:3rem 0 3.5rem;font-size:1rem}
.fuss a{color:#fff}
.fuss .klein{color:var(--gruen-hell)}
.fuss-raster{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2.5rem}
.fuss .marke{margin-bottom:.6rem}
.leiste{display:none}
@media (max-width:900px){
  body{font-size:1.06rem;padding-bottom:4.6rem}
  .kopf nav{display:none}
  .kopf .innen{justify-content:space-between}
  .kopf-tel{font-size:1.2rem}
  .kopf .marke{font-size:1.4rem}
  .buehne{padding:2rem 0 3rem}
  .buehne-raster,.teile-raster,.fuss-raster,.mit-foto{grid-template-columns:1fr;gap:2.2rem}
  .teile-raster .teile-foto{display:none}
  .foto.hoch{max-width:none}
  .foto.hoch img{aspect-ratio:4/3;object-fit:cover;object-position:50% 70%}
  .abschnitt{padding:3.2rem 0}
  .ortliste{columns:1}
  .amt{grid-template-columns:1fr}
  .amt dt{padding-bottom:0}
  .amt dd{border-top:0;padding-top:.2rem}
  .leiste{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:6px;padding:7px;background:var(--gruen)}
  .leiste a{display:flex;align-items:center;justify-content:center;gap:.4rem;min-height:3.1rem;border-radius:4px;color:#fff;font-weight:600;text-decoration:none;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.55)}
  .leiste a.gelb{background:var(--gelb);color:var(--tinte);box-shadow:none}
  .leiste svg{width:1.1em;height:1.1em}
}
@media (max-width:420px){.zwei{grid-template-columns:1fr;gap:0}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''


def main():
    ZIEL.mkdir(exist_ok=True)
    (ZIEL / "style.css").write_text(CSS, encoding="utf-8")
    shutil.copyfile(HIER / "app.js", ZIEL / "app.js")
    (ZIEL / "index.html").write_text(startseite(), encoding="utf-8")
    for o in STAEDTE:
        (ZIEL / o["slug"]).mkdir(exist_ok=True)
        (ZIEL / o["slug"] / "index.html").write_text(stadtseite(o), encoding="utf-8")
    for ordner, inhalt in (("impressum", impressum), ("datenschutz", datenschutz), ("danke", danke)):
        (ZIEL / ordner).mkdir(exist_ok=True)
        (ZIEL / ordner / "index.html").write_text(inhalt(), encoding="utf-8")
    (ZIEL / "ratgeber" / "verwertungsnachweis").mkdir(parents=True, exist_ok=True)
    (ZIEL / "ratgeber" / "verwertungsnachweis" / "index.html").write_text(ratgeber_verwertungsnachweis(), encoding="utf-8")
    (ZIEL / "404.html").write_text(nicht_gefunden(), encoding="utf-8")
    (ZIEL / "_redirects").write_text(WEITERLEITUNGEN, encoding="utf-8")
    (ZIEL / "netlify.toml").write_text(NETLIFY_TOML, encoding="utf-8")
    (ZIEL / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (ZIEL / "bilder").mkdir(exist_ok=True)
    for bild in sorted((HIER / "bilder").glob("*.jpg")):
        shutil.copyfile(bild, ZIEL / "bilder" / bild.name)
    bilder()
    (ZIEL / "netlify" / "functions").mkdir(parents=True, exist_ok=True)
    for funktion in ("submission-created.js", "klick.js"):
        shutil.copyfile(HIER / "funktionen" / funktion, ZIEL / "netlify" / "functions" / funktion)
    seiten = [""] + [f"{o['slug']}/" for o in STAEDTE] + ["ratgeber/verwertungsnachweis/"]
    if LIVE:
        (ZIEL / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
        (ZIEL / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{DOMAIN}/{s}</loc></url>\n" for s in seiten) + "</urlset>\n", encoding="utf-8")
    else:
        (ZIEL / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
        (ZIEL / "sitemap.xml").unlink(missing_ok=True)
    print(f"nrw-autoverwertung geschrieben ({'LIVE' if LIVE else 'Entwurf, noindex'}):", len(seiten) + 4, "Seiten")


if __name__ == "__main__":
    main()
