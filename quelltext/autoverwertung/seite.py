#!/usr/bin/env python3
"""Baut die fertige Website autoverwertung.de.com (gewählte Variante B, Flaschengrün).

Aufruf im Repo-Hauptordner:  python3 quelltext/autoverwertung/seite.py
Schreibt nach /autoverwertung-de-com/. Dieser Ordner ist die Netlify-Basis der Live-Seite und zugleich
als Vorschau unter https://entwurf.snackable-ads.de/autoverwertung-de-com/ zu sehen.

Texte, Fahrzeugarten, Fragen, Telefonnummer und E-Mail stehen in bauen.py (gleicher Ordner) und gelten
für Entwurf und fertige Seite.

Livegang: Die leere Datei LIVE neben dieses Skript legen und neu bauen. Dann fallen die Google-Sperre
(noindex) und der gelbe Vorschau-Hinweis weg, robots.txt erlaubt das Lesen und sitemap.xml wird geschrieben.
Impressum, Datenschutz und Danke-Seite bleiben immer auf noindex.
"""
import datetime
import json
import pathlib
import re
import shutil
import sys
import urllib.parse

HIER = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import bauen as b  # noqa: E402
import ratgeber as rg  # noqa: E402

REPO = HIER.parents[1]
ZIEL = REPO / "autoverwertung-de-com"
DOMAIN = "https://autoverwertung.de.com"
LIVE = (HIER / "LIVE").exists()
FARBE = "#15402f"
STAND = "Dezember 2026"
# Echte Google-Bewertung von Adams Betrieb (gleiches Profil wie auf auto-schrottplatz.de). Freigabe Sarah 14.12.2026.
# Werte bei jeder Monatsübersicht mit dem Profil abgleichen, nie schätzen.
STIMMEN = ('''<section class="teil" id="stimmen" style="padding-top:0">
  <div class="rand">
    <h2>Das sagen Kunden bei Google</h2>
    <div class="stimmen">
      <blockquote class="stimme"><p>„… Mein Auto hatte einen Motorschaden und ich bin liegengeblieben. Die Jungs haben sofort einen Transport organisiert und mein Auto abgeholt und mir einen mehr als fairen Ankaufspreis gemacht und noch obendrauf die Abmeldung übernommen …“</p><footer><span class="s" aria-label="5 von 5 Sternen">★★★★★</span> maikglm, Google-Rezension 2026</footer></blockquote>
      <blockquote class="stimme"><p>„… Viele tolle Teile für mein Auto bekommen und die Preise waren absolut super und fair. Sehr nettes Team und da kommt man gerne wieder.“</p><footer><span class="s" aria-label="5 von 5 Sternen">★★★★★</span> Markus W., Google-Rezension 2026</footer></blockquote>
    </div>
    <p class="stimmen-link"><a href="https://www.google.com/maps/place/?q=place_id:ChIJBVyOATIfuUcR5EKjoBRwzWU" target="_blank" rel="noopener">Alle 236 Rezensionen bei Google ansehen</a></p>
  </div>
</section>''')
STERNE = ('<p class="sterne"><span aria-hidden="true">★</span> 4,6 von 5 Sternen bei '
          '<a href="https://www.google.com/maps/place/?q=place_id:ChIJBVyOATIfuUcR5EKjoBRwzWU" target="_blank" '
          'rel="noopener">236 Google-Bewertungen</a> <small>Stand: Dezember 2026</small></p>')
WA_LINK = f"https://wa.me/{b.WA_NR}?text=Hallo%2C%20ich%20m%C3%B6chte%20ein%20Fahrzeug%20verkaufen."

