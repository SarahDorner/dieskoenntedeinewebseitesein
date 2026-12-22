#!/usr/bin/env python3
"""Ratgeber für autoverwertung.de.com (Feld der Seite: Verkaufen und Ankauf).

Wird von seite.py eingebunden. Jeder Beitrag bekommt eine eigene Seite unter /ratgeber/<slug>/,
dazu gibt es eine Übersicht unter /ratgeber/. Themen und Regeln stehen in der Projekt-Notiz
claude/adam-ratgeber-themenliste.md (Snackable Ads).

Regeln: Titel höchstens 65 Zeichen, Beschreibung höchstens 160, eine h1, keine Preise für Autos als Zahl,
über Adams Leistung nur, was auf der Startseite steht. Keine langen Gedankenstriche.
"""

# Fotos liegen in quelltext/autoverwertung/bilder/ und werden von seite.py nach /bilder/ kopiert.
# werkstatt-hebebuehne: IMG_20261210_130043 aus Adams Drive-Ordner, auf 3:2 zugeschnitten, ohne Metadaten,
# kein Kennzeichen, keine Person im Bild.

BEITRAEGE = [
    {
        "slug": "auto-mit-motorschaden-verkaufen",
        "seitentitel": "Auto mit Motorschaden verkaufen: reparieren oder verkaufen?",
        "h1": "Auto mit Motorschaden verkaufen: reparieren, privat verkaufen oder Ankauf?",
        "beschreibung": ("Motorschaden am Auto? So rechnest du nach, ob sich die Reparatur lohnt, "
                         "worauf du beim Privatverkauf achten musst und wie ein seriöser Ankauf abläuft."),
        "teaser": ("Reparieren, privat verkaufen oder an einen Ankäufer: was sich wann lohnt, "
                   "was du beim Verkauf sagen musst und woran du einen seriösen Ankauf erkennst."),
        "stand": "Dezember 2026",
        "karte": "Dein Auto hat einen Motorschaden?",  # Überschrift der Anrufkarte am Ende
        "fotos": ["werkstatt-hebebuehne"],
        "text": '''
<p class="einstieg">Der Motor klopft, die Warnleuchte geht an, und kurz danach geht gar nichts mehr. Die Werkstatt sagt: Motorschaden. Jetzt stehst du vor drei Möglichkeiten. Du lässt reparieren, du verkaufst das Auto selbst, oder du gibst es an einen Ankäufer. Welche davon für dich die beste ist, hängt vor allem von zwei Dingen ab: was genau kaputt ist und was das Auto ohne den Schaden noch wert wäre.</p>

<h2>Erst klären, was wirklich kaputt ist</h2>
<p>„Motorschaden“ ist ein Sammelbegriff. Dahinter kann ein gerissener Zahnriemen stecken, eine defekte Zylinderkopfdichtung oder ein Motor, der sich festgefressen hat. Das macht für die Reparatur einen großen Unterschied, für den Verkauf auch.</p>
<p>Lass dir deshalb von der Werkstatt aufschreiben, was sie gefunden hat, und frag nach einem Kostenvoranschlag. Das Papier hilft dir doppelt: Du kannst damit rechnen, und du kannst einem Käufer später genau sagen, was los ist.</p>

<h2>Reparieren: Wann lohnt sich das?</h2>
<p>Eine Motorinstandsetzung ist teuer, weil viel Arbeitszeit drinsteckt. AUTO BILD hat schon 2019 für einen überholten Vierzylinder rund 5.000 Euro samt Einbau genannt und daraus geschlossen, dass sich das meist nur bei relativ jungen Autos rechnet. Seitdem sind Stundensätze und Teilepreise eher gestiegen. Günstiger wird es mit einem gebrauchten Motor oder einem Austauschmotor, aber auch da kommen Einbau und Nebenteile dazu.</p>
<p>Eine einfache Rechnung hilft dir bei der Entscheidung:</p>
<ul>
<li>Was kostet die Reparatur laut Kostenvoranschlag?</li>
<li>Was wäre das Auto mit gesundem Motor auf dem Gebrauchtmarkt wert?</li>
<li>Was steht demnächst sonst noch an, zum Beispiel TÜV, Kupplung, Reifen oder Rost?</li>
</ul>
<p>Liegt die Reparatur nah am Wert des reparierten Autos oder sogar darüber, ist Verkaufen fast immer die bessere Wahl. Bei einem jungen, sonst gepflegten Auto oder einem Liebhaberstück kann sich die Reparatur dagegen lohnen.</p>

<h2>Privat verkaufen: geht, aber mit Aufwand</h2>
<p>Ein Auto mit Motorschaden darfst du natürlich privat verkaufen. Zwei Dinge solltest du dabei kennen.</p>
<p><strong>Der Schaden gehört in die Anzeige und in den Vertrag.</strong> Unter Privatleuten darfst du die Haftung für Mängel im Kaufvertrag ausschließen. Der Bundesgerichtshof hat das 2010 bestätigt (Az. VIII ZR 67/09). Dieser Ausschluss schützt dich aber nicht, wenn du einen Mangel kennst und verschweigst. Dann kann der Käufer trotzdem Ansprüche stellen, so steht es in § 444 BGB. Schreib den Motorschaden deshalb ausdrücklich in den Kaufvertrag, am besten mit dem, was die Werkstatt festgestellt hat.</p>
<p><strong>Das Auto muss irgendwie weg.</strong> Ein Auto, das nicht fährt, holt der Käufer nicht einfach an der Abschleppstange ab. Abschleppen ist nur als Nothilfe nach einer Panne gedacht. Ist das Auto schon abgemeldet, darf es ohnehin nicht auf eigener Achse über öffentliche Straßen. Ein Kurzzeitkennzeichen hilft hier auch nicht, denn das ist für Fahrten mit einem fahrbereiten Auto gedacht. Am Ende braucht der Käufer einen Anhänger oder einen Abschleppwagen.</p>
<p>Dazu kommt: Wer privat ein Auto mit Motorschaden sucht, schraubt meistens selbst und will wenig zahlen. Rechne also mit vielen Anfragen, die zu nichts führen, und mit Besichtigungen, bei denen nachverhandelt wird.</p>

<h2>Verkauf an einen Ankäufer: worauf du achten solltest</h2>
<p>Ein Ankäufer nimmt dir die Arbeit ab: Er kommt zu dir, lädt das Auto auf und kümmert sich um den Rest. Dafür musst du nicht reparieren, putzen oder inserieren. Ob ein Ankauf seriös ist, erkennst du an ein paar Punkten:</p>
<ul>
<li>Du bekommst den Preis, bevor jemand losfährt, und er gilt, wenn das Auto so ist, wie du es beschrieben hast.</li>
<li>Die Abholung kostet dich nichts, und das steht vorher fest.</li>
<li>Es gibt einen schriftlichen Kaufvertrag.</li>
<li>Du bekommst dein Geld bei der Übergabe, nicht erst Tage später.</li>
<li>Auf der Webseite stehen ein Impressum mit Adresse und echte Bewertungen, die du nachlesen kannst.</li>
</ul>
<p>Sei bei der Beschreibung ehrlich, auch wenn es weh tut. Wer am Telefon „läuft noch ein bisschen“ sagt und dann steht der Motor fest, bekommt vor Ort einen anderen Preis. Wer offen sagt, was los ist, hat beim Termin keine Überraschung.</p>

<figure class="foto im-text">
<img src="../../bilder/werkstatt-hebebuehne-700.jpg" srcset="../../bilder/werkstatt-hebebuehne-700.jpg 700w, ../../bilder/werkstatt-hebebuehne-1000.jpg 1000w" sizes="(max-width: 760px) 100vw, 720px" width="700" height="467" loading="lazy" alt="Unterboden eines Autos auf der roten Hebebühne in der Werkstatt, darunter ein Gerät zum Ablassen von Öl">
<figcaption>Ein Auto auf der Hebebühne in unserer Werkstatt.</figcaption>
</figure>

<h2>Was ist ein Auto mit Motorschaden noch wert?</h2>
<p>Eine feste Zahl kann dir seriös niemand nennen, ohne das Auto zu kennen. Der Preis hängt vor allem davon ab:</p>
<ul>
<li>Marke, Modell, Baujahr und Laufleistung</li>
<li>welche Art von Schaden es ist und ob der Motor noch dreht</li>
<li>wie gut der Rest ist: Getriebe, Karosserie, Rost, Innenraum, Unfallschäden</li>
<li>ob Teile von diesem Modell gefragt sind</li>
<li>ob Fahrzeugschein, Fahrzeugbrief und Schlüssel da sind</li>
</ul>
<p>Fotos helfen viel: einmal rundum, der Innenraum, der Tacho mit dem Kilometerstand und, wenn du hast, das Schreiben der Werkstatt. Damit bekommst du ein Angebot, das auch beim Termin noch stimmt.</p>

<h2>Abmelden nicht vergessen</h2>
<p>Solange das Auto angemeldet ist, laufen Kfz-Steuer und Versicherung weiter, auch wenn es nur noch herumsteht. Kläre beim Verkauf deshalb, wer abmeldet und bis wann. Für den Verkauf brauchst du Fahrzeugschein, Fahrzeugbrief und deinen Ausweis. Fehlt eines davon, sag es vorher, dann lässt sich das meistens klären.</p>

<h2>So läuft es bei uns</h2>
<p>Ruf an oder schreib uns per WhatsApp: Marke, Baujahr, was kaputt ist und wo das Auto steht. Fotos kannst du gleich mitschicken. Du bekommst einen Preis, und wenn er passt, machen wir einen Termin aus. Wir holen das Auto kostenlos ab, in ganz Deutschland, auch wenn es nicht mehr rollt. Das Geld bekommst du bei der Übergabe, dazu einen schriftlichen Kaufvertrag, und bei der Abmeldung helfen wir dir. Wie das im Einzelnen abläuft, steht auf der Startseite unter <a href="../../#ablauf">So läuft der Verkauf ab</a>.</p>
''',
        "quellen": [
            ("§ 444 BGB, Haftungsausschluss", "https://www.gesetze-im-internet.de/bgb/__444.html"),
            ("BGH, Urteil vom 17.02.2010, VIII ZR 67/09 (Besprechung)", "https://www.ra-kotz.de/fahrzeugkaufvertrag_privatleute_haftungsausschluss.htm"),
            ("bussgeldkatalog.org: Abgemeldetes Auto abschleppen", "https://www.bussgeldkatalog.org/abgemeldetes-auto-abschleppen/"),
            ("ADAC: Kurzzeitkennzeichen", "https://www.adac.de/rund-ums-fahrzeug/auto-kaufen-verkaufen/kfz-zulassung/kurzzeitkennzeichen/"),
            ("AUTO BILD: Austauschmotor beim Motorschaden (2019)", "https://www.autobild.de/artikel/austauschmotor-beim-motorschaden-14442849.html"),
        ],
    },
]
