#!/usr/bin/env python3
"""Baut die zwei Entwürfe für autoverwertung.de.com (Thema: Ankauf und Verwertung).

Aufruf im Repo-Hauptordner:  python3 quelltext/autoverwertung/bauen.py
Schreibt nach autoverwertung/a/index.html, autoverwertung/b/index.html und autoverwertung/index.html.

Beide Varianten teilen sich Texte, Formular und Skript, nur Aufbau und Aussehen sind verschieden.
Anrede Du (Wunsch Adam für seine Kunden). Keine Stadtseiten, keine erfundenen Sterne oder Zahlen (echte Google-Bewertung seit 14.12.2026 in seite.py).
Von Adam bestätigt (06.12.2026): erst Variante A (gelb), dann endgültig Variante B (grün), Telefonnummer, Anrede Du, Impressum wie auf auto-schrottplatz.de,
Ankauf von allem, was auf Rädern steht. Ersatzteile: ja, über eigene Nummer (08.12.2026). Offen: E-Mail-Adresse, Fotos.
"""
import pathlib

ZIEL = pathlib.Path(__file__).resolve().parents[2] / "autoverwertung"
TEL = "0152 313 444 44"          # von Adam bestätigt (Sarah, 06.12.2026)
TEL_LINK = "tel:+4915231344444"
WA_NR = "4915231344444"
# Autoteile laufen über Adams Bruder, eigene Nummer (von ihm bestätigt am 07.12.2026: alle Marken, je nach Bestand,
# Abholen oder Versand, Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr (seit 19.12.2026), läuft über dieselbe Firma)
TEILE_TEL = "0173 7000334"
TEILE_TEL_LINK = "tel:+491737000334"
TEILE_WA = "https://wa.me/491737000334?text=Hallo%2C%20ich%20suche%20ein%20Autoteil."
MAIL = "info@auto-schrottplatz.de"   # wie im Impressum von auto-schrottplatz.de, eigene Adresse mit Adam klären

# Fahrzeug-Piktogramme, Seitenansicht, viewBox 0 0 120 60, Farbe über currentColor, Radnaben über --nabe
RAD = '<circle cx="{x}" cy="46" r="9"/><circle cx="{x}" cy="46" r="3.4" fill="var(--nabe)"/>'
def rad(*xs):
    return "".join(RAD.format(x=x) for x in xs)

PIKTO = {
    "pkw": '<path d="M6 46V35l11-3 12-13h33l16 13 28 5v9z"/><path d="M33 23h13v9H25zM50 23h11l11 9H50z" fill="var(--nabe)"/>' + rad(30, 88),
    "transporter": '<path d="M5 46V12h66l24 15 19 5v14z"/><path d="M74 17l17 11H74z" fill="var(--nabe)"/>' + rad(28, 92),
    "lkw": '<path d="M3 46V6h70v40z"/><path d="M77 46V17h20l17 14v15z"/><path d="M82 22h13l10 9H82z" fill="var(--nabe)"/>' + rad(18, 40, 96),
    "bus": '<path d="M3 46V9h106a8 8 0 0 1 8 8v29z"/><path d="M9 15h18v12H9zM31 15h18v12H31zM53 15h18v12H53zM75 15h18v12H75zM97 15h14v14H97z" fill="var(--nabe)"/>' + rad(24, 94),
    "bagger": '<rect x="6" y="40" width="62" height="15" rx="7.5"/><circle cx="16" cy="47.5" r="3.2" fill="var(--nabe)"/><circle cx="37" cy="47.5" r="3.2" fill="var(--nabe)"/><circle cx="58" cy="47.5" r="3.2" fill="var(--nabe)"/><path d="M14 38V24h18V10h20v28z"/><path d="M36 14h12v11H36z" fill="var(--nabe)"/><path d="M48 22L82 5l22 21" fill="none" stroke="currentColor" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M97 24l17 5-7 16-15-6z"/>',
}
def svg(name, cls=""):
    return f'<svg class="pikto {cls}" viewBox="0 0 120 60" aria-hidden="true" focusable="false">{PIKTO[name]}</svg>'

ARTEN = [
    ("pkw", "PKW", "Autos",
     "Kleinwagen, Kombi, SUV oder Oldtimer. Mit oder ohne TÜV, angemeldet oder abgemeldet."),
    ("transporter", "Transporter oder Wohnmobil", "Transporter und Wohnmobile",
     "Kastenwagen, Pritsche, Kleinbus oder Wohnmobil, auch mit hoher Laufleistung."),
    ("lkw", "LKW", "LKW",
     "Vom 7,5-Tonner bis zur Zugmaschine. Auch wenn er schon länger steht."),
    ("bus", "Bus", "Busse",
     "Linienbus, Reisebus oder Kleinbus, einzeln oder mehrere auf einmal."),
    ("bagger", "Baumaschine", "Baumaschinen",
     "Bagger und andere Baustellenfahrzeuge, fahrbereit oder defekt."),
]

ZUSTAND = ["Ohne TÜV", "Motorschaden", "Getriebeschaden", "Unfallwagen", "Springt nicht an",
           "Rollt nicht mehr", "Abgemeldet", "Hohe Laufleistung", "Lange gestanden"]

SCHRITTE = [
    ("Du meldest dich", "Per Anruf, WhatsApp oder über das Formular. Fahrzeugart, Marke, Baujahr, Zustand und Standort reichen. Fotos helfen."),
    ("Wir nennen dir einen Preis", "Du bekommst ein Angebot für dein Fahrzeug. Wenn es passt, machen wir einen Termin aus, der dir liegt."),
    ("Wir holen ab und zahlen", "Wir kommen zu dir, auch wenn das Fahrzeug nicht mehr rollt. Die Abholung kostet dich nichts, das Geld bekommst du bei der Übergabe."),
]

PAPIERE = [
    ("Kaufvertrag", "Du bekommst einen schriftlichen Kaufvertrag. Damit ist klar, wer das Fahrzeug ab wann besitzt."),
    ("Abmeldung", "Wir helfen dir bei der Abmeldung, damit Steuer und Versicherung nicht weiterlaufen."),
    ("Verwertungsnachweis", "Wird das Fahrzeug verwertet, bekommst du den Nachweis darüber."),
]