CSS_ZUSATZ = '''
.stimmen{display:grid;grid-template-columns:1fr 1fr;gap:18px clamp(20px,3vw,40px);margin-top:18px}
.stimme{margin:0;background:var(--weiss);border:1.5px solid var(--linie);border-radius:18px;padding:clamp(18px,2.4vw,26px)}
.stimme p{margin:0 0 12px;color:var(--tinte);font-size:17px;line-height:1.55}
.stimme footer{font-size:14.5px;color:var(--text)}
.stimme .s{color:#b07d00;letter-spacing:1px;margin-right:6px}
.stimmen-link{margin-top:16px;font-weight:600}
@media (max-width:700px){.stimmen{grid-template-columns:1fr}}
.nur-vorleser{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.sterne{margin-top:16px;font-weight:600;color:var(--tinte)}
.sterne span{color:#b07d00;margin-right:3px}
.sterne small{display:block;font-weight:500;font-size:14.5px;color:var(--text);margin-top:2px}
.falle{position:absolute!important;left:-9999px;width:1px;height:1px;overflow:hidden}
.feld input[type=file]{padding:10px;font-size:15px;height:auto}
.knopf.zweit{background:transparent;border:1.5px solid var(--gruen);color:var(--gruen);margin-top:10px;min-height:50px;font-size:16.5px}
.knopf.zweit:hover{background:var(--gruen-hell)}
.knopf[disabled]{opacity:.6;cursor:progress}
.status.fehler{color:#a4281b}
.schein .eilig{margin-top:14px;font-weight:600}
.recht .gross-link{display:inline-block;margin-top:22px;background:var(--bernstein);color:var(--tinte);text-decoration:none;font:700 19px/1 "Bricolage",sans-serif;padding:18px 24px;border-radius:14px}
.recht .zurueck{margin-top:22px}
/* Anrufen sichtbarer machen (Adam wird am liebsten angerufen) */
.oben .ruf{background:var(--bernstein);padding:9px 18px;border-radius:14px;align-items:center}
.oben .ruf:hover{background:var(--bernstein-tief)}
.oben .ruf small{color:var(--tinte)}
.anruf{margin-top:24px;display:flex;flex-wrap:wrap;align-items:center;gap:10px 20px}
.anruf a{display:inline-flex;align-items:center;gap:12px;min-height:62px;padding:0 28px;background:var(--bernstein);color:var(--tinte);font:800 clamp(20px,2vw,24px)/1 "Bricolage",sans-serif;border-radius:16px;text-decoration:none;white-space:nowrap}
.anruf a:hover{background:var(--bernstein-tief)}
.anruf a::before{content:"";width:22px;height:22px;flex:none;background:currentColor;-webkit-mask:var(--hoerer) center/contain no-repeat;mask:var(--hoerer) center/contain no-repeat}
.anruf small{font-size:15.5px;line-height:1.4;flex-basis:100%}
.anruf a.wa{background:transparent;box-shadow:inset 0 0 0 2px var(--gruen);color:var(--gruen)}
.anruf a.wa:hover{background:var(--gruen-hell)}
.anruf a.wa::before{-webkit-mask-image:var(--blase);mask-image:var(--blase)}
.telkarte .anruf a.wa{box-shadow:inset 0 0 0 2px #fff;color:#fff}
.telkarte .anruf a.wa:hover{background:rgba(255,255,255,.12)}
.schein .direkt-zwei{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.schein .direkt.wa{background:transparent;box-shadow:inset 0 0 0 1.5px var(--gruen);color:var(--gruen)}
.schein .direkt.wa:hover{background:var(--gruen-hell)}
.telkarte{margin-top:30px;background:var(--gruen);color:#d5e3d8;border-radius:22px;padding:clamp(22px,2.6vw,30px)}
.telkarte h3{color:#fff;font-size:clamp(21px,2vw,25px)}
.telkarte p{margin-top:8px}
.telkarte .anruf{margin-top:18px}
.telkarte .anruf small{color:#d5e3d8}
.teilefrage{margin-top:14px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 20px;background:var(--weiss);border:1.5px dashed var(--gruen);border-radius:18px;padding:14px 18px}
.teilefrage p{margin:0}
.teilefrage b{color:var(--tinte)}
.teilefrage button{all:unset;box-sizing:border-box;cursor:pointer;background:var(--gruen);color:#fff;font:700 17px/1 "Bricolage",sans-serif;padding:14px 20px;border-radius:12px;white-space:nowrap}
.teilefrage button[aria-expanded="true"]{background:var(--bernstein);color:var(--tinte)}
.teilefrage button:focus-visible{outline:3px solid var(--bernstein);outline-offset:3px}
.teile{margin-top:12px;background:var(--weiss);border-radius:18px;border:1.5px solid var(--linie);padding:clamp(20px,2.6vw,28px)}
.teile h2{font-size:clamp(22px,2.4vw,28px)}
.teile>p{margin-top:8px}
.teile ul{margin:16px 0 0;padding-left:22px;display:grid;gap:5px;list-style:disc}
.oder{display:flex;align-items:center;gap:14px;margin:18px 0 4px;font-size:14px;color:var(--text)}
.oder::before,.oder::after{content:"";flex:1;height:1px;background:var(--linie)}
.schein .direkt{display:flex;align-items:center;justify-content:center;gap:10px;min-height:54px;border-radius:14px;background:var(--gruen);color:#fff;font:700 18px/1 "Bricolage",sans-serif;text-decoration:none}
.schein .direkt:hover{background:#0f3023}
:root{--blase:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 3a9 9 0 0 0-7.8 13.5L3 21l4.7-1.2A9 9 0 1 0 12 3z'/%3E%3C/svg%3E");--hoerer:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z'/%3E%3C/svg%3E")}
/* Ratgeber (seit 22.12.2026) */
.artikel>*{max-width:720px}
.artikel h1{font-size:clamp(30px,4.2vw,46px);line-height:1.1;margin-bottom:10px}
.artikel h2{font-size:clamp(22px,2.4vw,28px);margin:38px 0 10px}
.artikel p,.artikel li{font-size:18px;line-height:1.65}
.artikel p{margin:0 0 14px}
.artikel ul{margin:4px 0 18px;padding-left:22px;display:grid;gap:6px;list-style:disc}
.artikel .einstieg{font-size:20px;color:var(--tinte)}
.artikel .stand{font-size:14.5px;color:var(--text);margin-bottom:22px}
.artikel a{color:var(--gruen);font-weight:600}
.krumen{font-size:14.5px;margin-bottom:16px}
.krumen a{color:var(--text)!important;font-weight:500!important}
.foto{margin:28px 0}
.foto img{display:block;width:100%;height:auto;border-radius:6px}
.foto figcaption{font-size:14.5px;color:var(--text);margin-top:8px}
.quellen{margin-top:34px;border-top:1px solid var(--linie);padding-top:16px}
.quellen h2{font-size:17px!important;margin:0 0 8px!important}
.quellen li{font-size:15px!important}
.artikel .telkarte{max-width:720px}
.ratgeber-liste{list-style:none!important;padding:0!important;gap:14px!important}
.ratgeber-liste li{background:var(--nebel);border-radius:16px;padding:18px 22px}
.ratgeber-liste a{font:700 20px/1.3 "Bricolage",sans-serif;text-decoration:none}
.ratgeber-liste p{margin:6px 0 0;font-size:16.5px}
.ratgeber-hinweis{margin-top:22px;font-size:17px}
@media (max-width:560px){.anruf a{width:100%;justify-content:center}.teile .anruf a{white-space:normal;text-align:center;font-size:19px;padding:14px 16px;line-height:1.2}.oben .ruf{padding:8px 12px}}
'''


def kopf(titel, beschreibung, pfad, tiefe, index=True, extra=""):
    """Seitenkopf. tiefe = Anzahl Ordner unter der Startseite, pfad = Adresse ab der Startseite."""
    hoch = "../" * tiefe
    sperre = "" if (LIVE and index) else '<meta name="robots" content="noindex, nofollow">\n'
    kanon = f'<link rel="canonical" href="{DOMAIN}/{pfad}">\n' if (LIVE and index) else ""
    bing = '<meta name="msvalidate.01" content="112D91FB7B50BC539776B4D797F401CD">\n' if (LIVE and index and pfad == "") else ""
    hinweis = "" if LIVE else '<p class="entwurf">Vorschau von Snackable Ads für autoverwertung.de.com. Diese Seite ist noch nicht online.</p>\n'
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{beschreibung}">
{bing}{sperre}{kanon}<meta name="theme-color" content="{FARBE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{beschreibung}">
<meta property="og:locale" content="de_DE">
<link rel="preload" href="{hoch}fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{hoch}style.css">
{extra}</head>
<body>
{hinweis}'''


def kopfzeile(tiefe):
    hoch = "../" * tiefe or "./"
    anker = "" if tiefe == 0 else hoch
    return f'''<header class="oben">
  <div class="rand">
    <a class="marke" href="{hoch}"><i>AV</i>Autoverwertung.de.com</a>
    <nav aria-label="Hauptmenü"><a href="{anker}#ankauf">Was wir kaufen</a><a href="{anker}#ablauf">Ablauf</a><a href="{anker}#papiere">Papiere</a><a href="{anker}#fragen">Fragen</a></nav>
    <a class="ruf" href="{b.TEL_LINK}"><small>Anruf oder WhatsApp</small>{b.TEL}</a>
  </div>
</header>'''


def fuss(tiefe):
    hoch = "../" * tiefe
    return f'''<footer class="fuss">
  <div class="rand">
    <span>Autoverwertung.de.com, Ankauf und Verwertung von Fahrzeugen</span>
    <span><a href="{hoch}ratgeber/">Ratgeber</a> &nbsp; <a href="{hoch}impressum/">Impressum</a> &nbsp; <a href="{hoch}datenschutz/">Datenschutz</a></span>
  </div>