FRAGEN = [
    ("Was kostet die Abholung?", "Nichts. Wir holen dein Fahrzeug kostenlos ab, in ganz Deutschland."),
    ("Wann bekomme ich mein Geld?", "Bei der Übergabe. Erst wird bezahlt, dann laden wir auf."),
    ("Kauft ihr auch Fahrzeuge, die nicht mehr fahren?", "Ja. Motorschaden, Unfall, kein TÜV oder seit Jahren abgestellt: Wir kommen mit dem passenden Fahrzeug und laden auf."),
    ("Ich habe mehrere Fahrzeuge. Geht das auch?", "Ja. Schreib uns, wie viele es sind und wo sie stehen, dann machen wir dir ein Angebot für alle zusammen."),
    ("Welche Unterlagen brauche ich?", "Fahrzeugschein und Fahrzeugbrief, dazu deinen Ausweis. Fehlt etwas, ruf kurz an, dann klären wir das vorher."),
    ("Verkauft ihr Ersatzteile?", f"Ja. Wir verkaufen gebrauchte Teile für alle Automarken, je nach Bestand. Abholen oder Versand ist möglich. Dein Ansprechpartner ist Jusef. Du erreichst ihn unter {TEILE_TEL}, Montag bis Freitag von 9 bis 18 Uhr und samstags von 9 bis 16 Uhr."),
]

H1 = "Wir kaufen dein Fahrzeug. Auch wenn es nicht mehr fährt."
LEAD = ("Vom Kleinwagen bis zum Bagger: Du nennst uns die Eckdaten, wir machen dir einen Preis, "
        "holen das Fahrzeug kostenlos bei dir ab und zahlen bei der Übergabe.")
META = ("Autoankauf und Autoverwertung: Wir kaufen PKW, Transporter, LKW, Busse und Baumaschinen, "
        "auch defekt oder ohne TÜV. Kostenlose Abholung, Geld bei Übergabe.")


def formular():
    opts = "".join(f"<option>{wert}</option>" for _, wert, _, _ in ARTEN)
    zust = "".join(f"<option>{z}</option>" for z in ["Fährt noch", "Fährt nicht mehr", "Motorschaden", "Unfallschaden", "Ohne TÜV"])
    return f'''<form class="schein" id="anfrage" data-wa="{WA_NR}" autocomplete="on">
      <h2 data-titel>Was ist dein Fahrzeug noch wert?</h2>
      <p class="schein-sub">Ein paar Angaben reichen für ein Angebot.</p>
      <div class="feld"><label for="art">Fahrzeugart</label><select id="art" name="art">{opts}</select></div>
      <div class="zwei">
        <div class="feld"><label for="marke">Marke und Modell</label><input id="marke" name="marke" placeholder="z. B. Mercedes Sprinter" required></div>
        <div class="feld"><label for="baujahr">Baujahr</label><input id="baujahr" name="baujahr" inputmode="numeric" placeholder="z. B. 2009"></div>
      </div>
      <div class="zwei">
        <div class="feld"><label for="zustand">Zustand</label><select id="zustand" name="zustand">{zust}</select></div>
        <div class="feld"><label for="ort">PLZ oder Ort</label><input id="ort" name="ort" placeholder="Wo steht es?" required autocomplete="postal-code"></div>
      </div>
      <div class="zwei">
        <div class="feld"><label for="name">Dein Name</label><input id="name" name="name" autocomplete="name"></div>
        <div class="feld"><label for="telefon">Telefon</label><input id="telefon" name="telefon" type="tel" inputmode="tel" placeholder="Für den Rückruf" required autocomplete="tel"></div>
      </div>
      <button class="knopf" type="submit">Angebot anfragen</button>
      <p class="status" role="status" aria-live="polite"></p>
      <p class="klein">Lieber sprechen? <a href="{TEL_LINK}">{TEL}</a>. Wir nutzen deine Angaben nur für dein Angebot.</p>
    </form>'''