</footer>
<div class="leiste"><a href="{b.TEL_LINK}">Anrufen</a><a href="https://wa.me/{b.WA_NR}">WhatsApp</a></div>
<script src="{hoch}app.js" defer></script>
</body>
</html>
'''


def formular():
    opts = "".join(f"<option>{wert}</option>" for _, wert, _, _ in b.ARTEN)
    zust = "".join(f"<option>{z}</option>" for z in ["Fährt noch", "Fährt nicht mehr", "Motorschaden", "Unfallschaden", "Ohne TÜV"])
    return f'''<form class="schein" id="anfrage" name="anfrage" method="POST" action="danke/" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="website" data-wa="{b.WA_NR}" data-tel="{b.TEL}" data-tel-link="{b.TEL_LINK}" autocomplete="on">
      <input type="hidden" name="form-name" value="anfrage">
      <p class="falle"><label>Bitte leer lassen <input name="website" tabindex="-1" autocomplete="off"></label></p>
      <h2 data-titel>Was ist dein Fahrzeug noch wert?</h2>
      <p class="schein-sub">Am schnellsten geht es per Anruf oder WhatsApp. Da bekommst du deinen Preis direkt.</p>
      <div class="direkt-zwei"><a class="direkt" href="{b.TEL_LINK}">Anrufen</a><a class="direkt wa" href="{WA_LINK}">WhatsApp</a></div>
      <p class="oder">oder über das Formular</p>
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
      <div class="feld">
        <label for="fotos">Fotos vom Fahrzeug (bis zu 3, freiwillig)</label>
        <input id="fotos" type="file" accept="image/*" multiple>
        <input class="falle" type="file" name="foto1" tabindex="-1" aria-hidden="true"><input class="falle" type="file" name="foto2" tabindex="-1" aria-hidden="true"><input class="falle" type="file" name="foto3" tabindex="-1" aria-hidden="true">
        <input type="hidden" name="seite" value="">
      </div>
      <button class="knopf" type="submit">Angebot anfragen</button>
      <button class="knopf zweit per-whatsapp" type="button">Lieber per WhatsApp</button>
      <p class="status" role="status" aria-live="polite"></p>
      <p class="klein">Lieber sprechen? <a href="{b.TEL_LINK}">{b.TEL}</a>. Wir nutzen deine Angaben nur für dein Angebot. Mehr dazu im <a href="datenschutz/">Datenschutz</a>.</p>
    </form>'''


def startseite():
    roh = b.seite_b()
    haupt = re.search(r"<main>.*?</main>", roh, re.S).group(0)
    alt = re.search(r'<form class="schein".*?</form>', haupt, re.S).group(0)
    haupt = haupt.replace(alt, formular())
    # Anrufen hervorheben: großer Knopf unter der Einleitung und eine Karte neben dem Formular
    lead = re.search(r'<p class="lead">.*?</p>', haupt, re.S).group(0)
    haupt = haupt.replace(lead, lead + f'''
    <p class="anruf"><a href="{b.TEL_LINK}">Jetzt anrufen: {b.TEL}</a><a class="wa" href="{WA_LINK}">WhatsApp schreiben</a><small>Am schnellsten geht es per Anruf oder WhatsApp. Wir sind Montag bis Freitag von 9 bis 18 Uhr und samstags von 9 bis 16 Uhr für dich da.</small></p>
    {STERNE}''', 1)
    # Weiche für Autoteile: eigene Karte unter den Auswahlkacheln, klappt die Teile-Nummer auf
    wahl = re.search(r'<ul class="wahl">.*?</ul>', haupt, re.S).group(0)
    haupt = haupt.replace(wahl, wahl + f'''
    <div class="teilefrage">
      <p><b>Du suchst ein Autoteil?</b> Für gebrauchte Teile ist Jusef dein Ansprechpartner.</p>
      <button type="button" data-weiche="teile" aria-expanded="false" aria-controls="teile">Autoteile anfragen</button>
    </div>
    <div class="teile" id="teile" hidden>
      <h2>Autoteile: bitte Jusef anrufen</h2>
      <p>Jusef macht bei uns den Teile-Verkauf. Er sagt dir direkt, ob dein Teil da ist und was es kostet.</p>
      <p class="anruf"><a href="{b.TEILE_TEL_LINK}" data-klick="teile">Teile anfragen: {b.TEILE_TEL}</a><a class="wa" href="{b.TEILE_WA}" data-klick="teile">WhatsApp schreiben</a><small>Erreichbar Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr.</small></p>
      <ul>
        <li>Gebrauchte Teile für alle Automarken, von A bis Z, je nach Bestand</li>
        <li>Abholen oder Versand, beides ist möglich</li>
        <li>Rücknahme nach Absprache</li>
        <li>Tipp: Schick per WhatsApp Marke, Modell, Baujahr und ein Foto vom Teil oder die Teilenummer</li>
      </ul>
    </div>''', 1)
    liste = re.search(r'<ul class="zusagen">.*?</ul>', haupt, re.S).group(0)
    # Überschrift nur für Vorleser: sonst folgt auf die h1 direkt eine h3 (Lighthouse, Website-Check 14.12.2026)
    haupt = haupt.replace(liste, f'''<div>
    <h2 class="nur-vorleser">Was wir dir zusagen</h2>
    {liste}
    <div class="telkarte">
      <h3>Ruf an oder schreib per WhatsApp</h3>
      <p>Sag uns, was du hast und wo es steht. Du bekommst deinen Preis direkt und wir machen gleich einen Termin aus. Fotos kannst du per WhatsApp einfach mitschicken.</p>
      <p class="anruf"><a href="{b.TEL_LINK}">{b.TEL}</a><a class="wa" href="{WA_LINK}">WhatsApp</a><small>Erreichbar Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr.</small></p>
    </div>
    </div>''', 1)
    # Website-Check 14.12.2026: Titel war 88 Zeichen lang, der Markenzusatz fällt auf der Startseite weg
    titel = re.search(r"<title>(.*?)</title>", roh, re.S).group(1).replace(" | Autoverwertung.de.com", "")
    # Echte Google-Rezensionen vor den Fragen (Freigabe Sarah 17.12.2026). Nur auf der Startseite, Text wörtlich aus Google Maps
    haupt = haupt.replace('<section class="teil weiss" id="fragen">', STIMMEN + '\n\n<section class="teil weiss" id="fragen">', 1)
    # Ratgeber-Hinweis unter den Fragen (seit 22.12.2026)
    rat = re.search(r'(<section class="teil weiss" id="fragen">.*?<div class="fragen">.*?</div>)', haupt, re.S).group(1)
    erster = rg.BEITRAEGE[0]
    haupt = haupt.replace(rat, rat + f'\n    <p class="ratgeber-hinweis">Mehr Antworten im <a href="ratgeber/">Ratgeber</a>, zum Beispiel: <a href="ratgeber/{erster['slug']}/">{erster['h1'].split(':')[0]}</a>.</p>', 1)
    fragen = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in b.FRAGEN]}
    firma = {"@context": "https://schema.org", "@type": "AutomotiveBusiness", "name": "Autoverwertung.de.com",
             "url": DOMAIN + "/", "telephone": "+" + b.WA_NR, "areaServed": {"@type": "Country", "name": "Deutschland"},
             "description": b.META}
    extra = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (firma, fragen))
    return kopf(titel, b.META, "", 0, extra=extra) + kopfzeile(0) + "\n\n" + haupt + "\n\n" + fuss(0)


def textseite(titel, pfad, inhalt):
    return (kopf(f"{titel} | Autoverwertung.de.com", f"{titel} von Autoverwertung.de.com.", pfad, 1, index=False)
            + kopfzeile(1) + f'\n\n<main>\n<section class="teil">\n  <div class="rand recht">\n{inhalt}\n  </div>\n</section>\n</main>\n\n' + fuss(1))


def impressum():
    inhalt = re.search(r'<div class="rand recht">\n(.*?)\n  </div>', b.IMPRESSUM_TEXT, re.S).group(1)
    return textseite("Impressum", "impressum/", inhalt)


def datenschutz():
    return textseite("Datenschutz", "datenschutz/", f'''    <h1>Datenschutz</h1>
    <p class="stand">Stand: {STAND}</p>
    <p>Hier steht, welche Daten wir verarbeiten, wenn du diese Website besuchst oder uns eine Anfrage schickst. Kurz gesagt: Wir setzen keine Cookies, nutzen keine Werbedienste und verwenden deine Angaben nur, um dir ein Angebot zu machen und dein Fahrzeug abzuholen.</p>

    <h2>Wer ist verantwortlich?</h2>
    <p>Adam El Lahib<br>Bochumer Autohandel<br>Dieselstraße 33<br>44805 Bochum<br>Telefon: <a href="{b.TEL_LINK}">{b.TEL}</a><br>E-Mail: <a href="mailto:{b.MAIL}">{b.MAIL}</a></p>

    <h2>Hosting und Server-Protokolle</h2>
    <p>Diese Website liegt bei Netlify (Netlify, Inc., San Francisco, USA). Wenn du eine Seite aufrufst, verarbeitet Netlify technisch notwendige Daten: deine IP-Adresse, Datum und Uhrzeit, die aufgerufene Seite und Angaben zu Browser und Gerät. Das ist nötig, um die Seite auszuliefern und sie vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DS-GVO. Unser berechtigtes Interesse ist der sichere und stabile Betrieb der Website.</p>
    <p>Netlify verarbeitet Daten auch auf Servern in den USA. Mit Netlify besteht ein Vertrag zur Auftragsverarbeitung.</p>

    <h2>Anfrageformular</h2>
    <p>Wenn du das Anfrageformular nutzt, verarbeiten wir deine Angaben: Fahrzeugart, Marke und Modell, Baujahr, Zustand, Ort, deine Telefonnummer, auf Wunsch deinen Namen und bis zu drei Fotos. Wir brauchen sie, um dir einen Preis zu nennen und einen Abholtermin abzustimmen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DS-GVO (Schritte vor einem Vertrag).</p>
    <p>Technisch läuft das Formular über Netlify Forms. Deine Angaben und Fotos werden dort gespeichert und uns per E-Mail zugeschickt. Fotos verkleinert dein Browser vor dem Senden.</p>

    <h2>Telefon, E-Mail und WhatsApp</h2>
    <p>Rufst du uns an oder schreibst du uns eine E-Mail, verarbeiten wir deine Angaben, um dein Anliegen zu bearbeiten (Art. 6 Abs. 1 lit. b DS-GVO).</p>
    <p>Die WhatsApp-Knöpfe auf dieser Website sind einfache Links. Erst wenn du darauf tippst, öffnet sich WhatsApp. Ab dann gelten die Datenschutzregeln von WhatsApp (WhatsApp Ireland Limited). Wenn du das nicht möchtest, ruf uns an oder nutze das Formular.</p>

    <h2>Cookies, Statistik und Schriften</h2>
    <p>Diese Website setzt keine Cookies und nutzt keine Werbedienste. Deshalb gibt es auch kein Cookie-Banner. Schriften, Grafiken und Skripte laden wir vom eigenen Speicherplatz, nicht von Servern Dritter.</p>
    <p>Wir zählen, wie oft auf „Anrufen“ und „WhatsApp“ getippt wird und auf welcher Seite. Dabei speichern wir nur die Art des Klicks und die Seite, keine Telefonnummer, keinen Namen und keine IP-Adresse. So sehen wir, ob die Kontaktwege gut zu finden sind. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DS-GVO.</p>

    <h2>Weitergabe von Daten</h2>
    <p>Wir verkaufen deine Daten nicht und geben sie nicht zu Werbezwecken weiter. Eine Weitergabe gibt es nur, soweit sie für Ankauf, Abholung und Verwertung deines Fahrzeugs nötig ist (zum Beispiel an die Zulassungsstelle für die Abmeldung) oder ein Gesetz sie vorschreibt.</p>

    <h2>Wie lange speichern wir?</h2>
    <p>Anfragen, aus denen kein Auftrag wird, löschen wir, sobald sie erledigt sind. Kaufverträge und Nachweise bewahren wir so lange auf, wie es Handels- und Steuerrecht verlangen.</p>

    <h2>Deine Rechte</h2>
    <p>Du kannst Auskunft über deine gespeicherten Daten verlangen, falsche Angaben berichtigen lassen, die Löschung oder Einschränkung der Verarbeitung verlangen, der Verarbeitung widersprechen und deine Daten in einem gängigen Format erhalten. Schreib uns dafür einfach an <a href="mailto:{b.MAIL}">{b.MAIL}</a>.</p>
    <p>Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel bei der Landesbeauftragten für Datenschutz und Informationsfreiheit Nordrhein-Westfalen.</p>

    <h2>Änderungen</h2>
    <p>Wenn sich an der Website etwas ändert, passen wir diese Erklärung an. Hier steht immer die aktuelle Fassung.</p>''')


def danke():
    return textseite("Danke", "danke/", f'''    <h1>Danke, deine Anfrage ist da.</h1>
    <p>Wir melden uns so schnell wie möglich bei dir, meist per Anruf oder WhatsApp.</p>
    <p><a class="gross-link" href="{b.TEL_LINK}">Eilig? Jetzt anrufen: {b.TEL}</a></p>
    <p class="zurueck"><a href="../">Zurück zur Startseite</a></p>''')


def nicht_gefunden():
    """404-Seite. Netlify liefert sie unter jeder Adresse aus, deshalb feste Pfade ab der Hauptadresse."""
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Seite nicht gefunden | Autoverwertung.de.com</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="{FARBE}">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="oben">
  <div class="rand">
    <a class="marke" href="/"><i>AV</i>Autoverwertung.de.com</a>
    <a class="ruf" href="{b.TEL_LINK}"><small>Anruf oder WhatsApp</small>{b.TEL}</a>
  </div>
</header>
<main>
<section class="teil">
  <div class="rand recht">
    <h1>Diese Seite gibt es nicht (mehr).</h1>
    <p>Vielleicht hat sich die Adresse geändert. Dein Fahrzeug kaufen wir trotzdem an, und wir holen es kostenlos ab.</p>
    <p><a class="gross-link" href="/">Zur Startseite</a></p>
  </div>
</section>
</main>
<script src="/app.js" defer></script>
</body>
</html>
'''


def ratgeber_beitrag(r):
    pfad = f"ratgeber/{r['slug']}/"
    artikel = {"@context": "https://schema.org", "@type": "Article", "headline": r["h1"], "description": r["beschreibung"],
               "inLanguage": "de", "mainEntityOfPage": DOMAIN + "/" + pfad,
               "author": {"@type": "Organization", "name": "Autoverwertung.de.com", "url": DOMAIN + "/"},
               "publisher": {"@type": "Organization", "name": "Autoverwertung.de.com", "url": DOMAIN + "/"}}
    if r["fotos"]:
        artikel["image"] = f"{DOMAIN}/bilder/{r['fotos'][0]}-1000.jpg"
    extra = f'<script type="application/ld+json">{json.dumps(artikel, ensure_ascii=False)}</script>\n'
    quellen = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in r["quellen"])
    return (kopf(r["seitentitel"], r["beschreibung"], pfad, 2, extra=extra) + kopfzeile(2) + f'''

<main>
<section class="teil">
  <div class="rand artikel">
    <p class="krumen"><a href="../../">Startseite</a> › <a href="../">Ratgeber</a></p>
    <h1>{r["h1"]}</h1>
    <p class="stand">Stand: {r["stand"]}</p>
{r["text"].strip()}
    <div class="telkarte">
      <h3>{r["karte"]}</h3>
      <p>Ruf an oder schreib per WhatsApp, was los ist und wo das Auto steht. Du bekommst deinen Preis direkt.</p>
      <p class="anruf"><a href="{b.TEL_LINK}">{b.TEL}</a><a class="wa" href="{WA_LINK}">WhatsApp</a><small>Erreichbar Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr.</small></p>
      <p>Lieber schriftlich? <a href="../../#anfrage" style="color:#fff">Zum Anfrageformular</a></p>
    </div>
    <div class="quellen">
      <h2>Quellen</h2>
      <ul>{quellen}</ul>
    </div>
  </div>
</section>
</main>

''' + fuss(2))