def kopf(titel, css, farbe):
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{META}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{farbe}">
<style>
{css}
</style>
</head>
<body>
<p class="entwurf">Entwurf von Snackable Ads für autoverwertung.de.com. Texte, Telefonnummer und Bilder sind noch nicht endgültig. <a href="../">Zur anderen Variante</a></p>
'''


FUSS_JS = '<script src="../anfrage.js" defer></script>\n</body>\n</html>\n'

GEMEINSAM = '''*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;-webkit-font-smoothing:antialiased}
img,svg{max-width:100%;display:block}
h1,h2,h3,p,ul,ol,dl,dd{margin:0}
ul,ol{padding:0;list-style:none}
.pikto{fill:currentColor;width:100%;height:auto;overflow:visible}
.entwurf{background:#fff3b0;color:#3a3000;font:600 13px/1.4 system-ui,sans-serif;text-align:center;padding:7px 14px}
.entwurf a{color:inherit}
.feld{display:flex;flex-direction:column;gap:5px;margin-bottom:12px}
.zwei{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media (max-width:480px){.zwei{grid-template-columns:1fr}}
.status:empty{display:none}
[id]{scroll-margin-top:84px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
'''

# ---------------------------------------------------------------------------------------------
# Variante A: "Maschinengelb". Der Kopf ist in Baumaschinen-Gelb lackiert, darunter steht der
# Fuhrpark auf einer Bodenlinie, vom PKW bis zum Bagger. Schrift: Big Shoulders Display + IBM Plex Sans.
# ---------------------------------------------------------------------------------------------
CSS_A = GEMEINSAM + '''
@font-face{font-family:"Big Shoulders";src:url("../fonts/big-shoulders.woff2") format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"Plex";src:url("../fonts/plex-400.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Plex";src:url("../fonts/plex-600.woff2") format("woff2");font-weight:600;font-display:swap}
.mehr{margin-top:28px;font-weight:600}.mehr a{color:inherit}
.rand.recht>*{max-width:720px}.recht h1{margin-bottom:8px}.teil > .rand.recht > h2{font-size:1.25rem;margin:32px 0 8px;max-width:720px}.recht p{line-height:1.6}.recht a{color:inherit}.recht .stand{color:var(--stahl);font-size:.9rem}
:root{--gelb:#ffc400;--gelb-tief:#e6ad00;--asphalt:#1d2023;--stahl:#5d656d;--blech:#eceef0;--weiss:#fff;--nabe:var(--gelb);--breite:1180px}
body{background:var(--weiss);color:var(--asphalt);font:17px/1.6 "Plex",system-ui,sans-serif}
a{color:inherit;text-underline-offset:3px}
:focus-visible{outline:3px solid var(--asphalt);outline-offset:3px}
.rand{max-width:var(--breite);margin:0 auto;padding:0 clamp(18px,4vw,40px)}
h1,h2,h3{font-family:"Big Shoulders","Plex",sans-serif;font-weight:800;line-height:.98;letter-spacing:.005em}
h1{font-size:clamp(46px,7.4vw,104px);font-weight:900}
h2{font-size:clamp(34px,4.6vw,60px)}
h3{font-size:clamp(24px,2.4vw,30px);line-height:1.05}

.oben{background:var(--gelb);position:sticky;top:0;z-index:20;border-bottom:2px solid var(--asphalt)}
.oben .rand{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:64px}
.marke{font:900 26px/1 "Big Shoulders",sans-serif;text-decoration:none;letter-spacing:.01em}
.marke span{font-weight:500}
.oben nav{display:flex;gap:26px;font-weight:600;font-size:15.5px}
.oben nav a{text-decoration:none}
.oben nav a:hover{text-decoration:underline}
.ruf{font:800 24px/1 "Big Shoulders",sans-serif;text-decoration:none;white-space:nowrap;background:var(--asphalt);color:var(--gelb);padding:10px 16px}
@media (max-width:860px){.oben nav{display:none}}
@media (max-width:480px){.marke{font-size:21px}.ruf{font-size:19px;padding:9px 10px}}

.buehne{background:var(--gelb);padding:clamp(34px,5vw,64px) 0 0;--nabe:var(--gelb)}
.buehne .rand{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(320px,.85fr);gap:clamp(24px,4vw,56px);align-items:start}
.buehne p.lead{font-size:clamp(18px,1.6vw,21px);line-height:1.5;max-width:31em;margin-top:22px}
.punkte{margin-top:26px;display:grid;gap:9px;font-weight:600;font-size:17px}
.punkte li{padding-left:30px;position:relative}
.punkte li::before{content:"";position:absolute;left:0;top:.42em;width:18px;height:9px;border-left:4px solid var(--asphalt);border-bottom:4px solid var(--asphalt);transform:rotate(-45deg)}
@media (max-width:900px){.buehne .rand{grid-template-columns:1fr}}

.schein{background:var(--weiss);border:2px solid var(--asphalt);padding:clamp(20px,2.6vw,30px);box-shadow:8px 8px 0 var(--asphalt);position:relative;z-index:2}
.schein h2{font-size:clamp(28px,3vw,38px)}
.schein-sub{color:var(--stahl);margin:6px 0 18px;font-size:15.5px}
label{font-weight:600;font-size:14.5px}
input,select{font:inherit;color:inherit;width:100%;min-height:48px;padding:0 12px;border:2px solid var(--asphalt);border-radius:0;background:#fff}
input::placeholder{color:#8b939a}
input:focus-visible,select:focus-visible{outline:3px solid var(--gelb-tief);outline-offset:0}
.knopf{font:800 24px/1 "Big Shoulders",sans-serif;letter-spacing:.02em;width:100%;min-height:58px;border:0;background:var(--asphalt);color:var(--gelb);cursor:pointer;margin-top:6px}
.knopf:hover{background:#000}
.klein{font-size:13.5px;color:var(--stahl);margin-top:12px}
.klein a{font-weight:600;color:var(--asphalt)}
.status{margin-top:12px;font-weight:600;font-size:15px}

/* Der Fuhrpark auf der Bodenlinie: das eine auffällige Element der Seite */
.fuhrpark{background:var(--gelb);--nabe:var(--gelb);padding-top:clamp(26px,4vw,50px)}
.fuhrpark ul{max-width:var(--breite);margin:0 auto;padding:0 clamp(18px,4vw,40px);display:grid;grid-template-columns:.62fr .8fr 1.02fr 1.1fr 1fr;gap:clamp(8px,2vw,30px);align-items:end}
.fuhrpark button{all:unset;display:block;cursor:pointer;color:var(--asphalt);width:100%}
.fuhrpark button:focus-visible{outline:3px solid var(--asphalt);outline-offset:6px}
.fuhrpark .pikto{transition:transform .18s ease}
.fuhrpark button:hover .pikto,.fuhrpark button[aria-pressed="true"] .pikto{transform:translateY(-6px)}
.boden{height:14px;background:var(--asphalt)}
.schilder{background:var(--asphalt);color:#fff}
.schilder ul{max-width:var(--breite);margin:0 auto;padding:16px clamp(18px,4vw,40px) 20px;display:grid;grid-template-columns:.62fr .8fr 1.02fr 1.1fr 1fr;gap:clamp(8px,2vw,30px)}
.schilder li{font:700 clamp(15px,1.7vw,22px)/1.1 "Big Shoulders",sans-serif;letter-spacing:.02em}
@media (max-width:620px){.schilder li{font-size:13px;letter-spacing:0}}

.teil{padding:clamp(56px,8vw,104px) 0}
.teil > .rand > h2{max-width:14em}
.teil .vor{font-size:19px;max-width:38em;margin-top:16px;color:#33383c}

.arten{margin-top:38px;border-top:2px solid var(--asphalt)}
.arten li{display:grid;grid-template-columns:150px minmax(0,300px) minmax(0,1fr);gap:clamp(16px,3vw,44px);align-items:center;padding:20px 0;border-bottom:2px solid var(--asphalt);--nabe:#fff}
.arten .pikto{max-width:130px}
.arten p{color:#33383c}
@media (max-width:760px){.arten li{grid-template-columns:84px 1fr;row-gap:4px}.arten p{grid-column:2}}

.dunkel{background:var(--asphalt);color:#fff}
.dunkel .vor{color:#c9cfd4}
.zustand{margin-top:34px;display:flex;flex-wrap:wrap;gap:10px 12px}
.zustand li{font:700 clamp(20px,2.2vw,28px)/1 "Big Shoulders",sans-serif;letter-spacing:.02em;padding:12px 16px 11px;border:2px solid var(--gelb);color:var(--gelb)}
.zustand li:nth-child(3n+1){background:var(--gelb);color:var(--asphalt)}

.ablauf{margin-top:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:2px solid var(--asphalt);counter-reset:s}
.ablauf li{padding:26px clamp(18px,2.4vw,30px) 30px;counter-increment:s}
.ablauf li + li{border-left:2px solid var(--asphalt)}
.ablauf li::before{content:counter(s);display:block;font:900 64px/1 "Big Shoulders",sans-serif;margin-bottom:10px}
.ablauf p{margin-top:8px;color:#33383c}
@media (max-width:820px){.ablauf{grid-template-columns:1fr}.ablauf li + li{border-left:0;border-top:2px solid var(--asphalt)}}

.grau{background:var(--blech)}
.papiere{margin-top:36px;display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(18px,3vw,40px)}
.papiere li{border-top:6px solid var(--asphalt);padding-top:16px}
.papiere p{margin-top:8px;color:#33383c}
@media (max-width:820px){.papiere{grid-template-columns:1fr}}

.fragen{margin-top:30px;max-width:820px;border-top:2px solid var(--asphalt)}
.fragen details{border-bottom:2px solid var(--asphalt)}
.fragen summary{cursor:pointer;list-style:none;padding:18px 44px 18px 0;position:relative;font:700 clamp(22px,2.2vw,27px)/1.1 "Big Shoulders",sans-serif}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";position:absolute;right:4px;top:10px;font:800 36px/1 "Big Shoulders",sans-serif}
.fragen details[open] summary::after{content:"\\2212"}
.fragen p{padding:0 0 20px;max-width:40em;color:#33383c}

.schluss{background:var(--gelb);padding:clamp(52px,7vw,92px) 0;text-align:left}
.schluss .rand{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:26px}
.schluss a.gross{font:900 clamp(44px,7vw,96px)/.95 "Big Shoulders",sans-serif;text-decoration:none}
.schluss a.zweit{font-weight:600}
.schluss p{max-width:24em;font-size:18px;margin-top:10px}

.fuss{background:var(--asphalt);color:#c9cfd4;padding:34px 0 96px;font-size:15px}
.fuss .rand{display:flex;flex-wrap:wrap;gap:14px 34px;justify-content:space-between}
.fuss a{color:#fff}
.leiste{display:none}
@media (max-width:700px){
  .leiste{display:grid;grid-template-columns:1fr 1fr;position:fixed;left:0;right:0;bottom:0;z-index:30;border-top:2px solid var(--asphalt)}
  .leiste a{font:800 22px/1 "Big Shoulders",sans-serif;text-align:center;text-decoration:none;padding:16px 8px calc(16px + env(safe-area-inset-bottom))}
  .leiste a:first-child{background:var(--asphalt);color:var(--gelb)}
  .leiste a:last-child{background:var(--gelb);color:var(--asphalt)}
}
'''


def seite_a():
    park = "".join(f'<li><button type="button" data-art="{wert}" aria-pressed="false" aria-label="{plural} verkaufen">{svg(p)}</button></li>' for p, wert, plural, _ in ARTEN)
    schilder = "".join(f"<li>{plural}</li>" for _, _, plural, _ in ARTEN)
    arten = "".join(f'<li>{svg(p)}<h3>{plural}</h3><p>{text}</p></li>' for p, _, plural, text in ARTEN)
    zust = "".join(f"<li>{z}</li>" for z in ZUSTAND)
    ablauf = "".join(f"<li><h3>{t}</h3><p>{x}</p></li>" for t, x in SCHRITTE)
    papiere = "".join(f"<li><h3>{t}</h3><p>{x}</p></li>" for t, x in PAPIERE)
    fragen = "".join(f"<details><summary>{f}</summary><p>{a}</p></details>" for f, a in FRAGEN)
    return kopf("Autoankauf und Verwertung: PKW, LKW, Busse, Baumaschinen | Autoverwertung.de.com", CSS_A, "#ffc400") + f'''
<header class="oben">
  <div class="rand">
    <a class="marke" href="./">Autoverwertung<span>.de.com</span></a>
    <nav aria-label="Hauptmenü"><a href="#ankauf">Was wir kaufen</a><a href="#ablauf">Ablauf</a><a href="#papiere">Papiere</a><a href="#fragen">Fragen</a></nav>
    <a class="ruf" href="{TEL_LINK}">{TEL}</a>
  </div>
</header>

<main>
<section class="buehne">
  <div class="rand">
    <div>
      <h1>{H1}</h1>
      <p class="lead">{LEAD}</p>
      <ul class="punkte">
        <li>Abholung in ganz Deutschland, für dich kostenlos</li>
        <li>Geld bei der Übergabe</li>
        <li>Kaufvertrag und Hilfe bei der Abmeldung</li>
      </ul>
    </div>
    {formular()}
  </div>
</section>
<div class="fuhrpark" aria-label="Fahrzeugart wählen"><ul>{park}</ul></div>
<div class="boden"></div>
<div class="schilder" aria-hidden="true"><ul>{schilder}</ul></div>

<section class="teil" id="ankauf">
  <div class="rand">
    <h2>Wir nehmen alles, was auf Rädern steht</h2>
    <p class="vor">Die meisten Ankäufer nehmen nur Autos. Wir kommen auch für das, was größer ist oder schon lange auf dem Hof steht.</p>
    <ul class="arten">{arten}</ul>
    <p class="mehr">Dein Fahrzeug ist nicht dabei, zum Beispiel ein Motorrad? Ruf an: <a href="{TEL_LINK}">{TEL}</a>. Wir nehmen auch das.</p>
  </div>
</section>

<section class="teil dunkel">
  <div class="rand">
    <h2>Der Zustand ist uns egal</h2>
    <p class="vor">Du musst nichts reparieren, putzen oder zum Laufen bringen. Sag uns ehrlich, was los ist, dann stimmt auch der Preis.</p>
    <ul class="zustand">{zust}</ul>
  </div>
</section>

<section class="teil" id="ablauf">
  <div class="rand">
    <h2>In drei Schritten verkauft</h2>
    <ol class="ablauf">{ablauf}</ol>
  </div>
</section>

<section class="teil grau" id="papiere">
  <div class="rand">
    <h2>Das bekommst du schriftlich</h2>
    <p class="vor">Ein Fahrzeugverkauf ist Vertrauenssache. Deshalb bleibt bei uns nichts mündlich.</p>
    <ul class="papiere">{papiere}</ul>
  </div>
</section>

<section class="teil" id="fragen">
  <div class="rand">
    <h2>Häufige Fragen</h2>
    <div class="fragen">{fragen}</div>
  </div>
</section>

<section class="schluss">
  <div class="rand">
    <div>
      <h2>Ruf an, wir nennen dir einen Preis</h2>
      <p>Oder schick uns die Eckdaten und ein paar Fotos per <a class="zweit" href="https://wa.me/{WA_NR}">WhatsApp</a>.</p>
    </div>
    <a class="gross" href="{TEL_LINK}">{TEL}</a>
  </div>
</section>
</main>

<footer class="fuss">
  <div class="rand">
    <span>Autoverwertung.de.com, Ankauf und Verwertung von Fahrzeugen</span>
    <span><a href="impressum/">Impressum</a> &nbsp; <a href="#">Datenschutz</a></span>
  </div>
</footer>
<div class="leiste"><a href="{TEL_LINK}">Anrufen</a><a href="https://wa.me/{WA_NR}">WhatsApp</a></div>
''' + FUSS_JS


# ---------------------------------------------------------------------------------------------
# Variante B: "Was möchtest du verkaufen?" Ruhig, hell, flaschengrün. Der Einstieg ist eine Frage
# mit fünf großen Auswahlkacheln, die das Formular vorbelegen. Schrift: Bricolage Grotesque + Instrument Sans.
# ---------------------------------------------------------------------------------------------
CSS_B = GEMEINSAM + '''
@font-face{font-family:"Bricolage";src:url("../fonts/bricolage.woff2") format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:"Instrument";src:url("../fonts/instrument.woff2") format("woff2");font-weight:400 700;font-display:swap}
.mehr{margin-top:28px;font-weight:600}.mehr a{color:inherit}
.rand.recht>*{max-width:720px}.recht h1{margin-bottom:8px}.teil > .rand.recht > h2{font-size:1.25rem;margin:32px 0 8px}.recht p{line-height:1.6}.recht a{color:inherit}.recht .stand{font-size:.9rem;opacity:.75}
:root{--gruen:#15402f;--gruen-hell:#dfeadf;--nebel:#f2f6f2;--tinte:#12211a;--text:#3b4a42;--bernstein:#f2a900;--bernstein-tief:#d69200;--linie:#c9d6cb;--weiss:#fff;--nabe:var(--nebel);--breite:1120px}
body{background:var(--nebel);color:var(--text);font:17.5px/1.62 "Instrument",system-ui,sans-serif}
a{color:var(--gruen);text-underline-offset:3px}
:focus-visible{outline:3px solid var(--bernstein);outline-offset:3px}
.rand{max-width:var(--breite);margin:0 auto;padding:0 clamp(18px,4vw,36px)}
h1,h2,h3{font-family:"Bricolage","Instrument",sans-serif;color:var(--tinte);font-weight:700;line-height:1.06;letter-spacing:-.02em}
h1{font-size:clamp(38px,5.4vw,68px);font-weight:800}
h2{font-size:clamp(28px,3.4vw,42px)}
h3{font-size:21px;letter-spacing:-.01em;line-height:1.2}

.oben{background:var(--nebel);position:sticky;top:0;z-index:20;border-bottom:1px solid var(--linie)}
.oben .rand{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px}
.marke{font:800 21px/1 "Bricolage",sans-serif;color:var(--gruen);text-decoration:none;letter-spacing:-.02em;display:flex;align-items:center;gap:10px}
.marke i{width:30px;height:30px;border-radius:9px;background:var(--gruen);display:grid;place-items:center;color:var(--bernstein);font:800 15px/1 "Bricolage",sans-serif;font-style:normal}
.oben nav{display:flex;gap:26px;font-size:15.5px;font-weight:500}
.oben nav a{color:var(--tinte);text-decoration:none}
.oben nav a:hover{text-decoration:underline}
.ruf{font-weight:700;color:var(--tinte);text-decoration:none;white-space:nowrap;display:flex;flex-direction:column;align-items:flex-end;line-height:1.15;font-size:19px}
.ruf small{font-weight:500;font-size:12.5px;color:var(--text)}
@media (max-width:860px){.oben nav{display:none}}
@media (max-width:480px){.marke{font-size:15.5px;gap:7px}.marke i{width:26px;height:26px;border-radius:8px;font-size:13px}.ruf{font-size:15.5px}.ruf small{display:none}}

.frage{padding:clamp(40px,6vw,76px) 0 clamp(30px,4vw,50px)}
.frage h1{max-width:13em}
.frage p.lead{font-size:clamp(18px,1.5vw,20px);max-width:36em;margin-top:18px}
.wahl{margin-top:clamp(26px,3.4vw,40px);display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.wahl button{all:unset;box-sizing:border-box;cursor:pointer;width:100%;height:100%;background:var(--weiss);border:1.5px solid var(--linie);border-radius:18px;padding:18px 16px 16px;display:flex;flex-direction:column;gap:12px;color:var(--gruen);--nabe:var(--weiss);transition:border-color .15s,background .15s}
.wahl button:hover{border-color:var(--gruen)}
.wahl button[aria-pressed="true"]{background:var(--gruen);border-color:var(--gruen);color:var(--bernstein);--nabe:var(--gruen)}
.wahl button[aria-pressed="true"] b{color:#fff}
.wahl button:focus-visible{outline:3px solid var(--bernstein);outline-offset:3px}
.wahl .pikto{height:54px;width:auto;align-self:flex-start}
.wahl b{font:700 17px/1.2 "Bricolage",sans-serif;color:var(--tinte)}
@media (max-width:900px){.wahl{grid-template-columns:repeat(2,1fr)}.wahl li:last-child{grid-column:1/-1}}

.zeile{padding:clamp(10px,2vw,24px) 0 clamp(56px,7vw,90px)}
.zeile .rand{display:grid;grid-template-columns:minmax(0,1fr) minmax(320px,440px);gap:clamp(26px,5vw,70px);align-items:start}
@media (max-width:900px){.zeile .rand{grid-template-columns:1fr}}
.zusagen{display:grid;gap:22px;padding-top:6px}
.zusagen li{display:grid;grid-template-columns:42px 1fr;gap:16px;align-items:start}
.zusagen li::before{content:"";width:42px;height:42px;border-radius:12px;background:var(--gruen-hell) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2315402f' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/22px no-repeat}
.zusagen p{margin-top:3px}

.schein{background:var(--weiss);border-radius:22px;padding:clamp(22px,2.6vw,32px);border:1.5px solid var(--linie);box-shadow:0 18px 40px -22px rgba(21,64,47,.45)}
.schein h2{font-size:clamp(24px,2.4vw,30px)}
.schein-sub{margin:6px 0 18px;font-size:15.5px}
label{font-weight:600;font-size:14.5px;color:var(--tinte)}
input,select{font:inherit;color:var(--tinte);width:100%;min-height:50px;padding:0 14px;border:1.5px solid var(--linie);border-radius:12px;background:var(--nebel)}
input::placeholder{color:#84948a}
input:focus-visible,select:focus-visible{outline:3px solid var(--bernstein);outline-offset:0;border-color:var(--gruen)}
.knopf{font:700 18px/1 "Bricolage",sans-serif;width:100%;min-height:56px;border:0;border-radius:14px;background:var(--bernstein);color:var(--tinte);cursor:pointer;margin-top:6px}
.knopf:hover{background:var(--bernstein-tief)}
.klein{font-size:13.5px;margin-top:12px}
.klein a{font-weight:600}
.status{margin-top:12px;font-weight:600;font-size:15px;color:var(--gruen)}

.teil{padding:clamp(54px,7vw,92px) 0}
.teil .vor{font-size:19px;max-width:38em;margin-top:14px}
.weiss{background:var(--weiss)}

.arten{margin-top:34px;display:grid;grid-template-columns:repeat(6,1fr);gap:16px}
.arten li{background:var(--nebel);border-radius:20px;padding:24px 22px;grid-column:span 2;color:var(--gruen);--nabe:var(--nebel)}
.arten li:nth-child(4),.arten li:nth-child(5){grid-column:span 3}
.arten .pikto{height:58px;width:auto;margin-bottom:16px}
.arten p{margin-top:6px;font-size:16.5px}
@media (max-width:820px){.arten{grid-template-columns:1fr}.arten li,.arten li:nth-child(4),.arten li:nth-child(5){grid-column:auto}}

.gruen{background:var(--gruen);color:#d5e3d8}
.gruen h2{color:#fff}
.zustand{margin-top:30px;display:flex;flex-wrap:wrap;gap:10px}
.zustand li{border:1.5px solid rgba(255,255,255,.34);border-radius:999px;padding:9px 18px;font-weight:600;color:#fff;font-size:16.5px}

.ablauf{margin-top:38px;display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(20px,3vw,44px);counter-reset:s}
.ablauf li{counter-increment:s;position:relative;padding-top:58px}
.ablauf li::before{content:counter(s);position:absolute;top:0;left:0;width:42px;height:42px;border-radius:50%;background:var(--gruen);color:var(--bernstein);display:grid;place-items:center;font:800 19px/1 "Bricolage",sans-serif}
.ablauf li:not(:last-child)::after{content:"";position:absolute;top:21px;left:54px;right:calc(-1 * clamp(20px,3vw,44px) + 12px);border-top:2px dashed var(--linie)}
.ablauf p{margin-top:8px}
@media (max-width:820px){.ablauf{grid-template-columns:1fr}.ablauf li:not(:last-child)::after{display:none}}

.papiere{margin-top:34px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.papiere li{background:var(--weiss);border:1.5px solid var(--linie);border-radius:20px;padding:24px 22px}
.papiere p{margin-top:8px;font-size:16.5px}
@media (max-width:820px){.papiere{grid-template-columns:1fr}}

.fragen{margin-top:28px;max-width:800px;display:grid;gap:10px}
.fragen details{background:var(--nebel);border-radius:16px;padding:0 22px}
.fragen summary{cursor:pointer;list-style:none;padding:18px 34px 18px 0;position:relative;font:700 18.5px/1.3 "Bricolage",sans-serif;color:var(--tinte)}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"";position:absolute;right:2px;top:22px;width:10px;height:10px;border-right:2.5px solid var(--gruen);border-bottom:2.5px solid var(--gruen);transform:rotate(45deg);transition:transform .15s}
.fragen details[open] summary::after{transform:rotate(-135deg);top:27px}
.fragen p{padding:0 0 20px;max-width:40em}

.schluss{background:var(--gruen);color:#d5e3d8;padding:clamp(50px,7vw,86px) 0}
.schluss .rand{display:grid;grid-template-columns:1fr auto;gap:28px;align-items:center}
.schluss h2{color:#fff}
.schluss p{margin-top:10px;max-width:30em}
.schluss a{color:#fff}
.schluss .gross{display:inline-block;background:var(--bernstein);color:var(--tinte);text-decoration:none;font:800 clamp(24px,3vw,34px)/1 "Bricolage",sans-serif;padding:20px 28px;border-radius:18px;white-space:nowrap}
@media (max-width:760px){.schluss .rand{grid-template-columns:1fr}}

.fuss{background:var(--tinte);color:#b9c7bd;padding:32px 0 96px;font-size:15px}
.fuss .rand{display:flex;flex-wrap:wrap;gap:14px 34px;justify-content:space-between}
.fuss a{color:#fff}
.leiste{display:none}
@media (max-width:700px){
  .leiste{display:grid;grid-template-columns:1fr 1fr;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:30;background:var(--weiss);border-top:1px solid var(--linie);padding:8px 10px calc(8px + env(safe-area-inset-bottom))}
  .leiste a{font:700 17px/1 "Bricolage",sans-serif;text-align:center;text-decoration:none;padding:15px 8px;border-radius:12px}
  .leiste a:first-child{background:var(--bernstein);color:var(--tinte)}
  .leiste a:last-child{background:var(--gruen-hell);color:var(--gruen)}
}
'''


def seite_b():
    wahl = "".join(f'<li><button type="button" data-art="{wert}" aria-pressed="false">{svg(p)}<b>{plural}</b></button></li>' for p, wert, plural, _ in ARTEN)
    arten = "".join(f'<li>{svg(p)}<h3>{plural}</h3><p>{text}</p></li>' for p, _, plural, text in ARTEN)
    zust = "".join(f"<li>{z}</li>" for z in ZUSTAND)
    ablauf = "".join(f"<li><h3>{t}</h3><p>{x}</p></li>" for t, x in SCHRITTE)
    papiere = "".join(f"<li><h3>{t}</h3><p>{x}</p></li>" for t, x in PAPIERE)
    fragen = "".join(f"<details><summary>{f}</summary><p>{a}</p></details>" for f, a in FRAGEN)
    return kopf("Fahrzeug verkaufen: Ankauf von PKW, LKW, Bussen und Baumaschinen | Autoverwertung.de.com", CSS_B, "#15402f") + f'''
<header class="oben">
  <div class="rand">
    <a class="marke" href="./"><i>AV</i>Autoverwertung.de.com</a>
    <nav aria-label="Hauptmenü"><a href="#ankauf">Was wir kaufen</a><a href="#ablauf">Ablauf</a><a href="#papiere">Papiere</a><a href="#fragen">Fragen</a></nav>
    <a class="ruf" href="{TEL_LINK}"><small>Anruf oder WhatsApp</small>{TEL}</a>
  </div>
</header>

<main>
<section class="frage">
  <div class="rand">
    <h1>Was möchtest du verkaufen?</h1>
    <p class="lead">Wir kaufen Fahrzeuge an, auch wenn sie nicht mehr fahren. Wähl aus, worum es geht, und du bekommst ein Angebot.</p>
    <ul class="wahl">{wahl}</ul>
  </div>
</section>

<section class="zeile">
  <div class="rand">
    <ul class="zusagen">
      <li><div><h3>Kostenlose Abholung in ganz Deutschland</h3><p>Wir kommen zu dir und laden auf, auch wenn das Fahrzeug nicht mehr rollt.</p></div></li>
      <li><div><h3>Geld bei der Übergabe</h3><p>Du bekommst deinen Preis, bevor wir vom Hof fahren.</p></div></li>
      <li><div><h3>Alles schriftlich</h3><p>Kaufvertrag, Hilfe bei der Abmeldung und, wenn verwertet wird, der Verwertungsnachweis.</p></div></li>
      <li><div><h3>Der Zustand ist uns egal</h3><p>Ohne TÜV, mit Motorschaden oder nach einem Unfall: Wir machen dir trotzdem ein Angebot.</p></div></li>
    </ul>
    {formular()}
  </div>
</section>

<section class="teil weiss" id="ankauf">
  <div class="rand">
    <h2>Wir nehmen alles, was auf Rädern steht</h2>
    <p class="vor">Die meisten Ankäufer nehmen nur Autos. Wir kommen auch für das, was größer ist oder schon lange auf dem Hof steht.</p>
    <ul class="arten">{arten}</ul>
    <p class="mehr">Dein Fahrzeug ist nicht dabei, zum Beispiel ein Motorrad? Ruf an: <a href="{TEL_LINK}">{TEL}</a>. Wir nehmen auch das.</p>
  </div>
</section>

<section class="teil gruen">
  <div class="rand">
    <h2>Das nehmen wir auch so</h2>
    <p class="vor">Du musst nichts reparieren, putzen oder zum Laufen bringen. Sag uns ehrlich, was los ist, dann stimmt auch der Preis.</p>
    <ul class="zustand">{zust}</ul>
  </div>
</section>

<section class="teil" id="ablauf">
  <div class="rand">
    <h2>So läuft der Verkauf ab</h2>
    <ol class="ablauf">{ablauf}</ol>
  </div>
</section>

<section class="teil" id="papiere" style="padding-top:0">
  <div class="rand">
    <h2>Das bekommst du schriftlich</h2>
    <p class="vor">Ein Fahrzeugverkauf ist Vertrauenssache. Deshalb bleibt bei uns nichts mündlich.</p>
    <ul class="papiere">{papiere}</ul>
  </div>
</section>

<section class="teil weiss" id="fragen">
  <div class="rand">
    <h2>Häufige Fragen</h2>
    <div class="fragen">{fragen}</div>
  </div>
</section>

<section class="schluss">
  <div class="rand">
    <div>
      <h2>Lieber kurz sprechen?</h2>
      <p>Ruf an und beschreib dein Fahrzeug, wir nennen dir einen Preis. Fotos kannst du uns per <a href="https://wa.me/{WA_NR}">WhatsApp</a> schicken.</p>
    </div>
    <a class="gross" href="{TEL_LINK}">{TEL}</a>
  </div>
</section>
</main>

<footer class="fuss">
  <div class="rand">
    <span>Autoverwertung.de.com, Ankauf und Verwertung von Fahrzeugen</span>
    <span><a href="impressum/">Impressum</a> &nbsp; <a href="#">Datenschutz</a></span>
  </div>
</footer>
<div class="leiste"><a href="{TEL_LINK}">Anrufen</a><a href="https://wa.me/{WA_NR}">WhatsApp</a></div>
''' + FUSS_JS


WAHL = '''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Entwürfe für autoverwertung.de.com | Snackable Ads</title>
<meta name="robots" content="noindex, nofollow">
<style>
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:grid;grid-template-columns:1fr 1fr;font:17px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
a{display:flex;flex-direction:column;justify-content:flex-end;padding:clamp(26px,5vw,64px);text-decoration:none;min-height:50vh}
a.a{background:#ffc400;color:#1d2023}
a.b{background:#15402f;color:#fff}
b{font-size:clamp(34px,5vw,64px);line-height:1;letter-spacing:-.02em}
span{max-width:22em;margin-top:14px}
a:focus-visible{outline:4px solid #fff;outline-offset:-10px}
p{position:fixed;top:0;left:0;right:0;margin:0;background:#fff3b0;color:#3a3000;font-weight:600;font-size:13px;text-align:center;padding:7px 14px}
@media (max-width:700px){body{grid-template-columns:1fr}}
</style>
</head>
<body>
<p>Zwei Entwürfe von Snackable Ads für autoverwertung.de.com. Gleiche Inhalte, verschiedenes Aussehen.</p>
<a class="a" href="a/"><b>Variante A</b><span>Maschinengelb: kräftig und direkt, mit dem Fuhrpark vom PKW bis zum Bagger.</span></a>
<a class="b" href="b/"><b>Variante B</b><span>Flaschengrün: ruhig und freundlich, Einstieg über die Frage "Was möchtest du verkaufen?"</span></a>
</body>
</html>
'''


IMPRESSUM_TEXT = f'''<main>
<section class="teil">
  <div class="rand recht">
    <h1>Impressum</h1>
    <p class="stand">Stand: Dezember 2026</p>
    <h2>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</h2>
    <p>Bochumer Autohandel<br>Inhaber: Adam El Lahib<br>Dieselstraße 33<br>44805 Bochum<br>Deutschland</p>
    <h2>Kontakt</h2>
    <p>Telefon: <a href="{TEL_LINK}">{TEL}</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a><br>Website: www.autoverwertung.de.com</p>
    <h2>Umsatzsteuer-ID</h2>
    <p>Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz: DE453941222</p>
    <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
    <p>Adam El Lahib, Dieselstraße 33, 44805 Bochum</p>
    <h2>Verbraucherschlichtung</h2>
    <p>Wir sind weder verpflichtet noch bereit, an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
    <h2>Haftung für Inhalte</h2>
    <p>Für die eigenen Inhalte dieser Website sind wir nach den allgemeinen Gesetzen verantwortlich (§ 7 Abs. 1 DDG). Wir sind aber nicht verpflichtet, fremde Informationen zu überwachen, die wir übermitteln oder speichern (§§ 8 bis 10 DDG). Erfahren wir von einer Rechtsverletzung, entfernen wir den betroffenen Inhalt umgehend.</p>
    <h2>Haftung für Links</h2>
    <p>Diese Website verlinkt auf Seiten anderer Anbieter, zum Beispiel auf WhatsApp. Auf deren Inhalte haben wir keinen Einfluss, verantwortlich ist der jeweilige Anbieter. Erfahren wir von rechtswidrigen Inhalten auf einer verlinkten Seite, entfernen wir den Link.</p>
    <h2>Urheberrecht</h2>
    <p>Texte, Bilder und Gestaltung dieser Website sind urheberrechtlich geschützt. Wer sie über den privaten Gebrauch hinaus nutzen möchte, braucht vorher unsere schriftliche Zustimmung.</p>
  </div>
</section>
</main>'''


def impressum(css, farbe, kopfzeile, fuss):
    seite = kopf("Impressum | Autoverwertung.de.com", css.replace('"../fonts/', '"../../fonts/'), farbe)
    seite = seite.replace('<a href="../">Zur anderen Variante</a>', '')
    return seite + kopfzeile + "\n\n" + IMPRESSUM_TEXT + "\n\n" + fuss + "\n</body>\n</html>\n"


FUSS_RECHT = f'''<footer class="fuss">
  <div class="rand">
    <span>Autoverwertung.de.com, Ankauf und Verwertung von Fahrzeugen</span>
    <span><a href="./">Impressum</a> &nbsp; <a href="#">Datenschutz</a></span>
  </div>
</footer>
<div class="leiste"><a href="{TEL_LINK}">Anrufen</a><a href="https://wa.me/{WA_NR}">WhatsApp</a></div>'''
NAV_RECHT = '<nav aria-label="Hauptmenü"><a href="../#ankauf">Was wir kaufen</a><a href="../#ablauf">Ablauf</a><a href="../#papiere">Papiere</a><a href="../#fragen">Fragen</a></nav>'
KOPF_A = f'''<header class="oben">
  <div class="rand">
    <a class="marke" href="../">Autoverwertung<span>.de.com</span></a>
    {NAV_RECHT}
    <a class="ruf" href="{TEL_LINK}">{TEL}</a>
  </div>
</header>'''
KOPF_B = f'''<header class="oben">
  <div class="rand">
    <a class="marke" href="../"><i>AV</i>Autoverwertung.de.com</a>
    {NAV_RECHT}
    <a class="ruf" href="{TEL_LINK}"><small>Anruf oder WhatsApp</small>{TEL}</a>
  </div>
</header>'''


def main():
    (ZIEL / "a").mkdir(parents=True, exist_ok=True)
    (ZIEL / "b").mkdir(parents=True, exist_ok=True)
    (ZIEL / "a" / "index.html").write_text(seite_a(), encoding="utf-8")
    (ZIEL / "b" / "index.html").write_text(seite_b(), encoding="utf-8")
    (ZIEL / "a" / "impressum").mkdir(parents=True, exist_ok=True)
    (ZIEL / "a" / "impressum" / "index.html").write_text(impressum(CSS_A, "#ffc400", KOPF_A, FUSS_RECHT), encoding="utf-8")
    (ZIEL / "b" / "impressum").mkdir(parents=True, exist_ok=True)
    (ZIEL / "b" / "impressum" / "index.html").write_text(impressum(CSS_B, "#15402f", KOPF_B, FUSS_RECHT), encoding="utf-8")
    (ZIEL / "index.html").write_text(WAHL, encoding="utf-8")
    print("Entwürfe geschrieben: autoverwertung/a, autoverwertung/b, autoverwertung/index.html")


if __name__ == "__main__":
    main()