def ratgeber_uebersicht():
    eintraege = "".join(f'<li><a href="{r["slug"]}/">{r["h1"]}</a><p>{r["teaser"]}</p></li>' for r in rg.BEITRAEGE)
    return (kopf("Ratgeber: Fahrzeug verkaufen | Autoverwertung.de.com",
                 "Ratgeber zum Verkauf von Autos, Transportern und LKW, auch defekt: Was lohnt sich, was musst du beachten? Klare Antworten ohne Fachchinesisch.",
                 "ratgeber/", 1) + kopfzeile(1) + f'''

<main>
<section class="teil">
  <div class="rand artikel">
    <p class="krumen"><a href="../">Startseite</a></p>
    <h1>Ratgeber: Fahrzeug verkaufen</h1>
    <p class="einstieg">Antworten auf die Fragen, die wir am Telefon am häufigsten hören.</p>
    <ul class="ratgeber-liste">{eintraege}</ul>
  </div>
</section>
</main>

''' + fuss(1))


# Alte Ortsseiten der früheren autoverwertung.de.com, deren Stadt auf auto-schrottplatz.de eine eigene
# Stadtseite hat, leiten dorthin weiter (Sarahs Freigabe vom 14.12.2026). Schreibweise wie auf der alten Seite:
# Leerzeichen als Unterstrich, Umlaute im Klartext (so stehen sie in der Search Console, z. B.
# /Autoverwertung-Ludwigshafen_am_Rhein/, /Autoverschrottung-Lübeck/). Alle drei alten Muster werden abgedeckt.
# Schlüssel = Ordner der Stadtseite auf auto-schrottplatz.de, Wert = Schreibweisen der Stadt auf der alten Seite.
ALTE_PRAEFIXE = ("Autoverwertung", "Autoverschrottung", "Autoentsorgung")
STADTSEITEN_SCHROTTPLATZ = {
    "aachen": ["Aachen"], "augsburg": ["Augsburg"], "bergisch-gladbach": ["Bergisch_Gladbach"],
    "berlin": ["Berlin"], "bielefeld": ["Bielefeld"], "bochum": ["Bochum"], "bonn": ["Bonn"],
    "braunschweig": ["Braunschweig"], "bremen": ["Bremen"], "chemnitz": ["Chemnitz"],
    "darmstadt": ["Darmstadt"], "dortmund": ["Dortmund"], "dresden": ["Dresden"],
    "duesseldorf": ["Düsseldorf"], "duisburg": ["Duisburg"], "erfurt": ["Erfurt"], "essen": ["Essen"],
    "frankfurt-am-main": ["Frankfurt_am_Main", "Frankfurt"],
    "freiburg-im-breisgau": ["Freiburg_im_Breisgau", "Freiburg"],
    "gelsenkirchen": ["Gelsenkirchen"], "hagen": ["Hagen"],
    "halle-saale": ["Halle_Saale", "Halle_(Saale)", "Halle"],
    "hamburg": ["Hamburg"], "hamm": ["Hamm"], "hanau": ["Hanau"], "hannover": ["Hannover"],
    "heidelberg": ["Heidelberg"], "herne": ["Herne"], "kaiserslautern": ["Kaiserslautern"],
    "karlsruhe": ["Karlsruhe"], "kassel": ["Kassel"], "kiel": ["Kiel"], "koeln": ["Köln"],
    "krefeld": ["Krefeld"], "leipzig": ["Leipzig"], "leverkusen": ["Leverkusen"],
    "ludwigshafen-am-rhein": ["Ludwigshafen_am_Rhein", "Ludwigshafen"], "luebeck": ["Lübeck"],
    "magdeburg": ["Magdeburg"], "mainz": ["Mainz"], "mannheim": ["Mannheim"],
    "moenchengladbach": ["Mönchengladbach"], "muenchen": ["München"], "muenster": ["Münster"],
    "neuss": ["Neuss"], "nuernberg": ["Nürnberg"], "oberhausen": ["Oberhausen"],
    "offenbach-am-main": ["Offenbach_am_Main", "Offenbach"], "oldenburg": ["Oldenburg"],
    "osnabrueck": ["Osnabrück"], "paderborn": ["Paderborn"], "recklinghausen": ["Recklinghausen"],
    "regensburg": ["Regensburg"], "rostock": ["Rostock"], "saarbruecken": ["Saarbrücken"],
    "solingen": ["Solingen"], "stuttgart": ["Stuttgart"], "ulm": ["Ulm"], "wiesbaden": ["Wiesbaden"],
    "wuppertal": ["Wuppertal"],
    # Neue Stadtseiten vom 28.12.2026 (Freigabe Sarah): stärkste alte Ortsadressen dieser Seite
    "reutlingen": ["Reutlingen"], "hameln": ["Hameln"], "gifhorn": ["Gifhorn"], "schweinfurt": ["Schweinfurt"],
    "hildesheim": ["Hildesheim"], "greifswald": ["Greifswald"], "erding": ["Erding"],
    "bad-hersfeld": ["Bad_Hersfeld"],
}


def orts_weiterleitungen():
    """Regeln alte Ortsseite -> Stadtseite auf auto-schrottplatz.de. Bei Umlauten zusätzlich die
    prozentkodierte Form, damit die Regel unabhängig davon greift, wie Netlify den Pfad vergleicht."""
    zeilen = []
    for slug, namen in STADTSEITEN_SCHROTTPLATZ.items():
        if not (REPO / "auto-schrottplatz" / slug / "index.html").exists():
            raise SystemExit(f"Stadtseite auto-schrottplatz/{slug}/ fehlt, Weiterleitung wäre kaputt")
        ziel = f"https://auto-schrottplatz.de/{slug}/"
        for name in namen:
            for praefix in ALTE_PRAEFIXE:
                pfad = f"/{praefix}-{name}/"
                zeilen.append(f"{pfad:<50} {ziel:<55} 301")
                kodiert = urllib.parse.quote(pfad, safe="/_-().")
                if kodiert != pfad:
                    zeilen.append(f"{kodiert:<50} {ziel:<55} 301")
    return "\n".join(zeilen)


WEITERLEITUNGEN_KOPF = '''# Weiterleitungen der alten Adressen von autoverwertung.de.com (Netlify).
# Erzeugt von quelltext/autoverwertung/seite.py. Nicht von Hand ändern.

/kontakt.php        /#anfrage        301
/impressum.php      /impressum/      301
/datenschutz.php    /datenschutz/    301
/index.php          /                301
/kontakt            /#anfrage        301
/kontakt/           /#anfrage        301

# Alte Ortsseiten mit Gegenstück auf auto-schrottplatz.de (Freigabe Sarah 14.12.2026).
# Müssen vor den Platzhalter-Regeln stehen, Netlify nimmt die erste passende Regel.
'''

WEITERLEITUNGEN_ENDE = '''

# Alle übrigen alten Adressen der früheren Seite (rund 2.000 Ortsseiten nach dem Muster /Autoverschrottung-Ort/
# und alles andere, was es nicht mehr gibt) landen auf der Startseite. Sarahs Freigabe vom 10.12.2026.
# Die Regeln greifen nur, wenn es unter der Adresse keine Datei gibt. Müssen die letzten Zeilen bleiben.
# Bewusst mit Platzhaltern statt /*: Eine Regel /* nach / wertet Netlify als Schleife und wendet sie nicht an.
/:eins          /   301
/:eins/:zwei    /   301
'''

WEITERLEITUNGEN = WEITERLEITUNGEN_KOPF + orts_weiterleitungen() + WEITERLEITUNGEN_ENDE

NETLIFY_TOML = '''# Netlify-Einstellungen für autoverwertung.de.com.
# Im Netlify-Projekt als Basisordner "autoverwertung-de-com" eintragen. Kein Build-Befehl nötig.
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
'''


def main():
    for ordner in ("impressum", "datenschutz", "danke", "fonts", "netlify/functions"):
        (ZIEL / ordner).mkdir(parents=True, exist_ok=True)
    css = b.CSS_B.replace('"../fonts/', '"fonts/') + CSS_ZUSATZ
    (ZIEL / "style.css").write_text(css.strip() + "\n", encoding="utf-8")
    (ZIEL / "index.html").write_text(startseite(), encoding="utf-8")
    (ZIEL / "impressum" / "index.html").write_text(impressum(), encoding="utf-8")
    (ZIEL / "datenschutz" / "index.html").write_text(datenschutz(), encoding="utf-8")
    (ZIEL / "danke" / "index.html").write_text(danke(), encoding="utf-8")
    (ZIEL / "404.html").write_text(nicht_gefunden(), encoding="utf-8")
    (ZIEL / "_redirects").write_text(WEITERLEITUNGEN, encoding="utf-8")
    (ZIEL / "netlify.toml").write_text(NETLIFY_TOML, encoding="utf-8")
    for schrift in ("bricolage.woff2", "instrument.woff2"):
        shutil.copyfile(REPO / "autoverwertung" / "fonts" / schrift, ZIEL / "fonts" / schrift)
    shutil.copyfile(HIER / "app.js", ZIEL / "app.js")
    (ZIEL / "ratgeber").mkdir(exist_ok=True)
    (ZIEL / "ratgeber" / "index.html").write_text(ratgeber_uebersicht(), encoding="utf-8")
    for r in rg.BEITRAEGE:
        assert len(r["seitentitel"]) <= 65, r["slug"]
        assert len(r["beschreibung"]) <= 160, r["slug"]
        (ZIEL / "ratgeber" / r["slug"]).mkdir(exist_ok=True)
        (ZIEL / "ratgeber" / r["slug"] / "index.html").write_text(ratgeber_beitrag(r), encoding="utf-8")
    (ZIEL / "bilder").mkdir(exist_ok=True)
    for bild in sorted((HIER / "bilder").glob("*.jpg")):
        shutil.copyfile(bild, ZIEL / "bilder" / bild.name)
    for funktion in ("submission-created.js", "klick.js"):
        shutil.copyfile(HIER / "funktionen" / funktion, ZIEL / "netlify" / "functions" / funktion)
    if LIVE:
        heute = datetime.date.today().isoformat()
        (ZIEL / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
        (ZIEL / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"  <url><loc>{DOMAIN}/</loc><lastmod>{heute}</lastmod></url>\n"
            f"  <url><loc>{DOMAIN}/ratgeber/</loc><lastmod>{heute}</lastmod></url>\n"
            + "".join(f"  <url><loc>{DOMAIN}/ratgeber/{r['slug']}/</loc><lastmod>{heute}</lastmod></url>\n" for r in rg.BEITRAEGE)
            + "</urlset>\n", encoding="utf-8")
    else:
        (ZIEL / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
        (ZIEL / "sitemap.xml").unlink(missing_ok=True)
    print(f"autoverwertung-de-com geschrieben ({'LIVE' if LIVE else 'Vorschau, noindex'})")


if __name__ == "__main__":
    main()
