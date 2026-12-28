#!/usr/bin/env python3
"""Baut die Stadtseiten für Auto-Schrottplatz.de aus einer Vorlage.

Aufruf im Repo-Hauptordner:  python3 quelltext/auto-schrottplatz/stadtseiten.py
Schreibt nach auto-schrottplatz/<slug>/index.html.

Jede Stadt braucht eigene, echte Ortsangaben (Bezirke, Zulassungsstelle,
Besonderheiten, Umland). Nur den Stadtnamen tauschen reicht nicht, das wertet
Google als Brückenseite. Anrede gegenüber den Kunden: Du (Wunsch Adam, 22.11.2026).
"""
import html
import json
import hashlib
import pathlib

ZIEL = pathlib.Path(__file__).resolve().parents[2] / "auto-schrottplatz"
TEL = "0152 313 444 44"
TEL_LINK = "tel:+4915231344444"
WA = "https://wa.me/4915231344444"
MAIL = "info@auto-schrottplatz.de"
ADRESSE = {"@type": "PostalAddress", "streetAddress": "Hauptstr. 131", "postalCode": "51465",
           "addressLocality": "Bergisch Gladbach", "addressCountry": "DE"}

STAEDTE = [
    {
        "slug": "koeln",
        "name": "Köln",
        "bewohner": "Kölner",
        "in": "in Köln",
        "lead": "Von Chorweiler bis Porz, von Lindenthal bis Mülheim: Wir holen dein Fahrzeug kostenlos bei dir ab, zahlen dir den Restwert bei der Übergabe und melden das Auto kostenlos für dich ab.",
        "fakt_bezirke": "Abholung in allen neun Stadtbezirken, kostenlos",
        "ort_beispiel": "z. B. 50823 Ehrenfeld",
        "marke_beispiel": ("Ford", "Fiesta"),
        "meta": "Auto verschrotten in Köln: kostenlose Abholung in allen neun Stadtbezirken, oft in 6 Stunden. Restwert bar, Abmeldung kostenlos. Anruf: " + TEL,
        "praktisch": "Gerade in Köln ist das praktisch. Wer ein Auto ohne TÜV oder mit Motorschaden hat, darf damit nicht mehr quer durch die Stadt fahren, und ein Abschleppdienst zum nächsten Verwerter kostet schnell mehr, als das Auto wert ist.",
        "eng_titel": "Enge Veedel, Tiefgaragen, Hinterhöfe",
        "eng_text": "Viele Kölner Autos stehen dort, wo ein Abschleppwagen nicht einfach vorfahren kann: in der Tiefgarage in Deutz, im Hinterhof in Ehrenfeld, in der zugeparkten Straße in Nippes oder der Südstadt. Das ist für uns kein Problem. Wir holen dein Auto überall raus und bringen das passende Werkzeug mit. Schreib uns kurz, wie das Fahrzeug steht und ob es noch rollt.",
        "abmelden": "Für die Abmeldung ist die Kfz-Zulassungsstelle der Stadt Köln zuständig, alternativ geht es online über die internetbasierte Fahrzeugzulassung. Den Weg kannst du dir sparen: Wir melden dein Auto kostenlos für dich ab. Die Abmeldebescheinigung und den Verwertungsnachweis bekommst du per WhatsApp, E-Mail oder Post.",
        "abmelden_kurz": "Bei der Kfz-Zulassungsstelle der Stadt Köln oder online über die internetbasierte Fahrzeugzulassung. Einfacher: Wir melden dein Auto kostenlos für dich ab und schicken dir die Abmeldebescheinigung per WhatsApp, E-Mail oder Post.",
        "bezirke_titel": "Alle neun Kölner Stadtbezirke",
        "bezirke": [
            ("Innenstadt", "Altstadt-Nord, Altstadt-Süd, Neustadt-Nord, Neustadt-Süd, Deutz"),
            ("Rodenkirchen", "Bayenthal, Marienburg, Zollstock, Sürth, Rondorf, Weiß"),
            ("Lindenthal", "Sülz, Klettenberg, Braunsfeld, Junkersdorf, Weiden, Lövenich"),
            ("Ehrenfeld", "Ehrenfeld, Neuehrenfeld, Bickendorf, Vogelsang, Ossendorf"),
            ("Nippes", "Nippes, Riehl, Niehl, Weidenpesch, Longerich, Bilderstöckchen"),
            ("Chorweiler", "Chorweiler, Heimersdorf, Pesch, Worringen, Merkenich"),
            ("Porz", "Porz, Wahn, Urbach, Eil, Ensen, Zündorf"),
            ("Kalk", "Kalk, Vingst, Höhenberg, Ostheim, Merheim, Brück"),
            ("Mülheim", "Mülheim, Buchforst, Holweide, Dellbrück, Höhenhaus, Dünnwald"),
        ],
        "umland_titel": "Auch im Kölner Umland",
        "umland": [("LEV", "Leverkusen"), ("GL", "Bergisch Gladbach"), ("BM", "Hürth"), ("BM", "Frechen"),
                   ("BM", "Pulheim"), ("BM", "Brühl"), ("SU", "Troisdorf"), ("NE", "Dormagen")],
        "faq_titel": "Was Kölner uns oft fragen",
    },
    {
        "slug": "hamburg",
        "name": "Hamburg",
        "bewohner": "Hamburger",
        "in": "in Hamburg",
        "lead": "Von Blankenese bis Bergedorf, von Langenhorn bis Harburg: Wir holen dein Fahrzeug kostenlos bei dir ab, zahlen dir den Restwert bei der Übergabe und melden das Auto kostenlos für dich ab.",
        "fakt_bezirke": "Abholung in allen sieben Bezirken, kostenlos",
        "ort_beispiel": "z. B. 22765 Ottensen",
        "marke_beispiel": ("VW", "Polo"),
        "meta": "Auto verschrotten in Hamburg: kostenlose Abholung in allen sieben Bezirken, oft in 6 Stunden. Restwert bar, Abmeldung kostenlos. Anruf: " + TEL,
        "praktisch": "Gerade in Hamburg ist das praktisch. Wer ein Auto ohne TÜV oder mit Motorschaden hat, darf damit nicht mehr quer durch die Stadt fahren, und ein Abschleppdienst zum nächsten Verwerter kostet schnell mehr, als das Auto wert ist.",
        "eng_titel": "Enge Straßen, Tiefgaragen, Hinterhöfe",
        "eng_text": "Viele Hamburger Autos stehen dort, wo ein Abschleppwagen nicht einfach vorfahren kann: in der Tiefgarage in Eimsbüttel, im Hinterhof in Ottensen, in der zugeparkten Wohnstraße in Barmbek. Das ist für uns kein Problem. Wir holen dein Auto überall raus und bringen das passende Werkzeug mit. Schreib uns kurz, wie das Fahrzeug steht und ob es noch rollt.",
        "abmelden": "Für die Abmeldung ist in Hamburg der Landesbetrieb Verkehr (LBV) zuständig, alternativ geht es online über die internetbasierte Fahrzeugzulassung. Den Weg kannst du dir sparen: Wir melden dein Auto kostenlos für dich ab. Die Abmeldebescheinigung und den Verwertungsnachweis bekommst du per WhatsApp, E-Mail oder Post.",
        "abmelden_kurz": "Beim Landesbetrieb Verkehr (LBV) oder online über die internetbasierte Fahrzeugzulassung. Einfacher: Wir melden dein Auto kostenlos für dich ab und schicken dir die Abmeldebescheinigung per WhatsApp, E-Mail oder Post.",
        "bezirke_titel": "Alle sieben Hamburger Bezirke",
        "bezirke": [
            ("Hamburg-Mitte", "St. Pauli, St. Georg, Hamm, Billstedt, Wilhelmsburg, Finkenwerder"),
            ("Altona", "Ottensen, Bahrenfeld, Lurup, Osdorf, Blankenese, Rissen"),
            ("Eimsbüttel", "Eimsbüttel, Stellingen, Lokstedt, Niendorf, Schnelsen, Eidelstedt"),
            ("Hamburg-Nord", "Winterhude, Barmbek, Eppendorf, Fuhlsbüttel, Langenhorn"),
            ("Wandsbek", "Wandsbek, Bramfeld, Rahlstedt, Farmsen-Berne, Poppenbüttel, Volksdorf"),
            ("Bergedorf", "Bergedorf, Lohbrügge, Neuallermöhe, Kirchwerder"),
            ("Harburg", "Harburg, Heimfeld, Eißendorf, Neugraben-Fischbek, Hausbruch"),
        ],
        "umland_titel": "Auch im Hamburger Umland",
        "umland": [("SE", "Norderstedt"), ("PI", "Pinneberg"), ("PI", "Elmshorn"), ("STD", "Buxtehude"),
                   ("STD", "Stade"), ("WL", "Seevetal"), ("WL", "Buchholz"), ("LG", "Lüneburg")],
        "faq_titel": "Was Hamburger uns oft fragen",
    },
    {
        "slug": "leverkusen", "name": "Leverkusen", "bewohner": "Leverkusener",
        "von_bis": "Von Hitdorf bis Schlebusch, von Opladen bis Wiesdorf",
        "fakt_bezirke": "Abholung in allen drei Stadtbezirken, kostenlos",
        "ort_beispiel": "z. B. 51379 Opladen", "marke_beispiel": ("Opel", "Astra"),
        "eng_orte": "in der Tiefgarage in Wiesdorf, im Hinterhof in Opladen, auf dem engen Stellplatz in Manfort",
        "bezirke_titel": "Alle drei Leverkusener Stadtbezirke",
        "bezirke": [("Stadtbezirk I", "Wiesdorf, Manfort, Rheindorf, Hitdorf"),
                    ("Stadtbezirk II", "Opladen, Küppersteg, Bürrig, Quettingen, Bergisch Neukirchen"),
                    ("Stadtbezirk III", "Schlebusch, Steinbüchel, Lützenkirchen, Alkenrath")],
        "umland": [("K", "Köln"), ("GL", "Bergisch Gladbach"), ("GL", "Burscheid"), ("GL", "Leichlingen"),
                   ("ME", "Langenfeld"), ("ME", "Monheim"), ("GL", "Odenthal"), ("SG", "Solingen")],
    },
    {
        "slug": "bergisch-gladbach", "name": "Bergisch Gladbach", "bewohner": "Bergisch Gladbacher",
        "von_bis": "Von Schildgen bis Herkenrath, von Refrath bis Bensberg",
        "fakt_bezirke": "Abholung in allen Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 51427 Refrath", "marke_beispiel": ("VW", "Golf"),
        "stelle": "das Straßenverkehrsamt des Rheinisch-Bergischen Kreises",
        "eng_orte": "in der Tiefgarage in der Stadtmitte, am Hang in Bensberg, in der schmalen Einfahrt in Refrath",
        "bezirke_titel": "Alle Stadtteile von Bergisch Gladbach", "spalte": "Bereich",
        "bezirke": [("Stadtmitte und Norden", "Stadtmitte, Hebborn, Paffrath, Nussbaum, Katterbach, Schildgen, Hand"),
                    ("Gronau und Heidkamp", "Gronau, Heidkamp"),
                    ("Bensberg", "Bensberg, Kaule, Bockenberg, Moitzfeld, Lückerath"),
                    ("Refrath", "Refrath, Frankenforst, Lustheide, Kippekausen"),
                    ("Osten", "Herkenrath, Sand, Herrenstrunden, Bärbroich, Romaney")],
        "umland": [("K", "Köln"), ("LEV", "Leverkusen"), ("GL", "Overath"), ("GL", "Rösrath"),
                   ("GL", "Kürten"), ("GL", "Odenthal"), ("GL", "Wermelskirchen"), ("GM", "Lindlar")],
    },
    {
        "slug": "bonn", "name": "Bonn", "bewohner": "Bonner",
        "von_bis": "Von Tannenbusch bis Mehlem, von Duisdorf bis Beuel",
        "fakt_bezirke": "Abholung in allen vier Stadtbezirken, kostenlos",
        "ort_beispiel": "z. B. 53225 Beuel", "marke_beispiel": ("Ford", "Focus"),
        "eng_orte": "in der Tiefgarage in der Südstadt, im Hinterhof in der Nordstadt, in der engen Straße in Poppelsdorf",
        "bezirke_titel": "Alle vier Bonner Stadtbezirke",
        "bezirke": [("Bonn", "Zentrum, Südstadt, Nordstadt, Poppelsdorf, Kessenich, Endenich, Tannenbusch, Dottendorf"),
                    ("Bad Godesberg", "Friesdorf, Plittersdorf, Rüngsdorf, Muffendorf, Lannesdorf, Mehlem"),
                    ("Beuel", "Beuel-Mitte, Limperich, Pützchen, Vilich, Holzlar, Oberkassel"),
                    ("Hardtberg", "Duisdorf, Lengsdorf, Brüser Berg, Hardthöhe")],
        "umland": [("SU", "Sankt Augustin"), ("SU", "Troisdorf"), ("SU", "Siegburg"), ("SU", "Königswinter"),
                   ("SU", "Bornheim"), ("SU", "Meckenheim"), ("SU", "Bad Honnef"), ("BM", "Wesseling")],
    },
    {
        "slug": "duesseldorf", "name": "Düsseldorf", "bewohner": "Düsseldorfer",
        "von_bis": "Von Kaiserswerth bis Garath, von Oberkassel bis Gerresheim",
        "fakt_bezirke": "Abholung in allen zehn Stadtbezirken, kostenlos",
        "ort_beispiel": "z. B. 40227 Oberbilk", "marke_beispiel": ("Opel", "Corsa"),
        "eng_orte": "in der Tiefgarage in Pempelfort, im Hinterhof in Flingern, in der zugeparkten Straße in Bilk",
        "bezirke_titel": "Alle zehn Düsseldorfer Stadtbezirke",
        "bezirke": [("Stadtbezirk 1", "Altstadt, Carlstadt, Stadtmitte, Pempelfort, Derendorf, Golzheim"),
                    ("Stadtbezirk 2", "Flingern, Düsseltal"),
                    ("Stadtbezirk 3", "Bilk, Oberbilk, Unterbilk, Friedrichstadt, Hafen, Hamm, Flehe"),
                    ("Stadtbezirk 4", "Oberkassel, Niederkassel, Heerdt, Lörick"),
                    ("Stadtbezirk 5", "Kaiserswerth, Stockum, Lohausen, Wittlaer, Angermund"),
                    ("Stadtbezirk 6", "Rath, Unterrath, Lichtenbroich, Mörsenbroich"),
                    ("Stadtbezirk 7", "Gerresheim, Grafenberg, Ludenberg, Hubbelrath"),
                    ("Stadtbezirk 8", "Eller, Lierenfeld, Vennhausen, Unterbach"),
                    ("Stadtbezirk 9", "Benrath, Wersten, Holthausen, Hassels, Reisholz, Urdenbach"),
                    ("Stadtbezirk 10", "Garath, Hellerhof")],
        "umland": [("NE", "Neuss"), ("NE", "Meerbusch"), ("ME", "Ratingen"), ("ME", "Hilden"),
                   ("ME", "Erkrath"), ("ME", "Mettmann"), ("ME", "Langenfeld"), ("NE", "Dormagen")],
    },
    {
        "slug": "frankfurt-am-main", "name": "Frankfurt", "bewohner": "Frankfurter", "in": "in Frankfurt am Main",
        "stelle": "die Kfz-Zulassungsbehörde der Stadt Frankfurt",
        "von_bis": "Von Höchst bis Fechenheim, von Nieder-Eschbach bis Sachsenhausen",
        "fakt_bezirke": "Abholung in allen 16 Ortsbezirken, kostenlos",
        "ort_beispiel": "z. B. 60385 Bornheim", "marke_beispiel": ("Opel", "Corsa"),
        "eng_orte": "in der Tiefgarage im Nordend, im Hinterhof in Bockenheim, in der zugeparkten Straße in Sachsenhausen",
        "bezirke_titel": "Ganz Frankfurt, alle 16 Ortsbezirke", "spalte": "Gebiet",
        "bezirke": [("Innenstadt", "Altstadt, Innenstadt, Bahnhofsviertel, Gallus, Gutleutviertel, Nordend, Westend"),
                    ("Westen", "Höchst, Nied, Griesheim, Sossenheim, Unterliederbach, Zeilsheim, Sindlingen"),
                    ("Nordwesten", "Bockenheim, Rödelheim, Hausen, Praunheim, Heddernheim, Niederursel"),
                    ("Norden", "Eschersheim, Dornbusch, Bonames, Nieder-Eschbach, Kalbach-Riedberg, Harheim"),
                    ("Osten", "Bornheim, Ostend, Seckbach, Riederwald, Fechenheim, Bergen-Enkheim"),
                    ("Süden", "Sachsenhausen, Oberrad, Niederrad, Schwanheim")],
        "umland": [("OF", "Offenbach"), ("OF", "Neu-Isenburg"), ("HG", "Bad Homburg"), ("HG", "Oberursel"),
                   ("MTK", "Eschborn"), ("MTK", "Hofheim"), ("FB", "Bad Vilbel"), ("MKK", "Maintal")],
    },
    {
        "slug": "mainz", "name": "Mainz", "bewohner": "Mainzer",
        # Test seit 07.12.2026: 78 Einblendungen auf Platz 3 bis 4 ohne Klick. Wirkt der neue Titel, auf alle Städte übertragen.
        "titel": "Autoverwertung Mainz: Autoschrottplatz holt kostenlos ab, Restwert bar",
        "von_bis": "Von Mombach bis Laubenheim, von Finthen bis in die Neustadt",
        "fakt_bezirke": "Abholung in allen 15 Ortsbezirken, kostenlos",
        "ort_beispiel": "z. B. 55118 Neustadt", "marke_beispiel": ("Opel", "Astra"),
        "eng_orte": "in der Tiefgarage in der Oberstadt, im Hinterhof in der Neustadt, in der engen Gasse in der Altstadt",
        "bezirke_titel": "Alle 15 Mainzer Ortsbezirke", "spalte": "Gebiet",
        "bezirke": [("Innenstadt", "Altstadt, Neustadt, Oberstadt, Hartenberg-Münchfeld"),
                    ("Norden und Westen", "Mombach, Gonsenheim, Finthen, Drais"),
                    ("Südwesten", "Bretzenheim, Marienborn, Lerchenberg"),
                    ("Süden", "Weisenau, Laubenheim, Hechtsheim, Ebersheim")],
        "umland": [("WI", "Wiesbaden"), ("MZ", "Ingelheim"), ("MZ", "Budenheim"), ("MZ", "Nieder-Olm"),
                   ("MZ", "Bodenheim"), ("GG", "Rüsselsheim"), ("KH", "Bad Kreuznach"), ("AZ", "Alzey")],
    },
    {
        "slug": "wiesbaden", "name": "Wiesbaden", "bewohner": "Wiesbadener",
        "von_bis": "Von Dotzheim bis Nordenstadt, von Sonnenberg bis Mainz-Kastel",
        "fakt_bezirke": "Abholung in allen 26 Ortsbezirken, kostenlos",
        "ort_beispiel": "z. B. 65203 Biebrich", "marke_beispiel": ("VW", "Polo"),
        "eng_orte": "in der Tiefgarage im Westend, im Hinterhof im Rheingauviertel, am Hang in Sonnenberg",
        "bezirke_titel": "Alle 26 Wiesbadener Ortsbezirke", "spalte": "Gebiet",
        "bezirke": [("Innenstadt", "Mitte, Westend, Nordost, Südost, Rheingauviertel, Klarenthal"),
                    ("Am Rhein", "Biebrich, Schierstein, Mainz-Kastel, Mainz-Kostheim, Mainz-Amöneburg"),
                    ("Westen", "Dotzheim, Frauenstein"),
                    ("Osten", "Bierstadt, Erbenheim, Nordenstadt, Delkenheim, Igstadt, Kloppenheim"),
                    ("Nordosten", "Sonnenberg, Rambach, Naurod, Auringen, Medenbach, Breckenheim, Heßloch")],
        "umland": [("MZ", "Mainz"), ("RÜD", "Taunusstein"), ("RÜD", "Eltville"), ("RÜD", "Idstein"),
                   ("RÜD", "Niedernhausen"), ("RÜD", "Walluf"), ("MTK", "Hochheim"), ("MTK", "Hofheim")],
    },
    {
        "slug": "offenbach-am-main", "name": "Offenbach", "bewohner": "Offenbacher", "in": "in Offenbach am Main",
        "von_bis": "Von Kaiserlei bis Bieber, von Rumpenheim bis Lauterborn",
        "fakt_bezirke": "Abholung in allen Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 63075 Bürgel", "marke_beispiel": ("Opel", "Zafira"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, im Hinterhof im Nordend, im Mathildenviertel mit seinen engen Straßen",
        "bezirke_titel": "Alle Offenbacher Stadtteile", "spalte": "Gebiet",
        "bezirke": [("Innenstadt und Norden", "Innenstadt, Nordend, Hafen, Kaiserlei, Mathildenviertel"),
                    ("Westen und Süden", "Westend, Lauterborn, Rosenhöhe, Tempelsee, Buchrain"),
                    ("Osten", "Bürgel, Rumpenheim, Waldheim, Bieber")],
        "umland": [("F", "Frankfurt"), ("OF", "Mühlheim"), ("OF", "Obertshausen"), ("OF", "Heusenstamm"),
                   ("OF", "Neu-Isenburg"), ("OF", "Dietzenbach"), ("OF", "Dreieich"), ("OF", "Rodgau")],
    },
    {
        "slug": "hanau", "name": "Hanau", "bewohner": "Hanauer",
        "stelle": "die Kfz-Zulassungsstelle in Hanau",
        "von_bis": "Von Kesselstadt bis Großauheim, von Mittelbuchen bis Steinheim",
        "fakt_bezirke": "Abholung in allen Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 63456 Steinheim", "marke_beispiel": ("Opel", "Meriva"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, im Hinterhof im Lamboy, in der Altstadt von Steinheim",
        "bezirke_titel": "Alle Hanauer Stadtteile", "spalte": "Gebiet",
        "bezirke": [("Kernstadt", "Innenstadt, Nordwest, Südost, Lamboy"),
                    ("Westen", "Kesselstadt, Wilhelmsbad, Hohe Tanne"),
                    ("Am Main", "Steinheim, Klein-Auheim, Großauheim"),
                    ("Außenbereich", "Wolfgang, Mittelbuchen")],
        "umland": [("MKK", "Maintal"), ("MKK", "Bruchköbel"), ("MKK", "Erlensee"), ("MKK", "Rodenbach"),
                   ("MKK", "Großkrotzenburg"), ("OF", "Mühlheim"), ("OF", "Seligenstadt"), ("AB", "Kahl am Main")],
    },
    {
        "slug": "darmstadt", "name": "Darmstadt", "bewohner": "Darmstädter",
        "von_bis": "Von Wixhausen bis Eberstadt, von der Waldkolonie bis ins Woogsviertel",
        "fakt_bezirke": "Abholung in allen neun Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 64297 Eberstadt", "marke_beispiel": ("Opel", "Astra"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, im Hinterhof im Martinsviertel, in der engen Straße in Bessungen",
        "bezirke_titel": "Alle neun Darmstädter Stadtteile", "spalte": "Stadtteil",
        "bezirke": [("Darmstadt-Mitte", "Stadtzentrum, Kapellplatzviertel, St. Ludwig"),
                    ("Darmstadt-Nord", "Martinsviertel, Johannesviertel, Bürgerparkviertel"),
                    ("Darmstadt-Ost", "Woogsviertel, Mathildenhöhe, Edelsteinviertel"),
                    ("Darmstadt-West", "Waldkolonie, Heimstättensiedlung, Verlegerviertel"),
                    ("Bessungen", "Alt-Bessungen, Paulusviertel, Lincoln-Siedlung"),
                    ("Norden", "Arheilgen, Kranichstein, Wixhausen"),
                    ("Süden", "Eberstadt")],
        "umland": [("DA", "Griesheim"), ("DA", "Weiterstadt"), ("DA", "Pfungstadt"), ("DA", "Mühltal"),
                   ("DA", "Ober-Ramstadt"), ("DA", "Roßdorf"), ("DA", "Dieburg"), ("DA", "Seeheim-Jugenheim")],
    },
    {'slug': 'neuss',
     'name': 'Neuss',
     'bewohner': 'Neusser',
     'von_bis': 'Von der Furth bis Norf, von Holzheim bis Grimlinghausen',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 41460 Innenstadt',
     'marke_beispiel': ('Ford', 'Fiesta'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof auf der Furth, auf dem engen Stellplatz im Dreikönigenviertel',
     'bezirke_titel': 'Alle Neusser Stadtteile',
     'bezirke': [('Innenstadt', 'Innenstadt, Dreikönigenviertel, Hammfeld, Augustinusviertel'),
                 ('Norden', 'Furth, Weißenberg, Vogelsang, Barbaraviertel'),
                 ('Süden', 'Gnadental, Grimlinghausen, Uedesheim, Reuschenberg, Weckhoven, Erfttal'),
                 ('Außenorte', 'Holzheim, Grefrath, Hoisten, Norf, Rosellen, Allerheiligen')],
     'umland': [('D', 'Düsseldorf'),
                ('NE', 'Meerbusch'),
                ('NE', 'Kaarst'),
                ('NE', 'Korschenbroich'),
                ('NE', 'Grevenbroich'),
                ('NE', 'Dormagen'),
                ('MG', 'Mönchengladbach'),
                ('VIE', 'Willich')],
     'spalte': 'Gebiet',
     'stelle': 'das Straßenverkehrsamt des Rhein-Kreises Neuss'},
    {'slug': 'moenchengladbach',
     'name': 'Mönchengladbach',
     'bewohner': 'Mönchengladbacher',
     'von_bis': 'Von Neuwerk bis Wickrath, von Hardt bis Giesenkirchen',
     'fakt_bezirke': 'Abholung in allen vier Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 41236 Rheydt',
     'marke_beispiel': ('Opel', 'Corsa'),
     'eng_orte': 'in der Tiefgarage in der Stadtmitte, im Hinterhof in Eicken, in der engen Straße in Rheydt',
     'bezirke_titel': 'Ganz Mönchengladbach, alle vier Stadtbezirke',
     'bezirke': [('Nord', 'Stadtmitte, Eicken, Windberg, Waldhausen, Venn, Hardt'),
                 ('Süd', 'Rheydt, Geneicken, Pongs, Mülfort, Odenkirchen'),
                 ('Ost', 'Neuwerk, Lürrip, Giesenkirchen'),
                 ('West', 'Holt, Rheindahlen, Wickrath, Wanlo')],
     'umland': [('VIE', 'Viersen'),
                ('VIE', 'Willich'),
                ('VIE', 'Schwalmtal'),
                ('NE', 'Korschenbroich'),
                ('NE', 'Jüchen'),
                ('NE', 'Grevenbroich'),
                ('HS', 'Erkelenz'),
                ('HS', 'Wegberg')],
     'spalte': 'Gebiet'},
    {'slug': 'krefeld',
     'name': 'Krefeld',
     'bewohner': 'Krefelder',
     'von_bis': 'Von Hüls bis Fischeln, von Forstwald bis Uerdingen',
     'fakt_bezirke': 'Abholung in allen neun Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 47829 Uerdingen',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Stadtmitte, im Hinterhof in Cracau, in der schmalen Straße in Uerdingen',
     'bezirke_titel': 'Alle neun Krefelder Stadtbezirke',
     'bezirke': [('Mitte', 'Stadtmitte, Cracau'),
                 ('Nord', 'Inrath, Kliedbruch'),
                 ('West', 'Forstwald, Benrad, Kempener Feld'),
                 ('Süd', 'Dießem, Lehmheide'),
                 ('Ost', 'Bockum, Verberg, Traar, Gartenstadt, Elfrath'),
                 ('Hüls', 'Hüls'),
                 ('Fischeln', 'Fischeln'),
                 ('Oppum-Linn', 'Oppum, Linn'),
                 ('Uerdingen', 'Uerdingen, Gellep-Stratum')],
     'umland': [('NE', 'Meerbusch'),
                ('VIE', 'Willich'),
                ('VIE', 'Tönisvorst'),
                ('VIE', 'Kempen'),
                ('VIE', 'Viersen'),
                ('WES', 'Moers'),
                ('WES', 'Neukirchen-Vluyn'),
                ('DU', 'Duisburg')]},
    {'slug': 'aachen',
     'name': 'Aachen',
     'bewohner': 'Aachener',
     'von_bis': 'Von Richterich bis Kornelimünster, von Laurensberg bis Brand',
     'fakt_bezirke': 'Abholung in allen sieben Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 52078 Brand',
     'marke_beispiel': ('Renault', 'Clio'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof im Frankenberger Viertel, in der steilen Straße in Burtscheid',
     'bezirke_titel': 'Alle sieben Aachener Stadtbezirke',
     'bezirke': [('Aachen-Mitte', 'Innenstadt, Burtscheid, Frankenberger Viertel, Forst, Rothe Erde, Hörn'),
                 ('Brand', 'Brand'),
                 ('Eilendorf', 'Eilendorf'),
                 ('Haaren', 'Haaren, Verlautenheide'),
                 ('Kornelimünster/Walheim', 'Kornelimünster, Walheim, Oberforstbach, Lichtenbusch'),
                 ('Laurensberg', 'Laurensberg, Vaalserquartier, Soers, Orsbach'),
                 ('Richterich', 'Richterich, Horbach')],
     'umland': [('AC', 'Würselen'),
                ('AC', 'Herzogenrath'),
                ('AC', 'Stolberg'),
                ('AC', 'Eschweiler'),
                ('AC', 'Alsdorf'),
                ('AC', 'Baesweiler'),
                ('AC', 'Roetgen'),
                ('DN', 'Düren')],
     'stelle': 'das Straßenverkehrsamt der StädteRegion Aachen'},
    {'slug': 'solingen',
     'name': 'Solingen',
     'bewohner': 'Solinger',
     'von_bis': 'Von Gräfrath bis Burg, von Ohligs bis Höhscheid',
     'fakt_bezirke': 'Abholung in allen fünf Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 42697 Ohligs',
     'marke_beispiel': ('Opel', 'Astra'),
     'eng_orte': 'in der Tiefgarage in Solingen-Mitte, am steilen Hang in Höhscheid, in der schmalen Einfahrt in Gräfrath',
     'bezirke_titel': 'Alle fünf Solinger Stadtbezirke',
     'bezirke': [('Mitte', 'Innenstadt, Nordstadt, Südstadt'),
                 ('Burg/Höhscheid', 'Burg, Höhscheid, Widdert'),
                 ('Gräfrath', 'Gräfrath, Central, Ketzberg'),
                 ('Ohligs/Aufderhöhe/Merscheid', 'Ohligs, Aufderhöhe, Merscheid'),
                 ('Wald', 'Wald, Weyer, Fürkeltrath')],
     'umland': [('W', 'Wuppertal'),
                ('RS', 'Remscheid'),
                ('ME', 'Haan'),
                ('ME', 'Hilden'),
                ('ME', 'Langenfeld'),
                ('GL', 'Leichlingen'),
                ('GL', 'Wermelskirchen'),
                ('LEV', 'Leverkusen')]},
    {'slug': 'wuppertal',
     'name': 'Wuppertal',
     'bewohner': 'Wuppertaler',
     'von_bis': 'Von Vohwinkel bis Beyenburg, von Katernberg bis Cronenberg',
     'fakt_bezirke': 'Abholung in allen zehn Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 42327 Vohwinkel',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in Elberfeld, im Hinterhof in Barmen, an den steilen Straßen am Ölberg',
     'bezirke_titel': 'Alle zehn Wuppertaler Stadtbezirke',
     'bezirke': [('Elberfeld', 'Innenstadt, Nordstadt, Südstadt, Ostersbaum'),
                 ('Elberfeld-West', 'Sonnborn, Varresbeck, Zoo, Nützenberg'),
                 ('Uellendahl-Katernberg', 'Uellendahl, Katernberg, Dönberg'),
                 ('Vohwinkel', 'Vohwinkel, Tesche, Schöller-Dornap'),
                 ('Cronenberg', 'Cronenberg, Küllenhahn, Hahnerberg, Sudberg'),
                 ('Barmen', 'Barmen-Mitte, Loh, Sedansberg, Hatzfeld, Lichtenplatz'),
                 ('Oberbarmen', 'Oberbarmen, Wichlinghausen, Nächstebreck'),
                 ('Heckinghausen', 'Heckinghausen, Heidt'),
                 ('Langerfeld-Beyenburg', 'Langerfeld, Beyenburg'),
                 ('Ronsdorf', 'Ronsdorf')],
     'umland': [('SG', 'Solingen'),
                ('RS', 'Remscheid'),
                ('ME', 'Velbert'),
                ('ME', 'Wülfrath'),
                ('ME', 'Haan'),
                ('ME', 'Mettmann'),
                ('EN', 'Schwelm'),
                ('EN', 'Sprockhövel')]},
    {'slug': 'dortmund',
     'name': 'Dortmund',
     'bewohner': 'Dortmunder',
     'von_bis': 'Von Mengede bis Aplerbeck, von Eving bis Hombruch',
     'fakt_bezirke': 'Abholung in allen zwölf Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 44263 Hörde',
     'marke_beispiel': ('Opel', 'Astra'),
     'eng_orte': 'in der Tiefgarage im Kreuzviertel, im Hinterhof in der Nordstadt, in der zugeparkten Straße im Kaiserviertel',
     'bezirke_titel': 'Alle zwölf Dortmunder Stadtbezirke',
     'bezirke': [('Innenstadt (West, Nord, Ost)', 'City, Kreuzviertel, Nordstadt, Kaiserviertel, Dorstfeld'),
                 ('Eving', 'Eving, Brechten, Lindenhorst'),
                 ('Scharnhorst', 'Scharnhorst, Derne, Husen, Kurl, Lanstrop'),
                 ('Brackel', 'Brackel, Asseln, Wickede, Wambel'),
                 ('Aplerbeck', 'Aplerbeck, Berghofen, Sölde, Schüren'),
                 ('Hörde', 'Hörde, Benninghofen, Wellinghofen, Holzen, Syburg'),
                 ('Hombruch', 'Hombruch, Barop, Eichlinghofen, Kirchhörde'),
                 ('Lütgendortmund', 'Lütgendortmund, Bövinghausen, Marten, Oespel, Kley'),
                 ('Huckarde', 'Huckarde, Kirchlinde, Deusen, Rahm'),
                 ('Mengede', 'Mengede, Nette, Bodelschwingh, Westerfilde, Oestrich')],
     'umland': [('UN', 'Lünen'),
                ('UN', 'Unna'),
                ('UN', 'Schwerte'),
                ('UN', 'Kamen'),
                ('UN', 'Holzwickede'),
                ('RE', 'Castrop-Rauxel'),
                ('EN', 'Witten'),
                ('EN', 'Herdecke')]},
    {'slug': 'essen',
     'name': 'Essen',
     'bewohner': 'Essener',
     'von_bis': 'Von Karnap bis Kettwig, von Frintrop bis Kupferdreh',
     'fakt_bezirke': 'Abholung in allen neun Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 45130 Rüttenscheid',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in Rüttenscheid, im Hinterhof in Frohnhausen, in der zugeparkten Straße in Holsterhausen',
     'bezirke_titel': 'Alle neun Essener Stadtbezirke',
     'bezirke': [('I Stadtmitte/Frillendorf', 'Stadtkern, Südviertel, Ostviertel, Nordviertel, Huttrop, Frillendorf'),
                 ('II Rüttenscheid/Bergerhausen', 'Rüttenscheid, Bergerhausen, Rellinghausen, Stadtwald'),
                 ('III Essen-West', 'Altendorf, Frohnhausen, Holsterhausen, Haarzopf, Margarethenhöhe'),
                 ('IV Borbeck', 'Borbeck, Dellwig, Frintrop, Bedingrade, Schönebeck, Bochold'),
                 ('V Altenessen/Karnap/Vogelheim', 'Altenessen, Karnap, Vogelheim'),
                 ('VI Zollverein', 'Katernberg, Schonnebeck, Stoppenberg'),
                 ('VII Steele/Kray', 'Steele, Kray, Freisenbruch, Horst, Leithe'),
                 ('VIII Ruhrhalbinsel', 'Kupferdreh, Heisingen, Überruhr, Burgaltendorf, Byfang'),
                 ('IX Werden/Kettwig/Bredeney', 'Werden, Kettwig, Bredeney, Heidhausen, Fischlaken')],
     'umland': [('MH', 'Mülheim'),
                ('OB', 'Oberhausen'),
                ('BOT', 'Bottrop'),
                ('RE', 'Gladbeck'),
                ('ME', 'Velbert'),
                ('ME', 'Heiligenhaus'),
                ('ME', 'Ratingen'),
                ('EN', 'Hattingen')]},
    {'slug': 'duisburg',
     'name': 'Duisburg',
     'bewohner': 'Duisburger',
     'von_bis': 'Von Walsum bis Mündelheim, von Baerl bis Neudorf',
     'fakt_bezirke': 'Abholung in allen sieben Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 47226 Rheinhausen',
     'marke_beispiel': ('Ford', 'Focus'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in Hochfeld, in der engen Straße in Ruhrort',
     'bezirke_titel': 'Alle sieben Duisburger Stadtbezirke',
     'bezirke': [('Walsum', 'Walsum, Aldenrade, Overbruch, Vierlinden'),
                 ('Hamborn', 'Marxloh, Obermarxloh, Neumühl, Röttgersbach'),
                 ('Meiderich/Beeck', 'Meiderich, Beeck, Bruckhausen, Laar, Beeckerwerth'),
                 ('Homberg/Ruhrort/Baerl', 'Homberg, Hochheide, Ruhrort, Baerl'),
                 ('Mitte', 'Altstadt, Duissern, Neudorf, Hochfeld, Wanheimerort, Kaßlerfeld'),
                 ('Rheinhausen', 'Rheinhausen, Hochemmerich, Friemersheim, Bergheim, Rumeln-Kaldenhausen'),
                 ('Süd', 'Buchholz, Huckingen, Großenbaum, Wedau, Bissingheim, Rahm, Mündelheim')],
     'umland': [('WES', 'Moers'),
                ('WES', 'Dinslaken'),
                ('WES', 'Rheinberg'),
                ('WES', 'Kamp-Lintfort'),
                ('MH', 'Mülheim'),
                ('OB', 'Oberhausen'),
                ('KR', 'Krefeld'),
                ('ME', 'Ratingen')]},
    {'slug': 'bochum',
     'name': 'Bochum',
     'bewohner': 'Bochumer',
     'von_bis': 'Von Gerthe bis Dahlhausen, von Wattenscheid bis Langendreer',
     'fakt_bezirke': 'Abholung in allen sechs Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 44866 Wattenscheid',
     'marke_beispiel': ('Opel', 'Astra'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in Ehrenfeld, in der zugeparkten Straße in Hamme',
     'bezirke_titel': 'Alle sechs Bochumer Stadtbezirke',
     'bezirke': [('Mitte', 'Innenstadt, Ehrenfeld, Grumme, Hamme, Hordel, Hofstede, Riemke, Altenbochum'),
                 ('Wattenscheid', 'Wattenscheid-Mitte, Günnigfeld, Höntrop, Leithe, Eppendorf, Westenfeld'),
                 ('Nord', 'Gerthe, Harpen, Hiltrop, Bergen, Kornharpen'),
                 ('Ost', 'Langendreer, Werne, Laer'),
                 ('Süd', 'Querenburg, Stiepel, Wiemelhausen, Steinkuhl'),
                 ('Südwest', 'Weitmar, Linden, Dahlhausen')],
     'umland': [('HER', 'Herne'),
                ('EN', 'Witten'),
                ('EN', 'Hattingen'),
                ('EN', 'Sprockhövel'),
                ('RE', 'Castrop-Rauxel'),
                ('GE', 'Gelsenkirchen'),
                ('E', 'Essen'),
                ('DO', 'Dortmund')]},
    {'slug': 'gelsenkirchen',
     'name': 'Gelsenkirchen',
     'bewohner': 'Gelsenkirchener',
     'von_bis': 'Von Scholven bis Ückendorf, von Horst bis Resse',
     'fakt_bezirke': 'Abholung in allen fünf Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 45894 Buer',
     'marke_beispiel': ('Opel', 'Corsa'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof in Schalke, in der engen Straße in Ückendorf',
     'bezirke_titel': 'Alle fünf Gelsenkirchener Stadtbezirke',
     'bezirke': [('Mitte', 'Altstadt, Schalke, Schalke-Nord, Bismarck, Bulmke-Hüllen, Feldmark, Heßler'),
                 ('Nord', 'Buer, Scholven, Hassel'),
                 ('West', 'Horst, Beckhausen'),
                 ('Ost', 'Erle, Resse, Resser Mark'),
                 ('Süd', 'Ückendorf, Rotthausen, Neustadt')],
     'umland': [('RE', 'Herten'),
                ('RE', 'Gladbeck'),
                ('RE', 'Marl'),
                ('RE', 'Recklinghausen'),
                ('BOT', 'Bottrop'),
                ('HER', 'Herne'),
                ('E', 'Essen'),
                ('BO', 'Bochum')]},
    {'slug': 'oberhausen',
     'name': 'Oberhausen',
     'bewohner': 'Oberhausener',
     'von_bis': 'Von Schmachtendorf bis Alstaden, von Lirich bis Osterfeld',
     'fakt_bezirke': 'Abholung in allen drei Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 46145 Sterkrade',
     'marke_beispiel': ('Ford', 'Fiesta'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in Lirich, auf dem engen Stellplatz in Sterkrade',
     'bezirke_titel': 'Alle drei Oberhausener Stadtbezirke',
     'bezirke': [('Alt-Oberhausen', 'Innenstadt, Styrum, Dümpten, Alstaden, Lirich, Bermensfeld, Schlad, Borbeck'),
                 ('Sterkrade', 'Sterkrade-Mitte, Buschhausen, Schmachtendorf, Holten, Königshardt, Tackenberg, Alsfeld'),
                 ('Osterfeld', 'Osterfeld-Mitte, Klosterhardt, Rothebusch, Vondern, Vonderort')],
     'umland': [('MH', 'Mülheim'),
                ('BOT', 'Bottrop'),
                ('DU', 'Duisburg'),
                ('E', 'Essen'),
                ('RE', 'Gladbeck'),
                ('WES', 'Dinslaken'),
                ('WES', 'Voerde'),
                ('WES', 'Hünxe')]},
    {'slug': 'herne',
     'name': 'Herne',
     'bewohner': 'Herner',
     'von_bis': 'Von Wanne bis Börnig, von Baukau bis Röhlinghausen',
     'fakt_bezirke': 'Abholung in allen vier Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 44649 Wanne',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in Herne-Mitte, im Hinterhof in Wanne, in der schmalen Zechensiedlungsstraße in Sodingen',
     'bezirke_titel': 'Alle vier Herner Stadtbezirke',
     'bezirke': [('Herne-Mitte', 'Herne-Mitte, Herne-Süd, Baukau'),
                 ('Wanne', 'Wanne, Bickern, Unser Fritz, Crange'),
                 ('Eickel', 'Eickel, Röhlinghausen, Wanne-Süd, Holsterhausen'),
                 ('Sodingen', 'Sodingen, Börnig, Holthausen, Horsthausen')],
     'umland': [('BO', 'Bochum'),
                ('GE', 'Gelsenkirchen'),
                ('DO', 'Dortmund'),
                ('RE', 'Castrop-Rauxel'),
                ('RE', 'Recklinghausen'),
                ('RE', 'Herten'),
                ('RE', 'Datteln'),
                ('EN', 'Witten')]},
    {'slug': 'hagen',
     'name': 'Hagen',
     'bewohner': 'Hagener',
     'von_bis': 'Von Vorhalle bis Dahl, von Haspe bis Hohenlimburg',
     'fakt_bezirke': 'Abholung in allen fünf Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 58135 Haspe',
     'marke_beispiel': ('Opel', 'Meriva'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in Wehringhausen, an den steilen Straßen in Emst',
     'bezirke_titel': 'Alle fünf Hagener Stadtbezirke',
     'bezirke': [('Mitte', 'Innenstadt, Altenhagen, Wehringhausen, Emst, Eppenhausen'),
                 ('Nord', 'Boele, Vorhalle, Kabel, Bathey, Helfe, Garenfeld'),
                 ('Haspe', 'Haspe, Westerbauer, Spielbrink'),
                 ('Eilpe/Dahl', 'Eilpe, Delstern, Selbecke, Dahl, Rummenohl, Priorei'),
                 ('Hohenlimburg', 'Hohenlimburg, Elsey, Halden, Berchum, Henkhausen')],
     'umland': [('EN', 'Wetter'),
                ('EN', 'Herdecke'),
                ('EN', 'Gevelsberg'),
                ('EN', 'Ennepetal'),
                ('EN', 'Breckerfeld'),
                ('MK', 'Iserlohn'),
                ('UN', 'Schwerte'),
                ('DO', 'Dortmund')]},
    {'slug': 'hamm',
     'name': 'Hamm',
     'bewohner': 'Hammer',
     'von_bis': 'Von Bockum-Hövel bis Rhynern, von Herringen bis Uentrop',
     'fakt_bezirke': 'Abholung in allen sieben Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 59075 Bockum-Hövel',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof im Hammer Westen, in der schmalen Siedlungsstraße in Herringen',
     'bezirke_titel': 'Alle sieben Hammer Stadtbezirke',
     'bezirke': [('Mitte', 'Innenstadt, Hammer Westen, Hammer Osten, Hammer Süden'),
                 ('Bockum-Hövel', 'Bockum, Hövel'),
                 ('Heessen', 'Heessen'),
                 ('Rhynern', 'Rhynern, Berge, Westtünnen, Osttünnen'),
                 ('Uentrop', 'Uentrop, Werries, Braam-Ostwennemar, Mark'),
                 ('Pelkum', 'Pelkum, Wiescherhöfen, Lohauserholz'),
                 ('Herringen', 'Herringen')],
     'umland': [('WAF', 'Ahlen'),
                ('WAF', 'Drensteinfurt'),
                ('UN', 'Bönen'),
                ('UN', 'Kamen'),
                ('UN', 'Bergkamen'),
                ('UN', 'Werne'),
                ('UN', 'Unna'),
                ('SO', 'Welver')]},
    {'slug': 'recklinghausen',
     'name': 'Recklinghausen',
     'bewohner': 'Recklinghäuser',
     'von_bis': 'Von Speckhorn bis Hochlarmark, von Hochlar bis Suderwich',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 45665 Suderwich',
     'marke_beispiel': ('Opel', 'Corsa'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof im Paulusviertel, in der schmalen Zechensiedlungsstraße in Hochlarmark',
     'bezirke_titel': 'Alle Recklinghäuser Stadtteile',
     'bezirke': [('Innenstadt', 'Altstadt, Nordviertel, Westviertel, Paulusviertel, Ostviertel'),
                 ('Süden', 'Hochlarmark, Grullbad, Süd, König Ludwig, Hillerheide'),
                 ('Osten', 'Hillen, Suderwich, Essel, Berghausen'),
                 ('Westen und Norden', 'Hochlar, Stuckenbusch, Speckhorn')],
     'umland': [('RE', 'Herten'),
                ('RE', 'Marl'),
                ('RE', 'Oer-Erkenschwick'),
                ('RE', 'Datteln'),
                ('RE', 'Castrop-Rauxel'),
                ('RE', 'Waltrop'),
                ('RE', 'Haltern am See'),
                ('HER', 'Herne')],
     'spalte': 'Gebiet',
     'stelle': 'das Straßenverkehrsamt des Kreises Recklinghausen'},
    {'slug': 'stuttgart',
     'name': 'Stuttgart',
     'bewohner': 'Stuttgarter',
     'von_bis': 'Von Zuffenhausen bis Vaihingen, von Weilimdorf bis Hedelfingen',
     'fakt_bezirke': 'Abholung in allen 23 Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 70372 Bad Cannstatt',
     'marke_beispiel': ('Mercedes', 'A-Klasse'),
     'eng_orte': 'in der Tiefgarage in Stuttgart-Mitte, im Hinterhof in Bad Cannstatt, an den steilen Straßen im Stuttgarter Westen',
     'bezirke_titel': 'Alle 23 Stuttgarter Stadtbezirke',
     'bezirke': [('Innenstadt', 'Mitte, Nord, Ost, Süd, West'),
                 ('Am Neckar', 'Bad Cannstatt, Münster, Mühlhausen, Untertürkheim, Obertürkheim, Wangen, Hedelfingen'),
                 ('Norden', 'Feuerbach, Zuffenhausen, Stammheim, Weilimdorf, Botnang'),
                 ('Filder', 'Vaihingen, Möhringen, Degerloch, Sillenbuch, Birkach, Plieningen')],
     'umland': [('ES', 'Esslingen'),
                ('ES', 'Filderstadt'),
                ('LB', 'Ludwigsburg'),
                ('BB', 'Böblingen'),
                ('BB', 'Sindelfingen'),
                ('BB', 'Leonberg'),
                ('WN', 'Fellbach'),
                ('WN', 'Waiblingen')],
     'spalte': 'Gebiet'},
    {'slug': 'mannheim',
     'name': 'Mannheim',
     'bewohner': 'Mannheimer',
     'von_bis': 'Von Sandhofen bis Rheinau, von der Neckarstadt bis Seckenheim',
     'fakt_bezirke': 'Abholung in allen 17 Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 68199 Neckarau',
     'marke_beispiel': ('Opel', 'Corsa'),
     'eng_orte': 'in der Tiefgarage in den Quadraten, im Hinterhof in der Neckarstadt, in der zugeparkten Straße im Jungbusch',
     'bezirke_titel': 'Ganz Mannheim, alle 17 Stadtbezirke',
     'bezirke': [('Innenstadt', 'Quadrate, Jungbusch, Schwetzingerstadt, Oststadt, Lindenhof'),
                 ('Neckarstadt', 'Neckarstadt-West, Neckarstadt-Ost, Wohlgelegen'),
                 ('Norden', 'Sandhofen, Schönau, Waldhof, Käfertal, Vogelstang'),
                 ('Osten', 'Feudenheim, Wallstadt, Neuostheim, Neuhermsheim, Seckenheim, Friedrichsfeld'),
                 ('Süden', 'Neckarau, Rheinau')],
     'umland': [('LU', 'Ludwigshafen'),
                ('HD', 'Heidelberg'),
                ('HD', 'Weinheim'),
                ('HD', 'Schwetzingen'),
                ('HD', 'Ladenburg'),
                ('HP', 'Viernheim'),
                ('HP', 'Lampertheim'),
                ('FT', 'Frankenthal')],
     'spalte': 'Gebiet'},
    {'slug': 'karlsruhe',
     'name': 'Karlsruhe',
     'bewohner': 'Karlsruher',
     'von_bis': 'Von Neureut bis Rüppurr, von Knielingen bis Durlach',
     'fakt_bezirke': 'Abholung in allen 27 Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 76227 Durlach',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in der Südstadt, in der zugeparkten Straße in der Weststadt',
     'bezirke_titel': 'Alle 27 Karlsruher Stadtteile',
     'bezirke': [('Innenstadt', 'Innenstadt-Ost, Innenstadt-West, Südstadt, Südweststadt, Weststadt, Oststadt, Nordstadt'),
                 ('Westen', 'Mühlburg, Daxlanden, Knielingen, Grünwinkel, Nordweststadt, Neureut'),
                 ('Süden', 'Beiertheim-Bulach, Weiherfeld-Dammerstock, Rüppurr, Oberreut'),
                 ('Osten', 'Waldstadt, Rintheim, Hagsfeld, Durlach, Grötzingen'),
                 ('Bergdörfer', 'Stupferich, Hohenwettersbach, Wolfartsweier, Grünwettersbach, Palmbach')],
     'umland': [('KA', 'Ettlingen'),
                ('KA', 'Bruchsal'),
                ('KA', 'Rheinstetten'),
                ('KA', 'Stutensee'),
                ('KA', 'Bretten'),
                ('KA', 'Pfinztal'),
                ('KA', 'Eggenstein-Leopoldshafen'),
                ('GER', 'Wörth am Rhein')],
     'spalte': 'Gebiet'},
    {'slug': 'freiburg-im-breisgau',
     'name': 'Freiburg',
     'bewohner': 'Freiburger',
     'von_bis': 'Von Zähringen bis St. Georgen, von Landwasser bis Littenweiler',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 79111 St. Georgen',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof im Stühlinger, in der engen Straße in der Wiehre',
     'bezirke_titel': 'Alle Freiburger Stadtteile',
     'bezirke': [('Mitte', 'Altstadt, Neuburg, Oberau, Wiehre'),
                 ('Norden', 'Herdern, Zähringen, Brühl, Hochdorf'),
                 ('Westen', 'Stühlinger, Mooswald, Betzenhausen, Landwasser, Lehen, Rieselfeld, Weingarten'),
                 ('Süden', 'Haslach, St. Georgen, Vauban, Günterstal'),
                 ('Osten', 'Waldsee, Littenweiler, Ebnet, Kappel'),
                 ('Tuniberg', 'Opfingen, Tiengen, Munzingen, Waltershofen')],
     'umland': [('EM', 'Emmendingen'),
                ('EM', 'Waldkirch'),
                ('EM', 'Denzlingen'),
                ('FR', 'Gundelfingen'),
                ('FR', 'Kirchzarten'),
                ('FR', 'Bad Krozingen'),
                ('FR', 'Breisach'),
                ('FR', 'Müllheim')],
     'spalte': 'Gebiet',
     'in': 'in Freiburg im Breisgau'},
    {'slug': 'heidelberg',
     'name': 'Heidelberg',
     'bewohner': 'Heidelberger',
     'von_bis': 'Von Handschuhsheim bis Emmertsgrund, von Wieblingen bis Ziegelhausen',
     'fakt_bezirke': 'Abholung in allen 15 Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 69126 Rohrbach',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in Bergheim, in der engen Gasse in der Altstadt, am Hang in Ziegelhausen',
     'bezirke_titel': 'Alle 15 Heidelberger Stadtteile',
     'bezirke': [('Mitte', 'Altstadt, Bergheim, Weststadt, Südstadt, Bahnstadt'),
                 ('Norden', 'Neuenheim, Handschuhsheim'),
                 ('Westen', 'Wieblingen, Pfaffengrund, Kirchheim'),
                 ('Süden', 'Rohrbach, Boxberg, Emmertsgrund'),
                 ('Osten', 'Schlierbach, Ziegelhausen')],
     'umland': [('HD', 'Eppelheim'),
                ('HD', 'Leimen'),
                ('HD', 'Dossenheim'),
                ('HD', 'Sandhausen'),
                ('HD', 'Schwetzingen'),
                ('HD', 'Wiesloch'),
                ('HD', 'Walldorf'),
                ('HD', 'Neckargemünd')],
     'spalte': 'Gebiet'},
    {'slug': 'ludwigshafen-am-rhein',
     'name': 'Ludwigshafen',
     'bewohner': 'Ludwigshafener',
     'von_bis': 'Von Oppau bis Rheingönheim, von Ruchheim bis in den Hemshof',
     'fakt_bezirke': 'Abholung in allen zehn Ortsbezirken, kostenlos',
     'ort_beispiel': 'z. B. 67071 Oggersheim',
     'marke_beispiel': ('Opel', 'Astra'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof im Hemshof, in der schmalen Straße in Friesenheim',
     'bezirke_titel': 'Alle zehn Ludwigshafener Ortsbezirke',
     'bezirke': [('Nördliche Innenstadt', 'Nord/Hemshof, West'),
                 ('Südliche Innenstadt', 'Mitte, Süd'),
                 ('Friesenheim', 'Friesenheim'),
                 ('Oppau', 'Oppau, Edigheim, Pfingstweide'),
                 ('Gartenstadt', 'Gartenstadt'),
                 ('Mundenheim', 'Mundenheim'),
                 ('Oggersheim', 'Oggersheim'),
                 ('Rheingönheim', 'Rheingönheim'),
                 ('Maudach', 'Maudach'),
                 ('Ruchheim', 'Ruchheim')],
     'umland': [('MA', 'Mannheim'),
                ('FT', 'Frankenthal'),
                ('SP', 'Speyer'),
                ('RP', 'Schifferstadt'),
                ('RP', 'Mutterstadt'),
                ('RP', 'Limburgerhof'),
                ('NW', 'Neustadt an der Weinstraße'),
                ('WO', 'Worms')],
     'spalte': 'Ortsbezirk',
     'in': 'in Ludwigshafen am Rhein'},
    {'slug': 'saarbruecken',
     'name': 'Saarbrücken',
     'bewohner': 'Saarbrücker',
     'von_bis': 'Von Burbach bis Ensheim, von Dudweiler bis St. Arnual',
     'fakt_bezirke': 'Abholung in allen vier Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 66125 Dudweiler',
     'marke_beispiel': ('Peugeot', '206'),
     'eng_orte': 'in der Tiefgarage in St. Johann, im Hinterhof in Malstatt, an den steilen Straßen in Alt-Saarbrücken',
     'bezirke_titel': 'Alle vier Saarbrücker Stadtbezirke',
     'bezirke': [('Mitte', 'Alt-Saarbrücken, St. Johann, Malstatt, Eschberg, St. Arnual'),
                 ('West', 'Burbach, Gersweiler, Klarenthal, Altenkessel'),
                 ('Dudweiler', 'Dudweiler, Jägersfreude, Herrensohr, Scheidt'),
                 ('Halberg', 'Brebach-Fechingen, Güdingen, Bübingen, Bischmisheim, Ensheim, Eschringen, Schafbrücke')],
     'umland': [('VK', 'Völklingen'),
                ('IGB', 'St. Ingbert'),
                ('SB', 'Sulzbach'),
                ('SB', 'Püttlingen'),
                ('SB', 'Riegelsberg'),
                ('SB', 'Quierschied'),
                ('SB', 'Heusweiler'),
                ('SB', 'Kleinblittersdorf')],
     'stelle': 'die Kfz-Zulassungsstelle in Saarbrücken'},
    {'slug': 'kaiserslautern',
     'name': 'Kaiserslautern',
     'bewohner': 'Kaiserslauterer',
     'von_bis': 'Von Erfenbach bis Mölschbach, von Einsiedlerhof bis ins Grübentälchen',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 67661 Hohenecken',
     'marke_beispiel': ('Ford', 'Focus'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof am Kaiserberg, an den steilen Straßen am Betzenberg',
     'bezirke_titel': 'Alle Kaiserslauterer Stadtteile',
     'bezirke': [('Kernstadt', 'Innenstadt, Kaiserberg, Grübentälchen, Betzenberg, Lämmchesberg, Bännjerrück'),
                 ('Westen', 'Einsiedlerhof, Vogelweh, Erzhütten/Wiesenthalerhof'),
                 ('Norden', 'Morlautern, Erlenbach, Erfenbach, Siegelbach'),
                 ('Süden', 'Hohenecken, Dansenberg, Mölschbach')],
     'umland': [('KL', 'Landstuhl'),
                ('KL', 'Ramstein-Miesenbach'),
                ('KL', 'Enkenbach-Alsenborn'),
                ('KL', 'Otterberg'),
                ('KL', 'Weilerbach'),
                ('KL', 'Hochspeyer'),
                ('KL', 'Queidersbach'),
                ('KIB', 'Rockenhausen')],
     'spalte': 'Gebiet'},
    {'slug': 'ulm',
     'name': 'Ulm',
     'bewohner': 'Ulmer',
     'von_bis': 'Von Jungingen bis Wiblingen, von Söflingen bis Böfingen',
     'fakt_bezirke': 'Abholung in allen 18 Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 89079 Wiblingen',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in der Stadtmitte, im Hinterhof in der Weststadt, in der engen Gasse im Fischerviertel',
     'bezirke_titel': 'Alle 18 Ulmer Stadtteile',
     'bezirke': [('Mitte', 'Mitte, Weststadt, Oststadt'),
                 ('Norden', 'Eselsberg, Böfingen, Jungingen, Lehr, Mähringen'),
                 ('Westen', 'Söflingen, Grimmelfingen, Ermingen, Eggingen, Einsingen'),
                 ('Süden', 'Wiblingen, Donautal, Gögglingen, Donaustetten, Unterweiler')],
     'umland': [('NU', 'Neu-Ulm'),
                ('NU', 'Senden'),
                ('UL', 'Blaustein'),
                ('UL', 'Erbach'),
                ('UL', 'Langenau'),
                ('UL', 'Dornstadt'),
                ('UL', 'Ehingen'),
                ('BC', 'Laupheim')],
     'spalte': 'Gebiet'},
    {'slug': 'muenchen',
     'name': 'München',
     'bewohner': 'Münchner',
     'von_bis': 'Von Feldmoching bis Solln, von Pasing bis Trudering',
     'fakt_bezirke': 'Abholung in allen 25 Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 81241 Pasing',
     'marke_beispiel': ('BMW', '3er'),
     'eng_orte': 'in der Tiefgarage in Schwabing, im Hinterhof in Haidhausen, in der zugeparkten Straße in Sendling',
     'bezirke_titel': 'Alle 25 Münchner Stadtbezirke',
     'bezirke': [('Innenstadt', 'Altstadt-Lehel, Ludwigsvorstadt-Isarvorstadt, Maxvorstadt, Schwabing-West, Au-Haidhausen'),
                 ('Norden', 'Schwabing-Freimann, Milbertshofen-Am Hart, Feldmoching-Hasenbergl, Moosach'),
                 ('Westen', 'Neuhausen-Nymphenburg, Schwanthalerhöhe, Laim, Pasing-Obermenzing, Aubing-Lochhausen-Langwied, Allach-Untermenzing'),
                 ('Süden',
                  'Sendling, Sendling-Westpark, Hadern, Thalkirchen-Obersendling-Forstenried-Fürstenried-Solln, Untergiesing-Harlaching, Obergiesing-Fasangarten'),
                 ('Osten', 'Bogenhausen, Berg am Laim, Trudering-Riem, Ramersdorf-Perlach')],
     'umland': [('DAH', 'Dachau'),
                ('FS', 'Freising'),
                ('FFB', 'Germering'),
                ('FFB', 'Fürstenfeldbruck'),
                ('M', 'Unterschleißheim'),
                ('M', 'Garching'),
                ('M', 'Ottobrunn'),
                ('ED', 'Erding')],
     'spalte': 'Gebiet',
     'stelle': 'die Kfz-Zulassungsbehörde der Landeshauptstadt München'},
    {'slug': 'nuernberg',
     'name': 'Nürnberg',
     'bewohner': 'Nürnberger',
     'von_bis': 'Von Großgründlach bis Kornburg, von Großreuth bis Laufamholz',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 90471 Langwasser',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof in Gostenhof, in der zugeparkten Straße in der Südstadt',
     'bezirke_titel': 'Alle Nürnberger Stadtteile',
     'bezirke': [('Altstadt', 'St. Lorenz, St. Sebald'),
                 ('Südstadt', 'Steinbühl, Gibitzenhof, Galgenhof, Hasenbuck'),
                 ('Westen', 'Gostenhof, St. Leonhard, Schweinau, Eberhardshof, Großreuth'),
                 ('Norden', 'St. Johannis, Thon, Ziegelstein, Buchenbühl, Großgründlach'),
                 ('Osten', 'Wöhrd, Mögeldorf, Zerzabelshof, Erlenstegen, Laufamholz'),
                 ('Süden', 'Langwasser, Eibach, Katzwang, Kornburg, Worzeldorf, Fischbach')],
     'umland': [('FÜ', 'Fürth'),
                ('FÜ', 'Stein'),
                ('FÜ', 'Zirndorf'),
                ('FÜ', 'Oberasbach'),
                ('ER', 'Erlangen'),
                ('SC', 'Schwabach'),
                ('LAU', 'Lauf an der Pegnitz'),
                ('LAU', 'Feucht')],
     'spalte': 'Gebiet'},
    {'slug': 'augsburg',
     'name': 'Augsburg',
     'bewohner': 'Augsburger',
     'von_bis': 'Von der Hammerschmiede bis Haunstetten, von Kriegshaber bis Hochzoll',
     'fakt_bezirke': 'Abholung in allen 17 Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 86179 Haunstetten',
     'marke_beispiel': ('Opel', 'Astra'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in Oberhausen, in der engen Gasse im Lechviertel',
     'bezirke_titel': 'Ganz Augsburg, alle 17 Stadtteile',
     'bezirke': [('Mitte', 'Innenstadt, Antonsviertel, Hochfeld, Spickel-Herrenbach, Universitätsviertel'),
                 ('Norden', 'Oberhausen, Bärenkeller, Firnhaberau, Hammerschmiede'),
                 ('Westen', 'Kriegshaber, Pfersee'),
                 ('Osten', 'Lechhausen, Hochzoll'),
                 ('Süden', 'Göggingen, Haunstetten-Siebenbrunn, Inningen, Bergheim')],
     'umland': [('AIC', 'Friedberg'),
                ('AIC', 'Mering'),
                ('AIC', 'Aichach'),
                ('A', 'Königsbrunn'),
                ('A', 'Neusäß'),
                ('A', 'Gersthofen'),
                ('A', 'Stadtbergen'),
                ('A', 'Bobingen')],
     'spalte': 'Gebiet'},
    {'slug': 'regensburg',
     'name': 'Regensburg',
     'bewohner': 'Regensburger',
     'von_bis': 'Von Sallern bis Burgweinting, von Prüfening bis Schwabelweis',
     'fakt_bezirke': 'Abholung in allen 18 Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 93055 Burgweinting',
     'marke_beispiel': ('Audi', 'A3'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, in der engen Gasse in der Altstadt, im Hinterhof im Kasernenviertel',
     'bezirke_titel': 'Ganz Regensburg, alle 18 Stadtbezirke',
     'bezirke': [('Mitte', 'Innenstadt, Stadtamhof, Ostenviertel, Westenviertel, Galgenberg, Kasernenviertel'),
                 ('Norden', 'Steinweg-Pfaffenstein, Reinhausen, Weichs, Sallern-Gallingkofen, Konradsiedlung-Wutzlhofen'),
                 ('Osten', 'Schwabelweis, Brandlberg-Keilberg, Burgweinting-Harting'),
                 ('Süden und Westen',
                  'Kumpfmühl-Ziegetsdorf-Neuprüll, Oberisling-Leoprechting-Graß, Großprüfening-Dechbetten-Königswiesen, Ober- und Niederwinzer-Kager')],
     'umland': [('R', 'Neutraubling'),
                ('R', 'Lappersdorf'),
                ('R', 'Pentling'),
                ('R', 'Regenstauf'),
                ('R', 'Obertraubling'),
                ('R', 'Sinzing'),
                ('R', 'Tegernheim'),
                ('KEH', 'Kelheim')],
     'spalte': 'Gebiet'},
    {'slug': 'bremen',
     'name': 'Bremen',
     'bewohner': 'Bremer',
     'von_bis': 'Von Blumenthal bis Hemelingen, von Huchting bis Borgfeld',
     'fakt_bezirke': 'Abholung in allen fünf Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 28757 Vegesack',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, in der schmalen Straße im Viertel, im Hinterhof in Walle',
     'bezirke_titel': 'Alle fünf Bremer Stadtbezirke',
     'bezirke': [('Mitte', 'Mitte, Häfen'),
                 ('Süd', 'Neustadt, Obervieland, Huchting, Woltmershausen, Seehausen, Strom'),
                 ('Ost', 'Östliche Vorstadt, Schwachhausen, Vahr, Horn-Lehe, Borgfeld, Oberneuland, Osterholz, Hemelingen'),
                 ('West', 'Findorff, Walle, Gröpelingen, Blockland'),
                 ('Nord', 'Burglesum, Vegesack, Blumenthal')],
     'umland': [('DEL', 'Delmenhorst'),
                ('VER', 'Achim'),
                ('VER', 'Oyten'),
                ('DH', 'Stuhr'),
                ('DH', 'Weyhe'),
                ('DH', 'Syke'),
                ('OHZ', 'Lilienthal'),
                ('OHZ', 'Osterholz-Scharmbeck')],
     'stelle': 'die Kfz-Zulassungsstelle in Bremen'},
    {'slug': 'hannover',
     'name': 'Hannover',
     'bewohner': 'Hannoveraner',
     'von_bis': 'Von Stöcken bis Wülfel, von Ahlem bis Misburg',
     'fakt_bezirke': 'Abholung in allen 13 Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 30449 Linden',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der List, im Hinterhof in Linden, in der zugeparkten Straße in der Südstadt',
     'bezirke_titel': 'Alle 13 Stadtbezirke von Hannover',
     'bezirke': [('Mitte', 'Mitte, Calenberger Neustadt, Oststadt, Zoo'),
                 ('Vahrenwald-List', 'Vahrenwald, List'),
                 ('Bothfeld-Vahrenheide', 'Bothfeld, Vahrenheide, Sahlkamp, Lahe'),
                 ('Buchholz-Kleefeld', 'Groß-Buchholz, Kleefeld, Heideviertel'),
                 ('Misburg-Anderten', 'Misburg, Anderten'),
                 ('Kirchrode-Bemerode-Wülferode', 'Kirchrode, Bemerode, Wülferode'),
                 ('Südstadt-Bult', 'Südstadt, Bult'),
                 ('Döhren-Wülfel', 'Döhren, Wülfel, Mittelfeld, Waldhausen'),
                 ('Ricklingen', 'Ricklingen, Oberricklingen, Mühlenberg, Wettbergen'),
                 ('Linden-Limmer', 'Linden-Nord, Linden-Mitte, Linden-Süd, Limmer'),
                 ('Ahlem-Badenstedt-Davenstedt', 'Ahlem, Badenstedt, Davenstedt'),
                 ('Herrenhausen-Stöcken', 'Herrenhausen, Stöcken, Ledeburg, Marienwerder'),
                 ('Nord', 'Nordstadt, Hainholz, Vinnhorst')],
     'umland': [('H', 'Langenhagen'),
                ('H', 'Garbsen'),
                ('H', 'Laatzen'),
                ('H', 'Lehrte'),
                ('H', 'Seelze'),
                ('H', 'Hemmingen'),
                ('H', 'Burgdorf'),
                ('H', 'Isernhagen')],
     'umland_titel': 'Auch im Umland von Hannover',
     'faq_titel': 'Was uns Kunden aus Hannover oft fragen'},
    {'slug': 'braunschweig',
     'name': 'Braunschweig',
     'bewohner': 'Braunschweiger',
     'von_bis': 'Von Wenden bis Stöckheim, von Lehndorf bis Volkmarode',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 38120 Weststadt',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof im Östlichen Ringgebiet, in der zugeparkten Straße im Westlichen Ringgebiet',
     'bezirke_titel': 'Alle Braunschweiger Stadtteile',
     'bezirke': [('Innenstadt', 'Innenstadt, Östliches Ringgebiet, Westliches Ringgebiet, Nordstadt, Viewegsgarten-Bebelhof'),
                 ('Norden', 'Wenden, Thune, Bienrode, Waggum, Veltenhof, Querum'),
                 ('Westen', 'Lehndorf, Weststadt, Broitzem, Timmerlah, Watenbüttel'),
                 ('Süden', 'Heidberg, Melverode, Stöckheim, Rüningen, Südstadt'),
                 ('Osten', 'Gliesmarode, Riddagshausen, Volkmarode, Rautheim')],
     'umland': [('WF', 'Wolfenbüttel'),
                ('WF', 'Cremlingen'),
                ('SZ', 'Salzgitter'),
                ('PE', 'Peine'),
                ('PE', 'Vechelde'),
                ('GF', 'Gifhorn'),
                ('WOB', 'Wolfsburg'),
                ('HE', 'Lehre')],
     'spalte': 'Gebiet'},
    {'slug': 'kiel',
     'name': 'Kiel',
     'bewohner': 'Kieler',
     'von_bis': 'Von Schilksee bis Elmschenhagen, von Mettenhof bis Dietrichsdorf',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 24143 Gaarden',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in Gaarden, in der zugeparkten Straße am Blücherplatz',
     'bezirke_titel': 'Alle Kieler Stadtteile',
     'bezirke': [('Innenstadt', 'Altstadt, Vorstadt, Exerzierplatz, Damperhof, Brunswik, Südfriedhof'),
                 ('Westufer', 'Düsternbrook, Blücherplatz, Wik, Ravensberg, Schreventeich, Suchsdorf'),
                 ('Kiel-Nord', 'Holtenau, Pries, Friedrichsort, Schilksee'),
                 ('Westen und Süden', 'Hassee, Hasseldieksdamm, Russee, Mettenhof, Meimersdorf, Wellsee'),
                 ('Ostufer', 'Gaarden, Ellerbek, Wellingdorf, Neumühlen-Dietrichsdorf, Elmschenhagen')],
     'umland': [('RD', 'Kronshagen'),
                ('RD', 'Altenholz'),
                ('RD', 'Flintbek'),
                ('RD', 'Molfsee'),
                ('PLÖ', 'Schwentinental'),
                ('PLÖ', 'Preetz'),
                ('PLÖ', 'Heikendorf'),
                ('PLÖ', 'Laboe')],
     'spalte': 'Gebiet'},
    {'slug': 'luebeck',
     'name': 'Lübeck',
     'bewohner': 'Lübecker',
     'von_bis': 'Von Travemünde bis Moisling, von Buntekuh bis Schlutup',
     'fakt_bezirke': 'Abholung in allen zehn Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 23570 Travemünde',
     'marke_beispiel': ('Opel', 'Corsa'),
     'eng_orte': 'in der engen Gasse auf der Altstadtinsel, im Hinterhof in St. Lorenz, in der Tiefgarage in St. Jürgen',
     'bezirke_titel': 'Alle zehn Lübecker Stadtteile',
     'bezirke': [('Innenstadt', 'Altstadtinsel'),
                 ('St. Jürgen', 'Hüxtertor, Strecknitz, Blankensee, Wulfsdorf'),
                 ('Moisling', 'Moisling, Niendorf'),
                 ('Buntekuh', 'Buntekuh'),
                 ('St. Lorenz Süd', 'St. Lorenz Süd'),
                 ('St. Lorenz Nord', 'Holstentor-Nord, Falkenfeld, Vorwerk, Dornbreite'),
                 ('St. Gertrud', 'Burgtor, Marli, Eichholz, Karlshof, Israelsdorf'),
                 ('Schlutup', 'Schlutup'),
                 ('Kücknitz', 'Kücknitz, Dänischburg, Siems, Herrenwyk'),
                 ('Travemünde', 'Travemünde, Priwall, Ivendorf, Brodten')],
     'umland': [('OH', 'Bad Schwartau'),
                ('OH', 'Stockelsdorf'),
                ('OH', 'Ratekau'),
                ('OH', 'Timmendorfer Strand'),
                ('RZ', 'Groß Grönau'),
                ('RZ', 'Ratzeburg'),
                ('OD', 'Reinfeld'),
                ('OD', 'Bad Oldesloe')],
     'spalte': 'Stadtteil'},
    {'slug': 'oldenburg',
     'name': 'Oldenburg',
     'bewohner': 'Oldenburger',
     'von_bis': 'Von Ofenerdiek bis Kreyenbrück, von Eversten bis Ohmstede',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 26133 Kreyenbrück',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof im Haarentorviertel, in der schmalen Straße in Osternburg',
     'bezirke_titel': 'Alle Oldenburger Stadtteile',
     'bezirke': [('Mitte', 'Innenstadt, Haarentor, Dobben, Ziegelhof'),
                 ('Norden', 'Bürgerfelde, Dietrichsfeld, Alexandersfeld, Ofenerdiek, Nadorst, Etzhorn, Ohmstede, Donnerschwee'),
                 ('Westen', 'Eversten, Bloherfelde, Wechloy'),
                 ('Süden und Osten', 'Osternburg, Drielake, Kreyenbrück, Bümmerstede, Krusenbusch, Tweelbäke, Neuenwege')],
     'umland': [('WST', 'Bad Zwischenahn'),
                ('WST', 'Rastede'),
                ('WST', 'Edewecht'),
                ('WST', 'Wiefelstede'),
                ('OL', 'Hatten'),
                ('OL', 'Wardenburg'),
                ('OL', 'Hude'),
                ('DEL', 'Delmenhorst')],
     'spalte': 'Gebiet'},
    {'slug': 'osnabrueck',
     'name': 'Osnabrück',
     'bewohner': 'Osnabrücker',
     'von_bis': 'Von Pye bis Voxtrup, von Hellern bis Schinkel',
     'fakt_bezirke': 'Abholung in allen 23 Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 49084 Schinkel',
     'marke_beispiel': ('Opel', 'Astra'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof in der Wüste, in der zugeparkten Straße am Westerberg',
     'bezirke_titel': 'Alle 23 Osnabrücker Stadtteile',
     'bezirke': [('Mitte', 'Innenstadt, Weststadt, Westerberg, Wüste, Kalkhügel'),
                 ('Norden', 'Eversburg, Hafen, Haste, Dodesheide, Sonnenhügel, Pye'),
                 ('Osten', 'Schinkel, Schinkel-Ost, Widukindland, Gartlage, Fledder, Lüstringen, Gretesch, Voxtrup'),
                 ('Süden und Westen', 'Schölerberg, Nahne, Sutthausen, Hellern, Atter')],
     'umland': [('OS', 'Georgsmarienhütte'),
                ('OS', 'Wallenhorst'),
                ('OS', 'Belm'),
                ('OS', 'Bissendorf'),
                ('OS', 'Hasbergen'),
                ('OS', 'Bramsche'),
                ('ST', 'Lotte'),
                ('ST', 'Ibbenbüren')],
     'spalte': 'Gebiet'},
    {'slug': 'rostock',
     'name': 'Rostock',
     'bewohner': 'Rostocker',
     'von_bis': 'Von Warnemünde bis Brinckmansdorf, von Lichtenhagen bis Toitenwinkel',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 18119 Warnemünde',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in der Stadtmitte, im Hinterhof in der Kröpeliner-Tor-Vorstadt, in der engen Straße in Warnemünde',
     'bezirke_titel': 'Alle Rostocker Stadtteile',
     'bezirke': [('Innenstadt', 'Stadtmitte, Kröpeliner-Tor-Vorstadt, Hansaviertel, Südstadt, Biestow'),
                 ('Nordwesten', 'Reutershagen, Evershagen, Lütten Klein, Groß Klein, Schmarl, Lichtenhagen'),
                 ('An der Küste', 'Warnemünde, Diedrichshagen, Markgrafenheide, Hohe Düne'),
                 ('Nordosten und Osten', 'Dierkow, Toitenwinkel, Gehlsdorf, Brinckmansdorf')],
     'umland': [('LRO', 'Bad Doberan'),
                ('LRO', 'Kritzmow'),
                ('LRO', 'Bentwisch'),
                ('LRO', 'Roggentin'),
                ('LRO', 'Sanitz'),
                ('LRO', 'Graal-Müritz'),
                ('LRO', 'Kühlungsborn'),
                ('LRO', 'Güstrow')],
     'spalte': 'Gebiet'},
    {'slug': 'berlin',
     'name': 'Berlin',
     'bewohner': 'Berliner',
     'von_bis': 'Von Spandau bis Köpenick, von Reinickendorf bis Neukölln',
     'fakt_bezirke': 'Abholung in allen zwölf Bezirken, kostenlos',
     'ort_beispiel': 'z. B. 12043 Neukölln',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in Mitte, im Hinterhof in Kreuzberg, in der zugeparkten Straße in Prenzlauer Berg',
     'bezirke_titel': 'Alle zwölf Berliner Bezirke',
     'bezirke': [('Mitte', 'Mitte, Tiergarten, Moabit, Wedding, Gesundbrunnen'),
                 ('Friedrichshain-Kreuzberg', 'Friedrichshain, Kreuzberg'),
                 ('Pankow', 'Prenzlauer Berg, Weißensee, Pankow, Französisch Buchholz, Buch'),
                 ('Charlottenburg-Wilmersdorf', 'Charlottenburg, Wilmersdorf, Westend, Schmargendorf, Grunewald'),
                 ('Spandau', 'Spandau, Staaken, Siemensstadt, Haselhorst, Gatow, Kladow'),
                 ('Steglitz-Zehlendorf', 'Steglitz, Lichterfelde, Lankwitz, Zehlendorf, Dahlem, Wannsee'),
                 ('Tempelhof-Schöneberg', 'Schöneberg, Friedenau, Tempelhof, Mariendorf, Marienfelde, Lichtenrade'),
                 ('Neukölln', 'Neukölln, Britz, Buckow, Rudow, Gropiusstadt'),
                 ('Treptow-Köpenick', 'Alt-Treptow, Adlershof, Köpenick, Friedrichshagen, Grünau, Müggelheim'),
                 ('Marzahn-Hellersdorf', 'Marzahn, Biesdorf, Kaulsdorf, Mahlsdorf, Hellersdorf'),
                 ('Lichtenberg', 'Lichtenberg, Friedrichsfelde, Karlshorst, Hohenschönhausen'),
                 ('Reinickendorf', 'Reinickendorf, Tegel, Wittenau, Hermsdorf, Frohnau, Heiligensee')],
     'umland': [('P', 'Potsdam'),
                ('PM', 'Teltow'),
                ('HVL', 'Falkensee'),
                ('OHV', 'Oranienburg'),
                ('OHV', 'Hennigsdorf'),
                ('BAR', 'Bernau'),
                ('LDS', 'Königs Wusterhausen'),
                ('MOL', 'Strausberg')],
     'stelle': 'das Landesamt für Bürger- und Ordnungsangelegenheiten (LABO)'},
    {'slug': 'leipzig',
     'name': 'Leipzig',
     'bewohner': 'Leipziger',
     'von_bis': 'Von Wiederitzsch bis Liebertwolkwitz, von Grünau bis Paunsdorf',
     'fakt_bezirke': 'Abholung in allen zehn Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 04277 Connewitz',
     'marke_beispiel': ('Skoda', 'Fabia'),
     'eng_orte': 'in der Tiefgarage im Zentrum, im Hinterhof in Plagwitz, in der zugeparkten Straße in der Südvorstadt',
     'bezirke_titel': 'Alle zehn Leipziger Stadtbezirke',
     'bezirke': [('Mitte', 'Zentrum, Zentrum-Süd, Zentrum-Nord, Zentrum-West'),
                 ('Nordost', 'Schönefeld, Mockau, Thekla'),
                 ('Ost', 'Volkmarsdorf, Anger-Crottendorf, Sellerhausen, Paunsdorf, Engelsdorf'),
                 ('Südost', 'Reudnitz, Stötteritz, Probstheida, Holzhausen, Liebertwolkwitz'),
                 ('Süd', 'Südvorstadt, Connewitz, Lößnig, Marienbrunn'),
                 ('Südwest', 'Plagwitz, Schleußig, Kleinzschocher, Großzschocher'),
                 ('West', 'Grünau, Lausen, Miltitz'),
                 ('Alt-West', 'Lindenau, Leutzsch, Böhlitz-Ehrenberg'),
                 ('Nordwest', 'Möckern, Wahren, Lindenthal'),
                 ('Nord', 'Gohlis, Eutritzsch, Wiederitzsch')],
     'umland': [('L', 'Markkleeberg'),
                ('L', 'Markranstädt'),
                ('L', 'Borna'),
                ('L', 'Wurzen'),
                ('L', 'Grimma'),
                ('TDO', 'Taucha'),
                ('TDO', 'Schkeuditz'),
                ('TDO', 'Delitzsch')]},
    {'slug': 'dresden',
     'name': 'Dresden',
     'bewohner': 'Dresdner',
     'von_bis': 'Von Klotzsche bis Prohlis, von Cotta bis Loschwitz',
     'fakt_bezirke': 'Abholung in allen zehn Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 01277 Striesen',
     'marke_beispiel': ('Skoda', 'Octavia'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof in der Äußeren Neustadt, an den steilen Straßen in Loschwitz',
     'bezirke_titel': 'Alle zehn Dresdner Stadtbezirke',
     'bezirke': [('Altstadt', 'Innere Altstadt, Johannstadt, Friedrichstadt, Seevorstadt'),
                 ('Neustadt', 'Äußere Neustadt, Innere Neustadt, Leipziger Vorstadt, Albertstadt'),
                 ('Pieschen', 'Pieschen, Mickten, Trachau, Kaditz'),
                 ('Klotzsche', 'Klotzsche, Hellerau, Wilschdorf'),
                 ('Loschwitz', 'Loschwitz, Weißer Hirsch, Bühlau, Pillnitz'),
                 ('Blasewitz', 'Blasewitz, Striesen, Tolkewitz, Gruna'),
                 ('Leuben', 'Leuben, Laubegast, Kleinzschachwitz'),
                 ('Prohlis', 'Prohlis, Reick, Niedersedlitz, Lockwitz'),
                 ('Plauen', 'Plauen, Südvorstadt, Räcknitz, Coschütz'),
                 ('Cotta', 'Cotta, Löbtau, Gorbitz, Briesnitz')],
     'umland': [('MEI', 'Radebeul'),
                ('MEI', 'Coswig'),
                ('MEI', 'Meißen'),
                ('MEI', 'Moritzburg'),
                ('PIR', 'Freital'),
                ('PIR', 'Pirna'),
                ('PIR', 'Heidenau'),
                ('BZ', 'Radeberg')]},
    {'slug': 'chemnitz',
     'name': 'Chemnitz',
     'bewohner': 'Chemnitzer',
     'von_bis': 'Von Wittgensdorf bis Einsiedel, von Grüna bis Euba',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 09126 Bernsdorf',
     'marke_beispiel': ('Skoda', 'Fabia'),
     'eng_orte': 'in der Tiefgarage im Zentrum, im Hinterhof auf dem Kaßberg, in der zugeparkten Straße auf dem Sonnenberg',
     'bezirke_titel': 'Alle Chemnitzer Stadtteile',
     'bezirke': [('Mitte', 'Zentrum, Kaßberg, Sonnenberg, Schloßchemnitz, Bernsdorf, Lutherviertel'),
                 ('Süden', 'Kappel, Helbersdorf, Markersdorf, Hutholz, Altchemnitz, Harthau, Einsiedel'),
                 ('Osten', 'Gablenz, Yorckgebiet, Adelsberg, Euba'),
                 ('Norden', 'Hilbersdorf, Ebersdorf, Borna-Heinersdorf, Wittgensdorf, Röhrsdorf'),
                 ('Westen', 'Altendorf, Rabenstein, Siegmar, Reichenbrand, Schönau, Grüna')],
     'umland': [('Z', 'Limbach-Oberfrohna'),
                ('Z', 'Hohenstein-Ernstthal'),
                ('FG', 'Burgstädt'),
                ('FG', 'Frankenberg'),
                ('FG', 'Flöha'),
                ('ERZ', 'Zschopau'),
                ('ERZ', 'Stollberg'),
                ('ERZ', 'Burkhardtsdorf')],
     'spalte': 'Gebiet'},
    {'slug': 'halle-saale',
     'name': 'Halle (Saale)',
     'bewohner': 'Hallenser',
     'von_bis': 'Von Trotha bis Ammendorf, von Neustadt bis Büschdorf',
     'fakt_bezirke': 'Abholung in allen fünf Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 06126 Neustadt',
     'marke_beispiel': ('Skoda', 'Fabia'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof im Paulusviertel, in der zugeparkten Straße in Giebichenstein',
     'bezirke_titel': 'Alle fünf Stadtbezirke von Halle',
     'bezirke': [('Mitte', 'Altstadt, Südliche Innenstadt, Nördliche Innenstadt'),
                 ('Nord', 'Paulusviertel, Giebichenstein, Trotha, Frohe Zukunft, Seeben, Mötzlich'),
                 ('Ost', 'Freiimfelde, Diemitz, Büschdorf, Reideburg, Kanena, Dautzsch'),
                 ('Süd', 'Südstadt, Gesundbrunnen, Silberhöhe, Ammendorf, Wörmlitz, Radewell'),
                 ('West', 'Neustadt, Kröllwitz, Heide-Nord, Dölau, Nietleben, Lettin')],
     'umland': [('SK', 'Merseburg'),
                ('SK', 'Schkopau'),
                ('SK', 'Landsberg'),
                ('SK', 'Teutschenthal'),
                ('SK', 'Kabelsketal'),
                ('SK', 'Bad Lauchstädt'),
                ('SK', 'Leuna'),
                ('SK', 'Wettin-Löbejün')],
     'stelle': 'die Kfz-Zulassungsstelle der Stadt Halle (Saale)',
     'umland_titel': 'Auch im Umland von Halle',
     'faq_titel': 'Was Hallenser uns oft fragen'},
    {'slug': 'magdeburg',
     'name': 'Magdeburg',
     'bewohner': 'Magdeburger',
     'von_bis': 'Von Rothensee bis Westerhüsen, von Olvenstedt bis Cracau',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 39112 Sudenburg',
     'marke_beispiel': ('Skoda', 'Octavia'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof in Stadtfeld, in der zugeparkten Straße in Buckau',
     'bezirke_titel': 'Alle Magdeburger Stadtteile',
     'bezirke': [('Mitte', 'Altstadt, Werder, Alte Neustadt, Stadtfeld Ost, Stadtfeld West'),
                 ('Norden', 'Neue Neustadt, Neustädter See, Kannenstieg, Neustädter Feld, Rothensee'),
                 ('Westen', 'Olvenstedt, Nordwest, Diesdorf, Sudenburg, Ottersleben, Lemsdorf'),
                 ('Süden', 'Leipziger Straße, Reform, Hopfengarten, Buckau, Fermersleben, Salbke, Westerhüsen'),
                 ('Osten', 'Cracau, Brückfeld, Prester, Herrenkrug, Pechau')],
     'umland': [('SLK', 'Schönebeck'),
                ('BK', 'Barleben'),
                ('BK', 'Wolmirstedt'),
                ('BK', 'Haldensleben'),
                ('BK', 'Wanzleben-Börde'),
                ('JL', 'Burg'),
                ('JL', 'Gommern'),
                ('JL', 'Biederitz')],
     'spalte': 'Gebiet'},
    {'slug': 'erfurt',
     'name': 'Erfurt',
     'bewohner': 'Erfurter',
     'von_bis': 'Von Gispersleben bis Melchendorf, von Bindersleben bis Vieselbach',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 99099 Melchendorf',
     'marke_beispiel': ('Opel', 'Corsa'),
     'eng_orte': 'in der engen Gasse in der Altstadt, im Hinterhof in der Krämpfervorstadt, in der Tiefgarage in der Löbervorstadt',
     'bezirke_titel': 'Alle Erfurter Stadtteile',
     'bezirke': [('Innenstadt', 'Altstadt, Andreasvorstadt, Brühlervorstadt, Löbervorstadt, Daberstedt, Krämpfervorstadt, Johannesvorstadt'),
                 ('Norden', 'Ilversgehofen, Rieth, Berliner Platz, Moskauer Platz, Roter Berg, Gispersleben, Stotternheim'),
                 ('Südosten', 'Melchendorf, Herrenberg, Wiesenhügel, Windischholzhausen'),
                 ('Westen und Süden', 'Hochheim, Bischleben-Stedten, Marbach, Bindersleben'),
                 ('Osten', 'Kerspleben, Vieselbach, Linderbach')],
     'umland': [('WE', 'Weimar'),
                ('GTH', 'Gotha'),
                ('GTH', 'Nesse-Apfelstädt'),
                ('IK', 'Arnstadt'),
                ('IK', 'Ilmenau'),
                ('SÖM', 'Sömmerda'),
                ('UH', 'Bad Langensalza'),
                ('AP', 'Apolda')],
     'spalte': 'Gebiet'},
    {'slug': 'bielefeld',
     'name': 'Bielefeld',
     'bewohner': 'Bielefelder',
     'von_bis': 'Von Jöllenbeck bis Sennestadt, von Dornberg bis Stieghorst',
     'fakt_bezirke': 'Abholung in allen zehn Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 33647 Brackwede',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof im Bielefelder Westen, am Hang in Gadderbaum',
     'bezirke_titel': 'Alle zehn Bielefelder Stadtbezirke',
     'bezirke': [('Mitte', 'Altstadt, Innenstadt, Bielefelder Westen'),
                 ('Schildesche', 'Schildesche, Gellershagen, Sudbrack'),
                 ('Gadderbaum', 'Gadderbaum, Bethel'),
                 ('Brackwede', 'Brackwede, Quelle, Ummeln'),
                 ('Dornberg', 'Großdornberg, Babenhausen, Hoberge-Uerentrup'),
                 ('Jöllenbeck', 'Jöllenbeck, Theesen, Vilsendorf'),
                 ('Heepen', 'Heepen, Baumheide, Milse, Brake, Altenhagen, Oldentrup'),
                 ('Stieghorst', 'Stieghorst, Sieker, Hillegossen, Ubbedissen'),
                 ('Sennestadt', 'Sennestadt, Eckardtsheim, Dalbke'),
                 ('Senne', 'Senne, Windelsbleiche, Buschkamp')],
     'umland': [('GT', 'Gütersloh'),
                ('GT', 'Steinhagen'),
                ('GT', 'Halle (Westf.)'),
                ('GT', 'Schloß Holte-Stukenbrock'),
                ('HF', 'Herford'),
                ('LIP', 'Bad Salzuflen'),
                ('LIP', 'Oerlinghausen'),
                ('LIP', 'Leopoldshöhe')]},
    {'slug': 'muenster',
     'name': 'Münster',
     'bewohner': 'Münsteraner',
     'von_bis': 'Von Sprakel bis Amelsbüren, von Roxel bis Wolbeck',
     'fakt_bezirke': 'Abholung in allen sechs Stadtbezirken, kostenlos',
     'ort_beispiel': 'z. B. 48165 Hiltrup',
     'marke_beispiel': ('VW', 'Polo'),
     'eng_orte': 'in der Tiefgarage in der Altstadt, im Hinterhof im Kreuzviertel, in der zugeparkten Straße im Hansaviertel',
     'bezirke_titel': 'Alle sechs Münsteraner Stadtbezirke',
     'bezirke': [('Mitte', 'Altstadt, Kreuzviertel, Südviertel, Hansaviertel, Geistviertel, Mauritz'),
                 ('West', 'Gievenbeck, Sentrup, Mecklenbeck, Roxel, Albachten, Nienberge'),
                 ('Nord', 'Kinderhaus, Coerde, Sprakel'),
                 ('Ost', 'Handorf, Gelmer, Mauritz-Ost'),
                 ('Südost', 'Gremmendorf, Angelmodde, Wolbeck'),
                 ('Hiltrup', 'Hiltrup, Berg Fidel, Amelsbüren')],
     'umland': [('ST', 'Greven'),
                ('ST', 'Altenberge'),
                ('WAF', 'Telgte'),
                ('WAF', 'Everswinkel'),
                ('WAF', 'Drensteinfurt'),
                ('COE', 'Senden'),
                ('COE', 'Havixbeck'),
                ('COE', 'Nottuln')]},
    {'slug': 'paderborn',
     'name': 'Paderborn',
     'bewohner': 'Paderborner',
     'von_bis': 'Von Sennelager bis Dahl, von Elsen bis Neuenbeken',
     'fakt_bezirke': 'Abholung in allen Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 33104 Schloß Neuhaus',
     'marke_beispiel': ('Opel', 'Astra'),
     'eng_orte': 'in der Tiefgarage in der Innenstadt, im Hinterhof im Riemekeviertel, in der schmalen Straße in der Südstadt',
     'bezirke_titel': 'Alle Paderborner Stadtteile',
     'bezirke': [('Kernstadt', 'Innenstadt, Südstadt, Riemeke, Stadtheide, Lieth, Kaukenberg'),
                 ('Schloß Neuhaus', 'Schloß Neuhaus, Sennelager, Mastbruch'),
                 ('Elsen', 'Elsen'),
                 ('Sande', 'Sande'),
                 ('Wewer', 'Wewer'),
                 ('Osten', 'Marienloh, Neuenbeken, Benhausen, Dahl')],
     'umland': [('PB', 'Bad Lippspringe'),
                ('PB', 'Salzkotten'),
                ('PB', 'Delbrück'),
                ('PB', 'Borchen'),
                ('PB', 'Hövelhof'),
                ('PB', 'Büren'),
                ('PB', 'Altenbeken'),
                ('PB', 'Lichtenau')],
     'spalte': 'Stadtteil',
     'stelle': 'das Straßenverkehrsamt des Kreises Paderborn'},
    {'slug': 'kassel',
     'name': 'Kassel',
     'bewohner': 'Kasseler',
     'von_bis': 'Von Harleshausen bis Waldau, von Bad Wilhelmshöhe bis Bettenhausen',
     'fakt_bezirke': 'Abholung in allen 23 Stadtteilen, kostenlos',
     'ort_beispiel': 'z. B. 34134 Niederzwehren',
     'marke_beispiel': ('VW', 'Golf'),
     'eng_orte': 'in der Tiefgarage in der Stadtmitte, im Hinterhof im Vorderen Westen, an den steilen Straßen in Bad Wilhelmshöhe',
     'bezirke_titel': 'Alle 23 Kasseler Stadtteile',
     'bezirke': [('Mitte', 'Mitte, Südstadt, Vorderer Westen, Wehlheiden, Wesertor, Unterneustadt'),
                 ('Westen', 'Bad Wilhelmshöhe, Brasselsberg, Kirchditmold, Harleshausen, Jungfernkopf, Süsterfeld-Helleböhn'),
                 ('Norden', 'Nord-Holland, Rothenditmold, Philippinenhof-Warteberg, Fasanenhof, Wolfsanger-Hasenhecke'),
                 ('Osten', 'Bettenhausen, Forstfeld, Waldau'),
                 ('Süden', 'Niederzwehren, Oberzwehren, Nordshausen')],
     'umland': [('KS', 'Baunatal'),
                ('KS', 'Vellmar'),
                ('KS', 'Lohfelden'),
                ('KS', 'Kaufungen'),
                ('KS', 'Fuldatal'),
                ('KS', 'Niestetal'),
                ('KS', 'Ahnatal'),
                ('KS', 'Fuldabrück')],
     'spalte': 'Gebiet'},
    # Neue Stadtseiten vom 28.12.2026 (Freigabe Sarah): die acht stärksten alten Ortsadressen von
    # autoverwertung.de.com (Search Console, 28 Tage bis 26.12.2026). Sechs davon waren auch alte Seiten
    # von auto-schrottplatz.de. Ortsangaben recherchiert am 28.12.2026 (Stadtteile, PLZ, Zulassungsstelle).
    {
        "slug": "reutlingen", "name": "Reutlingen", "bewohner": "Reutlinger",
        "stelle": "die Kfz-Zulassungsstelle des Landratsamts Reutlingen",
        "von_bis": "Von Mittelstadt bis Gönningen, von Betzingen bis Sondelfingen",
        "fakt_bezirke": "Abholung in der Kernstadt und allen zwölf Stadtbezirken, kostenlos",
        "ort_beispiel": "z. B. 72766 Mittelstadt", "marke_beispiel": ("Mercedes", "C-Klasse"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, am Hang unterhalb der Achalm, in der engen Ortsdurchfahrt in Betzingen",
        "bezirke_titel": "Kernstadt und alle zwölf Reutlinger Stadtbezirke", "spalte": "Gebiet",
        "bezirke": [("Kernstadt", "Innenstadt, Weststadt, Orschel-Hagen, Ringelbach, Voller Brunnen, Hohbuch"),
                    ("Am Neckar", "Mittelstadt, Oferdingen, Altenburg, Reicheneck, Rommelsbach"),
                    ("Norden und Westen", "Sondelfingen, Degerschlacht, Sickenhausen, Betzingen"),
                    ("Süden", "Ohmenhausen, Gönningen, Bronnweiler")],
        "umland": [("RT", "Pfullingen"), ("RT", "Eningen unter Achalm"), ("RT", "Metzingen"), ("RT", "Wannweil"),
                   ("RT", "Lichtenstein"), ("RT", "Pliezhausen"), ("TÜ", "Tübingen"), ("TÜ", "Kusterdingen")],
    },
    {
        "slug": "hameln", "name": "Hameln", "bewohner": "Hamelner",
        "stelle": "das Straßenverkehrsamt des Landkreises Hameln-Pyrmont",
        "von_bis": "Von Afferde bis Klein Berkel, von Wehrbergen bis Tündern",
        "fakt_bezirke": "Abholung in der Kernstadt und allen Ortsteilen, kostenlos",
        "ort_beispiel": "z. B. 31789 Afferde", "marke_beispiel": ("VW", "Golf"),
        "eng_orte": "in der Tiefgarage am Rand der Altstadt, im engen Hinterhof in der Altstadt, in der steilen Einfahrt am Klüt",
        "bezirke_titel": "Kernstadt und alle Hamelner Ortsteile", "spalte": "Gebiet",
        "bezirke": [("Kernstadt", "Altstadt, Nordstadt, Südstadt, Klütviertel, Basberg"),
                    ("Östlich der Weser", "Afferde, Wangelist, Hastenbeck, Hilligsfeld, Tündern"),
                    ("Westlich der Weser", "Klein Berkel, Wehrbergen, Halvestorf, Holtensen, Haverbeck, Unsen, Welliehausen")],
        "umland": [("HM", "Hessisch Oldendorf"), ("HM", "Emmerthal"), ("HM", "Aerzen"), ("HM", "Bad Münder"),
                   ("HM", "Coppenbrügge"), ("HM", "Bad Pyrmont"), ("H", "Springe"), ("HOL", "Bodenwerder")],
    },
    {
        "slug": "gifhorn", "name": "Gifhorn", "bewohner": "Gifhorner",
        "stelle": "die Kfz-Zulassungsstelle des Landkreises Gifhorn",
        "von_bis": "Von Wilsche bis Kästorf, von Neubokel bis Gamsen",
        "fakt_bezirke": "Abholung in der Kernstadt und allen Ortsteilen, kostenlos",
        "ort_beispiel": "z. B. 38518 Gamsen", "marke_beispiel": ("VW", "Polo"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, auf dem Hof in Gamsen, in der schmalen Einfahrt in Wilsche",
        "bezirke_titel": "Ganz Gifhorn mit allen Ortsteilen", "spalte": "Gebiet",
        "bezirke": [("Kernstadt", "Innenstadt und alle Wohngebiete der Stadt"),
                    ("Ortsteile", "Gamsen, Kästorf, Neubokel, Wilsche, Winkel")],
        "umland": [("GF", "Sassenburg"), ("GF", "Isenbüttel"), ("GF", "Meinersen"), ("GF", "Meine"),
                   ("GF", "Calberlah"), ("GF", "Müden (Aller)"), ("WOB", "Wolfsburg"), ("BS", "Braunschweig")],
    },
    {
        "slug": "schweinfurt", "name": "Schweinfurt", "bewohner": "Schweinfurter",
        "von_bis": "Von Oberndorf bis Deutschhof, vom Bergl bis zur Altstadt am Main",
        "fakt_bezirke": "Abholung in allen Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 97421 Altstadt", "marke_beispiel": ("Opel", "Astra"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, im Hinterhof im Musikerviertel, auf dem engen Stellplatz am Bergl",
        "bezirke_titel": "Alle Schweinfurter Stadtteile", "spalte": "Gebiet",
        "bezirke": [("Mitte", "Altstadt, Innenstadt, Zürch, Musikerviertel"),
                    ("Westen", "Oberndorf, Bergl, Bellevue"),
                    ("Norden", "Deutschhof, Hochfeld, Haardt"),
                    ("Am Main", "Maintal mit Hafen und Industriegebiet")],
        "umland": [("SW", "Sennfeld"), ("SW", "Dittelbrunn"), ("SW", "Geldersheim"), ("SW", "Niederwerrn"),
                   ("SW", "Grafenrheinfeld"), ("SW", "Schonungen"), ("SW", "Gochsheim"), ("SW", "Werneck")],
    },
    {
        "slug": "hildesheim", "name": "Hildesheim", "bewohner": "Hildesheimer",
        "stelle": "die Kfz-Zulassungsstelle des Landkreises Hildesheim",
        "von_bis": "Von Himmelsthür bis Itzum, von Sorsum bis Einum",
        "fakt_bezirke": "Abholung in allen 14 Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 31139 Ochtersum", "marke_beispiel": ("Ford", "Focus"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, im Hinterhof in der Nordstadt, in der steilen Straße am Moritzberg",
        "bezirke_titel": "Alle 14 Hildesheimer Stadtteile", "spalte": "Gebiet",
        "bezirke": [("Innenstadt", "Stadtmitte, Neustadt, Oststadt, Stadtfeld"),
                    ("Norden und Westen", "Nordstadt, Steuerwald, Himmelsthür, Sorsum, Moritzberg, Bockfeld"),
                    ("Süden", "Ochtersum, Marienburger Höhe, Galgenberg, Itzum, Marienburg, Neuhof, Marienrode"),
                    ("Osten", "Drispenstedt, Bavenstedt, Achtum, Uppen, Einum")],
        "umland": [("HI", "Sarstedt"), ("HI", "Harsum"), ("HI", "Algermissen"), ("HI", "Giesen"),
                   ("HI", "Diekholzen"), ("HI", "Bad Salzdetfurth"), ("HI", "Holle"), ("HI", "Nordstemmen")],
    },
    {
        "slug": "greifswald", "name": "Greifswald", "bewohner": "Greifswalder",
        "stelle": "die Kfz-Zulassungsstelle des Landkreises Vorpommern-Greifswald",
        "von_bis": "Von Wieck bis Groß Schönwalde, von Ladebow bis Eldena",
        "fakt_bezirke": "Abholung in allen Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 17489 Innenstadt", "marke_beispiel": ("Opel", "Corsa"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, im Hinterhof in der Fleischervorstadt, auf dem engen Parkplatz in Schönwalde",
        "bezirke_titel": "Alle Greifswalder Stadtteile", "spalte": "Gebiet",
        "bezirke": [("Innenstadt und Vorstädte", "Innenstadt, Fleischervorstadt, Steinbeckervorstadt, Mühlenvorstadt, Fettenvorstadt"),
                    ("Süden", "Südstadt, Schönwalde I, Schönwalde II, Groß Schönwalde"),
                    ("Osten", "Ostseeviertel, Eldena, Friedrichshagen"),
                    ("An der Küste", "Wieck, Ladebow, Riems, Koos")],
        "umland": [("VG", "Neuenkirchen"), ("VG", "Wackerow"), ("VG", "Weitenhagen"), ("VG", "Levenhagen"),
                   ("VG", "Loissin"), ("VG", "Lubmin"), ("VG", "Gützkow"), ("VG", "Wolgast")],
    },
    {
        "slug": "erding", "name": "Erding", "bewohner": "Erdinger",
        "stelle": "die Kfz-Zulassungsstelle des Landratsamts Erding",
        "von_bis": "Von Klettham bis Langengeisling, von Altenerding bis Pretzen",
        "fakt_bezirke": "Abholung in der Stadt und allen Ortsteilen, kostenlos",
        "ort_beispiel": "z. B. 85435 Klettham", "marke_beispiel": ("BMW", "3er"),
        "eng_orte": "in der Tiefgarage in der Altstadt, im engen Hof in Altenerding, auf dem Stellplatz in Klettham",
        "bezirke_titel": "Ganz Erding mit allen Ortsteilen", "spalte": "Gebiet",
        "bezirke": [("Stadtmitte", "Altstadt, Heilig Blut"),
                    ("Große Ortsteile", "Altenerding, Klettham, Langengeisling"),
                    ("Weitere Ortsteile", "Aufhausen, Bergham, Pretzen, Siglfing, Itzling, Indorf, Eichenkofen, Altham")],
        "umland": [("ED", "Moosinning"), ("ED", "Oberding"), ("ED", "Bockhorn"), ("ED", "Fraunberg"),
                   ("ED", "Wörth"), ("ED", "Neuching"), ("ED", "Eitting"), ("ED", "Dorfen")],
    },
    {
        "slug": "bad-hersfeld", "name": "Bad Hersfeld", "bewohner": "Hersfelder",
        "stelle": "die Kfz-Zulassungsstelle des Landkreises Hersfeld-Rotenburg",
        "von_bis": "Von Allmershausen bis Sorga, von Kathus bis zum Johannesberg",
        "fakt_bezirke": "Abholung in der Kernstadt und allen elf Stadtteilen, kostenlos",
        "ort_beispiel": "z. B. 36251 Hohe Luft", "marke_beispiel": ("Skoda", "Octavia"),
        "eng_orte": "in der Tiefgarage in der Innenstadt, in der engen Gasse in der Altstadt, am Hang auf dem Johannesberg",
        "bezirke_titel": "Kernstadt und alle elf Hersfelder Stadtteile", "spalte": "Gebiet",
        "bezirke": [("Kernstadt", "Altstadt mit Stiftsbezirk und Unterstadt"),
                    ("Stadtteile", "Hohe Luft, Johannesberg, Eichhof, Petersberg, Heenes, Kathus"),
                    ("Weitere Stadtteile", "Allmershausen, Asbach, Beiershausen, Kohlhausen, Sorga")],
        "umland": [("HEF", "Niederaula"), ("HEF", "Hauneck"), ("HEF", "Ludwigsau"), ("HEF", "Schenklengsfeld"),
                   ("HEF", "Kirchheim"), ("HEF", "Friedewald"), ("HEF", "Bebra"), ("HEF", "Neuenstein")],
    },
]


# --- Textvarianten (Sarah, 10.12.2026) -------------------------------------------------------------
# Die 60 Stadtseiten waren zu rund 85 Prozent wortgleich. Google wertet viele fast gleiche Ortsseiten
# als Brückenseiten. Deshalb gibt es für jeden Baustein mehrere Fassungen mit denselben Fakten. Welche
# Fassung eine Stadt bekommt, hängt fest am Slug (kein Zufall): Ein neuer Lauf ändert also nichts.
# Fakten, die in allen Fassungen gleich bleiben müssen: Abholung kostenlos, oft innerhalb von 6 Stunden
# oder Wunschtermin, Festpreis vorab, Restwert bei Übergabe (bar oder Echtzeitüberweisung), Abmeldung
# kostenlos, Einzelfälle 2.500 bis 3.000 Euro, Partnerbetriebe und Hotline.
# Test seit 14.12.2026 (Freigabe Sarah): Auf diesen fünf Stadtseiten steht "Schrottplatz + Stadt" vorn im Titel.
# Grund: In der Search Console kommen dort Suchen wie "schrottplatz nürnberg" oder "offenbach schrottplatz" an,
# die Seiten stehen damit auf Platz 80 bis 100. Die Frageform verspricht keinen Platz vor Ort.
# Vergleich: Mainz (eigener Titel seit 07.12.) und die übrigen 54 Seiten mit dem Standardtitel.
TITEL_TEST_SCHROTTPLATZ = {"nuernberg", "offenbach-am-main", "ulm", "karlsruhe", "mannheim"}


def wahl(slug, salz, liste):
    return liste[int(hashlib.md5(f"{slug}:{salz}".encode()).hexdigest(), 16) % len(liste)]


# Fotos aus Adams Betrieb für die Seitenspalte der Stadtseiten. Jede Stadt bekommt fest eines davon
# (Auswahl über den Slug), damit nicht alle 60 Seiten dasselbe Bild zeigen. Neue Fotos vom 21.12.2026:
# zugeschnitten, Metadaten entfernt, Firmenaufschrift auf einem fremden Auto verwischt.
STADT_FOTOS = [
    ("hof-bagger", "Ein gelber Umschlagbagger hebt ein dunkelblaues Auto über einen Berg aus Autoschrott",
     "Auf unserem Hof: Der Umschlagbagger bewegt die Altfahrzeuge."),
    ("hof-panorama", "Berge aus gestapelten Altautos, dazwischen ein gelber Bagger, ein blauer Greifer und Schrottcontainer",
     "Bagger und Greifer im Einsatz zwischen den gestapelten Karossen."),
    ("hof-greifer", "Ein blauer Greifer packt eine leere Karosse aus einem Stapel bunter, flach gedrückter Autos",
     "Der Greifer stapelt die leeren Karossen. Danach geht der Stahl zum Einschmelzen."),
    ("hof-lada", "Ein alter grüner Geländewagen ohne Räder steht vor Schrottbergen und einem gelben Bagger",
     "Ein alter Lada wartet zwischen den Schrottbergen auf die Verwertung."),
]


def stadt_foto(slug):
    datei, alt, unterschrift = wahl(slug, "foto", STADT_FOTOS)
    return (f'<figure class="foto"><img src="bilder/{datei}-700.jpg" srcset="bilder/{datei}-700.jpg 700w, '
            f'bilder/{datei}-1000.jpg 1000w" sizes="(max-width: 900px) 100vw, 420px" width="700" height="467" '
            f'alt="{alt}" loading="lazy" decoding="async"><figcaption>{unterschrift}</figcaption></figure>')


def umland_satz(s):
    orte = [o for _, o in s["umland"]]
    start = int(hashlib.md5(f"{s['slug']}:umland".encode()).hexdigest(), 16) % len(orte)
    drei = [orte[(start + i) % len(orte)] for i in range(min(3, len(orte)))]
    liste = ", ".join(drei[:-1]) + " und " + drei[-1] if len(drei) > 1 else drei[0]
    return wahl(s["slug"], "umlandform", [
        f"Im Umland sind wir genauso unterwegs, zum Beispiel in {liste}.",
        f"Auch rund um {s['name']} holen wir ab, etwa in {liste}.",
        f"Steht dein Auto außerhalb, zum Beispiel in {liste}? Auch dort holen wir ab.",
    ])


def bausteine(s):
    n, i, slug = s["name"], s["in"], s["slug"]
    w = lambda salz, liste: wahl(slug, salz, liste)
    # Wunsch Adam (28.12.2026): Die Stadtseiten sollen sich anfühlen, als wären wir vor Ort.
    # Deshalb hier keine Sätze, die eine Anreise von woanders betonen ("kommt zu dir nach ...",
    # "in ganz Deutschland"). Nichts behaupten, was nicht stimmt: kein Standort in der Stadt,
    # nur dass wir dort abholen.
    intro = w("intro", [
        (f"Autoverwertung {i}: Wir holen dein Auto ab.",
         f"Du musst dein Auto nirgendwo hinbringen. Unsere Fahrer kommen mit dem Transporter direkt zu dir, laden das Fahrzeug auf und nehmen es mit. Die Abholung {i} kostet dich nichts."),
        (f"Schrottauto {i}: Abholung direkt vor deiner Tür.",
         f"Statt selbst einen Verwerter anzufahren, bestellst du uns einfach vor die Tür. Unser Fahrer kommt mit dem Transporter vorbei, lädt dein Auto auf und fährt es weg. Für die Abholung {i} zahlst du keinen Cent."),
        (f"Auto loswerden {i}, ohne selbst zu fahren.",
         "Ein Auto, das nicht mehr fährt, bekommst du schlecht zum Verwerter. Musst du auch nicht. Wir schicken dir den Transporter vor die Tür und nehmen das Fahrzeug kostenlos mit, egal in welchem Stadtteil."),
        (f"Wir holen dein altes Auto {i} ab.",
         "Du nennst uns den Standort, wir erledigen den Rest. Der Transporter kommt zu dir, das Auto wird verladen, und du bist es los. Abholung und Aufladen sind für dich kostenlos, egal in welchem Stadtteil."),
    ])
    ablauf = w("ablauf", [
        (f"Autoverwertung {i}: So läuft die Abholung ab",
         "Du schickst uns Marke, Modell, Baujahr und ein paar Fotos. Wir nennen dir einen Festpreis und stimmen einen Termin ab. Oft sind wir schon innerhalb von 6 Stunden bei dir. Wenn du noch auf dein neues Auto wartest, kommen wir zu deinem Wunschtermin, auch erst in ein paar Wochen. Am Abholtag brauchen wir nur Zugang zum Fahrzeug, die Papiere und die Schlüssel. Den Restwert zahlen wir direkt bei der Übergabe, bar oder per Echtzeitüberweisung."),
        (f"Autoverwertung {i}: vom Foto bis zur Abholung",
         "Am Anfang stehen ein paar Eckdaten: Marke, Modell, Baujahr, dazu am besten Fotos. Daraus machen wir dir einen Festpreis. Passt er dir, suchen wir einen Termin, oft klappt es noch innerhalb von 6 Stunden. Wartest du noch auf dein neues Auto, kommen wir auch erst in ein paar Wochen, ganz nach deinem Wunschtermin. Bei der Abholung brauchen wir die Papiere, die Schlüssel und freien Zugang zum Auto. Dein Geld bekommst du direkt bei der Übergabe, bar oder per Echtzeitüberweisung."),
        (f"Autoverwertung {i} in vier Schritten",
         "Erstens: Du schickst Marke, Modell, Baujahr und ein paar Fotos. Zweitens: Du bekommst von uns einen Festpreis. Drittens: Wir vereinbaren den Termin, oft schon innerhalb von 6 Stunden, auf Wunsch aber auch erst in einigen Wochen, wenn dein neues Auto noch nicht da ist. Viertens: Wir kommen, du gibst uns Papiere und Schlüssel, und wir zahlen den Restwert sofort bei der Übergabe, bar oder per Echtzeitüberweisung."),
        (f"Autoverwertung {i}: Was nach deiner Anfrage passiert",
         "Mit Marke, Modell, Baujahr und ein paar Bildern können wir dein Auto einschätzen und dir einen Festpreis nennen. Den Abholtermin legst du mit uns fest: Häufig sind wir innerhalb von 6 Stunden da, und wer noch auf den Neuwagen wartet, bekommt einen Wunschtermin in ein paar Wochen. Am Tag selbst reichen Papiere, Schlüssel und ein zugängliches Fahrzeug. Der Restwert wird bei der Übergabe bezahlt, bar oder als Echtzeitüberweisung."),
    ])
    return {
        "intro_h": intro[0], "intro_p": intro[1] + " " + umland_satz(s),
        "ablauf_h": ablauf[0], "ablauf_p": ablauf[1],
        "fakt2": w("fakt2", ["Oft schon innerhalb von 6 Stunden oder zum Wunschtermin",
                             "Abholung oft in 6 Stunden, sonst zum Wunschtermin",
                             "Wunschtermin oder schnell: oft innerhalb von 6 Stunden"]),
        "fakt3": w("fakt3", ["Du bekommst immer den Restwert, Abmeldung kostenlos",
                             "Restwert bei der Übergabe, Abmeldung kostenlos",
                             "Immer mit Restwert und kostenloser Abmeldung"]),
        "box1_h": w("box1", ["Das brauchen wir am Abholtag", "Bitte am Abholtag bereithalten", "Was du zur Abholung brauchst"]),
        "box2_h": w("box2", ["Das bekommst du schriftlich", "Diese Unterlagen bekommst du von uns", "Deine Belege nach der Abholung"]),
        "box3": w("box3", [
            ("Nicht nur Autos", "Wir nehmen alles, was auf Reifen läuft: Autos, Transporter, Motorräder und Wohnmobile. In jedem Zustand."),
            ("Auch Transporter und Motorräder", "Es muss kein PKW sein. Wir holen auch Transporter, Motorräder und Wohnmobile ab, egal in welchem Zustand."),
            ("Was wir alles mitnehmen", "Autos, Transporter, Motorräder, Wohnmobile: Solange es Reifen hat, holen wir es ab. Der Zustand spielt keine Rolle."),
        ]),
        "box4": w("box4", [
            ("Gut zu wissen", "Ein abgemeldetes Auto darf nicht an der öffentlichen Straße stehen bleiben. Wenn dein Fahrzeug schon ohne Zulassung draußen parkt, melde dich am besten zeitnah. Wir suchen dann einen schnellen Termin."),
            ("Abgemeldet an der Straße?", "Ohne Zulassung darf ein Auto nicht im öffentlichen Straßenraum parken. Steht deins schon so draußen, warte nicht lange und melde dich. Wir finden einen schnellen Termin."),
            ("Wichtig bei abgemeldeten Autos", "Ein Auto ohne Zulassung gehört nicht an die öffentliche Straße. Parkt dein Fahrzeug schon abgemeldet draußen, ruf am besten gleich an, dann kommen wir kurzfristig."),
        ]),
        "bezirke_p": w("bezirke", [
            f"Die Abholung ist überall {i} kostenlos. Hier ein Überblick mit Beispielen.",
            f"Egal in welchem Teil der Stadt dein Auto steht: Die Abholung {i} kostet nichts. Die Tabelle zeigt Beispiele.",
            "Wir fahren jeden Stadtteil an, kostenlos. Ein paar Beispiele findest du hier.",
        ]),
        "final": w("final", [
            (f"Dein Auto steht {i}? Wir holen es.",
             "Eckdaten oder Fotos schicken, Festpreis bekommen, Termin abstimmen. Unverbindlich und kostenlos. Per Anruf, WhatsApp oder E-Mail."),
            (f"Auto {i} abholen lassen? Melde dich.",
             "Schick uns Eckdaten oder Fotos, wir nennen dir einen Festpreis und stimmen den Termin ab. Das kostet nichts und verpflichtet dich zu nichts. Anruf, WhatsApp oder E-Mail, wie es dir passt."),
            (f"Bereit, dein Auto {i} abzugeben?",
             "Ein paar Eckdaten oder Fotos reichen. Du bekommst einen Festpreis, wir finden einen Termin. Unverbindlich, kostenlos und auf dem Weg, der dir am liebsten ist: Anruf, WhatsApp oder E-Mail."),
        ]),
    }


def ergaenze(s):
    """Füllt Texte, die bei den meisten Städten gleich aufgebaut sind, aus den Ortsangaben."""
    s = dict(s)
    n, b, slug = s["name"], s["bewohner"], s["slug"]
    w = lambda salz, liste: wahl(slug, salz, liste)
    if "in" not in s:
        s["in"] = f"in {n}"
    i = s["in"]
    if "stelle" not in s:
        s["stelle"] = f"die Kfz-Zulassungsstelle der Stadt {n}"
    st = s["stelle"]
    if "lead" not in s:
        s["lead"] = w("lead", [
            f"{s['von_bis']}: Wir holen dein Fahrzeug kostenlos bei dir ab, zahlen dir den Restwert bei der Übergabe und melden das Auto kostenlos für dich ab.",
            f"{s['von_bis']}: Dein Auto holen wir kostenlos ab. Den Restwert zahlen wir bei der Übergabe, und die Abmeldung übernehmen wir ohne Kosten für dich.",
            f"{s['von_bis']}: Wir kommen zu dir, laden dein Fahrzeug kostenlos auf, zahlen den Restwert direkt bei der Übergabe und melden es kostenlos ab.",
        ])
    if "titel" not in s and s["slug"] in TITEL_TEST_SCHROTTPLATZ:
        s["titel"] = f"Schrottplatz {n} gesucht? Autoverwertung holt kostenlos ab"
    if "titel" not in s:
        s["titel"] = f"Autoverwertung {n}: Autoschrottplatz mit kostenloser Abholung"
    if "meta" not in s:
        # Stand 07.12.2026: Nutzen zuerst, Telefonnummer am Ende (Adam bevorzugt Anrufe). Unter 160 Zeichen halten.
        s["meta"] = f"Autoverwertung in {n}: kostenlose Abholung, oft in 6 Stunden. Restwert bar, Abmeldung und Verwertungsnachweis inklusive. Anruf: {TEL}"
    if "praktisch" not in s:
        s["praktisch"] = w("praktisch", [
            f"Gerade in {n} ist das praktisch. Wer ein Auto ohne TÜV oder mit Motorschaden hat, darf damit nicht mehr durch die Stadt fahren, und ein Abschleppdienst zum nächsten Verwerter kostet schnell mehr, als das Auto wert ist.",
            f"Ohne TÜV oder mit Motorschaden kommst du {i} nicht mehr legal zum nächsten Verwerter. Einen Abschleppdienst zu rufen lohnt sich selten, denn der kostet oft mehr, als das Auto noch bringt. Deshalb kommen wir zu dir.",
            f"Viele alte Autos {i} haben keinen TÜV mehr oder springen nicht an. Selbst hinfahren fällt damit aus, und ein privat bestellter Abschleppwagen frisst schnell den ganzen Restwert auf. Bei uns ist die Abholung schon dabei.",
            f"Das spart dir {i} Zeit und Geld: Ein Auto mit abgelaufenem TÜV oder kaputtem Motor darf nicht mehr auf die Straße, und Abschleppen auf eigene Rechnung ist teuer. Wir bringen den Transporter mit, ohne Aufpreis.",
        ])
    if "eng_titel" not in s:
        s["eng_titel"] = w("engtitel", ["Tiefgaragen, Hinterhöfe, enge Straßen", "Auch aus Tiefgarage und Hinterhof",
                                        "Schwierige Stellplätze sind kein Problem"])
    if "eng_text" not in s:
        eo = s["eng_orte"]
        s["eng_text"] = w("engtext", [
            f"Viele Autos in {n} stehen dort, wo ein Abschleppwagen nicht einfach vorfahren kann: {eo}. Das ist für uns kein Problem. Wir holen dein Auto überall raus und bringen das passende Werkzeug mit. Schreib uns kurz, wie das Fahrzeug steht und ob es noch rollt.",
            f"Nicht jedes Auto {i} steht bequem am Straßenrand. Manche stehen {eo}. Auch da holen wir es raus, das passende Werkzeug haben wir dabei. Sag uns vorher kurz, wie das Fahrzeug steht und ob es noch rollt.",
            f"Ob {eo}: Wir kommen auch dorthin, wo ein normaler Abschleppwagen nicht einfach vorfahren kann. Das nötige Werkzeug bringen wir mit. Schreib uns nur vorab, wie das Auto steht und ob es noch rollt.",
        ])
    if "abmelden" not in s:
        s["abmelden"] = w("abmelden", [
            f"Für die Abmeldung ist {st} zuständig, alternativ geht es online über die internetbasierte Fahrzeugzulassung. Den Weg kannst du dir sparen: Wir melden dein Auto kostenlos für dich ab. Die Abmeldebescheinigung und den Verwertungsnachweis bekommst du per WhatsApp, E-Mail oder Post.",
            f"Dein Auto melden wir kostenlos für dich ab, du musst also nicht selbst los. Zuständig wäre {st}, online geht es über die internetbasierte Fahrzeugzulassung. Abmeldebescheinigung und Verwertungsnachweis schicken wir dir per WhatsApp, E-Mail oder Post.",
            f"Die Abmeldung gehört bei uns dazu und kostet dich nichts. Wer es lieber selbst macht: Zuständig ist {st}, oder du nutzt die internetbasierte Fahrzeugzulassung. Von uns bekommst du die Abmeldebescheinigung und den Verwertungsnachweis per WhatsApp, E-Mail oder Post.",
        ])
    if "abmelden_kurz" not in s:
        s["abmelden_frage"], s["abmelden_kurz"] = w("abmeldenkurz", [
            (f"Wo melde ich mein Auto in {n} ab?",
             f"Zuständig ist {st}, alternativ geht es online über die internetbasierte Fahrzeugzulassung. Einfacher: Wir melden dein Auto kostenlos für dich ab und schicken dir die Abmeldebescheinigung per WhatsApp, E-Mail oder Post."),
            (f"Muss ich mein Auto in {n} selbst abmelden?",
             f"Nein. Wir melden dein Auto kostenlos ab und schicken dir die Abmeldebescheinigung per WhatsApp, E-Mail oder Post. Wer es selbst machen will: Zuständig ist {st}, oder du nutzt die internetbasierte Fahrzeugzulassung."),
            (f"Wer kümmert sich in {n} um die Abmeldung?",
             f"Das übernehmen wir kostenlos für dich, die Abmeldebescheinigung kommt per WhatsApp, E-Mail oder Post. Möchtest du selbst hin, ist {st} zuständig. Online geht es über die internetbasierte Fahrzeugzulassung."),
        ])
    s.setdefault("abmelden_frage", f"Wo melde ich mein Auto in {n} ab?")
    if "umland_titel" not in s:
        s["umland_titel"] = f"Auch im {b} Umland"
    if "faq_titel" not in s:
        s["faq_titel"] = f"Was {b} uns oft fragen"
    return s


def faq(s):
    n, i, slug = s["name"], s["in"], s["slug"]
    w = lambda salz, liste: wahl(slug, salz, liste)
    # Geändert am 28.12.2026 (Freigabe Sarah): Partner-Annahmestellen sind nicht bestätigt, deshalb keine
    # "nächste Annahmestelle" und kein "in ganz Deutschland" mehr. Nur, was stimmt: Wir holen dort ab, wo das Auto steht.
    platz = w("f1", [
        (f"Muss ich mein Auto in {n} selbst zum Schrottplatz bringen?",
         f"Nein. Wir holen dein Auto dort ab, wo es steht, und das kostet dich nichts. Ruf an ({TEL}), dann machen wir einen Termin aus, der dir passt."),
        (f"Kann ich mein Auto {i} auch selbst abgeben?",
         f"Das besprechen wir am besten kurz am Telefon: {TEL}. Bequemer ist meistens die Abholung. Unser Fahrer kommt kostenlos zu dir, lädt das Auto auf und nimmt es mit."),
        (f"Wohin bringe ich mein altes Auto in {n}?",
         f"Nirgendwohin. Ruf an ({TEL}) oder schreib per WhatsApp, sag uns, wo das Auto steht, und wir holen es kostenlos dort ab."),
    ])
    kosten = w("f2", [
        (f"Was kostet die Abholung in {n}?", "Nichts. Die Abholung ist kostenlos, in allen Stadtteilen und im Umland."),
        (f"Kostet die Abholung in {n} etwas?", "Nein. Wir holen kostenlos ab, im ganzen Stadtgebiet und auch im Umland."),
        (f"Muss ich für die Abholung in {n} zahlen?", "Nein, die Abholung übernehmen wir. Das gilt für jeden Stadtteil und für das Umland."),
    ])
    rest = [
        w("f3", [
            ("Bekomme ich für mein altes Auto noch Geld?",
             "Ja. Du bekommst immer den Restwert für dein Fahrzeug. Wir nennen dir vorab einen Festpreis und zahlen bei der Übergabe. Für gut erhaltene Fahrzeuge zahlen wir in einzelnen Fällen auch 2.500 bis 3.000 Euro."),
            ("Gibt es für ein altes Auto überhaupt noch Geld?",
             "Ja, den Restwert bekommst du immer. Wir sagen dir vorher einen Festpreis und zahlen ihn bei der Übergabe. Bei gut erhaltenen Fahrzeugen sind in einzelnen Fällen auch 2.500 bis 3.000 Euro drin."),
            ("Zahlt ihr mir etwas für mein Auto?",
             "Ja. Für jedes Fahrzeug gibt es den Restwert, als Festpreis vorab genannt und bei der Übergabe bezahlt. Gut erhaltene Autos bringen in Einzelfällen 2.500 bis 3.000 Euro."),
        ]),
        w("f4", [
            ("Wie schnell meldet ihr euch auf meine Anfrage?",
             "Meist innerhalb weniger Minuten. Wir rufen dich direkt zurück, das Handy liegt bei uns immer griffbereit."),
            ("Wann höre ich nach meiner Anfrage von euch?",
             "In der Regel nach wenigen Minuten. Wir rufen direkt zurück, das Handy haben wir immer dabei."),
            ("Wie lange dauert es, bis ihr antwortet?",
             "Meist nur ein paar Minuten. Wir melden uns per Rückruf, denn das Handy liegt bei uns immer griffbereit."),
        ]),
        w("f5", [
            ("Mein Fahrzeugbrief ist weg. Holt ihr trotzdem ab?",
             "Ja, wenn der Brief verloren gegangen ist. Du bestätigst uns das schriftlich, und wir vermerken es im Kaufvertrag. Liegt der Brief wegen einer Finanzierung bei der Bank, muss die Bank ihn erst freigeben."),
            ("Ich finde den Fahrzeugbrief nicht mehr. Geht es trotzdem?",
             "Ja, bei einem verlorenen Brief holen wir trotzdem ab. Du bestätigst den Verlust schriftlich, wir halten das im Kaufvertrag fest. Anders ist es bei einer Finanzierung: Liegt der Brief bei der Bank, muss sie ihn zuerst freigeben."),
            ("Was ist, wenn der Fahrzeugbrief fehlt?",
             "Ist er verloren gegangen, ist das kein Hindernis: Du gibst uns eine schriftliche Bestätigung, und wir vermerken es im Kaufvertrag. Liegt der Brief wegen einer Finanzierung noch bei der Bank, braucht es erst deren Freigabe."),
        ]),
        w("f6", [
            ("Wie schnell holt ihr ab?",
             "Oft schon innerhalb von 6 Stunden. Oder zum Wunschtermin: Wenn du noch auf dein neues Auto wartest, holen wir das alte auch erst in ein paar Wochen ab."),
            ("Wann könnt ihr mein Auto abholen?",
             "Häufig innerhalb von 6 Stunden. Du kannst aber auch einen Wunschtermin nennen, zum Beispiel erst in ein paar Wochen, wenn dein neues Auto da ist."),
            ("Wie kurzfristig ist eine Abholung möglich?",
             "Oft sind wir schon nach 6 Stunden da. Wer noch auf sein neues Auto wartet, bekommt einen späteren Wunschtermin, auch in einigen Wochen."),
        ]),
        (s["abmelden_frage"], s["abmelden_kurz"]),
        w("f8", [
            ("Holt ihr auch aus der Tiefgarage ab?",
             "Ja. Wir holen dein Auto aus der Tiefgarage, vom Hinterhof oder sogar aus dem Graben. Das passende Werkzeug bringen wir mit. Sag uns vorab die Durchfahrtshöhe und ob das Fahrzeug noch rollt."),
            ("Mein Auto steht in der Tiefgarage. Ist das ein Problem?",
             "Nein. Wir holen Fahrzeuge aus Tiefgaragen, von Hinterhöfen und zur Not auch aus dem Graben, das Werkzeug dafür haben wir dabei. Wichtig für uns vorab: die Durchfahrtshöhe und ob das Auto noch rollt."),
            ("Kommt ihr auch an schwierige Stellplätze?",
             "Ja, ob Tiefgarage, Hinterhof oder sogar Graben. Das passende Werkzeug bringen wir mit. Nenn uns vorher die Durchfahrtshöhe und sag uns, ob das Fahrzeug noch rollt."),
        ]),
        w("f9", [
            ("Mein Auto steht ohne Zulassung an der Straße. Was nun?",
             "Abgemeldete Fahrzeuge dürfen nicht im öffentlichen Straßenraum stehen. Klebt schon ein roter Aufkleber vom Ordnungsamt am Auto, läuft eine Frist. Melde dich zeitnah, damit wir einen schnellen Abholtermin finden."),
            ("Am Auto klebt ein roter Aufkleber vom Ordnungsamt. Was tun?",
             "Dann läuft eine Frist, denn abgemeldete Fahrzeuge dürfen nicht im öffentlichen Straßenraum stehen. Melde dich möglichst bald, wir suchen einen schnellen Abholtermin."),
            ("Darf mein abgemeldetes Auto an der Straße stehen bleiben?",
             "Nein, im öffentlichen Straßenraum ist das nicht erlaubt. Hat das Ordnungsamt schon einen roten Aufkleber angebracht, läuft eine Frist. Ruf zeitnah an, dann finden wir einen schnellen Termin."),
        ]),
        w("f10", [
            ("Nehmt ihr nur Autos?",
             "Nein. Wir nehmen alles, was auf Reifen läuft: Autos, Transporter, Motorräder und Wohnmobile."),
            ("Holt ihr auch Motorräder oder Transporter ab?",
             "Ja. Neben Autos nehmen wir Transporter, Motorräder und Wohnmobile, also alles, was auf Reifen läuft."),
            ("Welche Fahrzeuge nehmt ihr an?",
             "Alles, was auf Reifen läuft: Autos, Transporter, Motorräder und Wohnmobile."),
        ]),
    ]
    dreh = int(hashlib.md5(f"{slug}:faqfolge".encode()).hexdigest(), 16) % len(rest)
    return [platz, kosten] + rest[dreh:] + rest[:dreh]


def seite(s):
    e = html.escape
    s = ergaenze(s)
    n, slug = s["name"], s["slug"]
    fragen = faq(s)
    v = bausteine(s)
    ld_service = {"@context": "https://schema.org", "@type": "Service", "serviceType": "Autoverwertung mit Abholung",
                  "name": f"Auto verschrotten in {n}",
                  "provider": {"@type": "AutomotiveBusiness", "name": "Auto-Schrottplatz.de",
                               "telephone": "+4915231344444"},
                  "areaServed": {"@type": "City", "name": n}}
    ld_crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": "https://auto-schrottplatz.de/"},
        {"@type": "ListItem", "position": 2, "name": "Abholgebiete", "item": "https://auto-schrottplatz.de/autoschrottplaetze-orte/"},
        {"@type": "ListItem", "position": 3, "name": n, "item": f"https://auto-schrottplatz.de/{slug}/"}]}
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in fragen]}
    j = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    bezirke = "\n".join(f"          <tr><td>{e(b)}</td><td>{e(t)}</td></tr>" for b, t in s["bezirke"])
    seiten = {x["name"]: x["slug"] for x in STAEDTE}

    def kennzeichen(k, o):
        innen = f'<i>D</i><b>{k}</b><span>{e(o)}</span>'
        lang = " lang" if len(o) > 14 else ""  # lange Ortsnamen kleiner setzen
        if o in seiten:  # Nachbarstadt hat eine eigene Seite: verlinken
            return f'      <li><a class="plate{lang}" href="{seiten[o]}/">{innen}</a></li>'
        return f'      <li><span class="plate{lang}">{innen}</span></li>'

    umland = "\n".join(kennzeichen(k, o) for k, o in s["umland"])
    faq_html = "\n".join(
        f'      <details{" open" if i == 0 else ""}><summary>{e(f)}</summary><p>{e(a)}</p></details>'
        for i, (f, a) in enumerate(fragen))
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(s['titel'])}</title>
<meta name="description" content="{e(s['meta'])}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%275%27 fill=%27%230097b2%27/%3E%3Cpath d=%27M7 18l2-6h14l2 6v5h-3v-2H10v2H7z%27 fill=%27%23fff%27/%3E%3C/svg%3E">
<base href="../">
<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">
{j(ld_service)}
</script>
<script type="application/ld+json">
{j(ld_crumb)}
</script>
<script type="application/ld+json">
{j(ld_faq)}
</script>
</head>
<body>

<div class="draft">Entwurf von <a href="https://snackable-ads.de">Snackable Ads</a> für Auto-Schrottplatz.de. Muster für eine Stadtseite, bei Google nicht auffindbar.</div>

<header class="top">
  <div class="wrap">
    <a class="logo" href="./"><img src="bilder/logo-auto-schrottplatz.png" width="250" height="125" alt="Auto-Schrottplatz.de"></a>
    <nav class="nav" aria-label="Hauptmenü">
      <a href="./#ablauf">So geht's</a>
      <a href="./#fahrzeuge">Was wir abholen</a>
      <a href="./#orte">Abholgebiete</a>
      <a href="{slug}/#fragen">Fragen</a>
    </nav>
    <a class="tel" href="{TEL_LINK}"><small>Anruf oder WhatsApp</small>{TEL}</a>
  </div>
</header>

<section class="weiche" aria-label="Was möchtest du?">
  <div class="wrap">
    <p class="w-frage">Was möchtest du?</p>
    <div class="w-wahl">
      <a class="w-knopf" href="#anfrage"><b>Auto verschrotten</b><small>Abholung und Restwert</small></a>
      <button class="w-knopf" type="button" data-weiche="teile" aria-expanded="false" aria-controls="teile"><b>Autoteile kaufen</b><small>Gebrauchte Teile, alle Marken</small></button>
    </div>
    <div class="teile" id="teile" hidden>
      <h2>Autoteile: bitte Jusef anrufen</h2>
      <p>Jusef macht bei uns den Teile-Verkauf. Er hat eine eigene Nummer und sagt dir direkt, ob dein Teil da ist und was es kostet.</p>
      <p class="anruf"><span class="knoepfe"><a class="btn" href="tel:+491737000334" data-klick="teile">Teile anfragen: 0173 7000334</a><a class="btn line" href="https://wa.me/491737000334?text=Hallo%2C%20ich%20suche%20ein%20Autoteil." data-klick="teile">WhatsApp schreiben</a></span><small>Erreichbar Mo bis Fr 9 bis 18 Uhr, Sa 9 bis 16 Uhr.</small></p>
      <ul>
        <li>Gebrauchte Teile für alle Automarken, von A bis Z, je nach Bestand</li>
        <li>Abholen oder Versand, beides ist möglich</li>
        <li>Rücknahme nach Absprache</li>
        <li>Tipp: Schick per WhatsApp Marke, Modell, Baujahr und ein Foto vom Teil oder die Teilenummer</li>
      </ul>
    </div>
  </div>
</section>

<main>
<div class="hero">
  <div class="wrap">
    <div>
      <p class="crumb"><a href="./">Startseite</a> / <a href="./#orte">Abholgebiete</a> / {n}</p>
      <h1>Auto verschrotten {s['in']}. <em>Wir holen es ab.</em></h1>
      <p class="lead">{e(s['lead'])}</p>
      <ul class="facts">
        <li>{e(s['fakt_bezirke'])}</li>
        <li>{v['fakt2']}</li>
        <li>{v['fakt3']}</li>
      </ul>
      <p class="anruf"><span class="knoepfe"><a class="btn" href="{TEL_LINK}">Jetzt anrufen: {TEL}</a><a class="btn line" href="{WA}">WhatsApp schreiben</a></span><small>Am schnellsten geht es per Anruf oder WhatsApp. Wir sind Montag bis Freitag von 9 bis 18 Uhr und samstags von 9 bis 16 Uhr für dich da.</small></p>
      <p class="sterne"><span aria-hidden="true">★</span> 4,6 von 5 Sternen bei <a href="https://www.google.com/maps/place/?q=place_id:ChIJBVyOATIfuUcR5EKjoBRwzWU" target="_blank" rel="noopener">236 Google-Bewertungen</a> <small>Stand: Dezember 2026</small></p>
    </div>

    <form class="card" id="anfrage" name="anfrage" method="POST" action="danke/" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="website" autocomplete="on">
      <input type="hidden" name="form-name" value="anfrage">
      <p class="falle"><label>Bitte leer lassen <input name="website" tabindex="-1" autocomplete="off"></label></p>
      <h2>Was ist dein Auto noch wert?</h2>
      <p class="sub">Ein paar Angaben reichen für ein Angebot.</p>
      <div class="grid2">
        <div class="field"><label for="marke">Marke</label><input id="marke" name="marke" placeholder="z. B. {s['marke_beispiel'][0]}" required></div>
        <div class="field"><label for="modell">Modell</label><input id="modell" name="modell" placeholder="z. B. {s['marke_beispiel'][1]}" required></div>
      </div>
      <div class="grid2">
        <div class="field"><label for="baujahr">Baujahr</label><input id="baujahr" name="baujahr" inputmode="numeric" placeholder="z. B. 2006"></div>
        <div class="field"><label for="ort">PLZ oder Stadtteil</label><input id="ort" name="ort" placeholder="{e(s['ort_beispiel'])}" required autocomplete="postal-code"></div>
      </div>
      <div class="field">
        <label for="zustand">Zustand</label>
        <select id="zustand" name="zustand">
          <option>Fährt noch</option>
          <option>Fährt nicht mehr</option>
          <option>Motorschaden</option>
          <option>Unfallwagen</option>
          <option>Ohne TÜV</option>
        </select>
      </div>
      <div class="grid2">
        <div class="field"><label for="name">Dein Name</label><input id="name" name="name" autocomplete="name"></div>
        <div class="field"><label for="telefon">Telefon</label><input id="telefon" name="telefon" type="tel" inputmode="tel" placeholder="Für den Rückruf" required autocomplete="tel"></div>
      </div>
      <div class="field">
        <label for="fotos">Fotos vom Auto (bis zu 3, freiwillig)</label>
        <input id="fotos" type="file" accept="image/*" multiple>
        <input class="falle" type="file" name="foto1" tabindex="-1" aria-hidden="true"><input class="falle" type="file" name="foto2" tabindex="-1" aria-hidden="true"><input class="falle" type="file" name="foto3" tabindex="-1" aria-hidden="true">
        <input type="hidden" name="seite" value="">
      </div>
      <button class="btn" type="submit">Anfrage senden</button>
      <button class="btn line per-whatsapp" type="button">Lieber per WhatsApp</button>
      <p class="status" role="status" aria-live="polite"></p>
      <p class="hint">Wir nutzen deine Angaben nur, um dir ein Angebot zu machen. Mehr dazu im <a href="datenschutz/">Datenschutz</a>.</p>
    </form>
  </div>
</div>

<section>
  <div class="wrap two">
    <div class="prose">
      <h2>{e(v['intro_h'])}</h2>
      <p>{e(v['intro_p'])}</p>
      <p>{e(s['praktisch'])}</p>

      <h3>{e(v['ablauf_h'])}</h3>
      <p>{e(v['ablauf_p'])}</p>

      <h3>{e(s['eng_titel'])}</h3>
      <p>{e(s['eng_text'])}</p>

      <h3>Abmelden {s['in']}</h3>
      <p>{e(s['abmelden'])}</p>
    </div>

    <aside>
      {stadt_foto(slug)}
      <div class="box">
        <h3>{v['box1_h']}</h3>
        <ul>
          <li>Fahrzeugschein und Fahrzeugbrief</li>
          <li>Alle vorhandenen Schlüssel</li>
          <li>Deinen Personalausweis</li>
          <li>Zugang zum Fahrzeug</li>
        </ul>
      </div>
      <div class="box">
        <h3>{v['box2_h']}</h3>
        <ul>
          <li>Abmeldebescheinigung der Zulassungsstelle</li>
          <li>Verwertungsnachweis von einem anerkannten Demontagebetrieb</li>
          <li>Per WhatsApp, E-Mail oder Post, kostenlos</li>
        </ul>
      </div>
      <div class="box">
        <h3>{v['box3'][0]}</h3>
        <p>{v['box3'][1]}</p>
      </div>
      <div class="box">
        <h3>{v['box4'][0]}</h3>
        <p>{v['box4'][1]}</p>
      </div>
    </aside>
  </div>
</section>

<section class="soft">
  <div class="wrap">
    <div class="head">
      <div><h2>{e(s['bezirke_titel'])}</h2></div>
      <p>{e(v['bezirke_p'])}</p>
    </div>
    <div class="tablewrap">
      <table>
        <thead><tr><th>{e(s.get("spalte", "Bezirk"))}</th><th>Stadtteile (Auswahl)</th></tr></thead>
        <tbody>
{bezirke}
        </tbody>
      </table>
    </div>

    <h3 class="sub-h">{e(s['umland_titel'])}</h3>
    <ul class="plates">
{umland}
    </ul>
    <p class="more">Kennzeichen mit Pfeil führen zur eigenen Seite der Nachbarstadt.</p>
  </div>
</section>

<section id="fragen">
  <div class="wrap">
    <div class="head"><h2>{e(s['faq_titel'])}</h2></div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

<section class="final">
  <div class="wrap">
    <h2>{e(v['final'][0])}</h2>
    <p>{e(v['final'][1])}</p>
    <a class="bigtel" href="{TEL_LINK}">{TEL}</a>
    <div class="cta">
      <a class="btn" href="{WA}">Fotos per WhatsApp schicken</a>
      <a class="btn line" href="mailto:{MAIL}">E-Mail schreiben</a>
      <a class="btn line" href="{slug}/#anfrage">Zum Anfrageformular</a>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <div class="drop"><b>Du möchtest dein Auto selbst bringen?</b>Ruf kurz an: <a href="{TEL_LINK}">{TEL}</a>. Dann besprechen wir, wie es für dich am einfachsten ist.</div>
    <div><b>Auto-Schrottplatz.de</b>Autoverwertung mit kostenloser Abholung<br>in ganz Deutschland</div>
    <div><b>Kontakt</b><a href="{TEL_LINK}">{TEL}</a><a href="{WA}">WhatsApp</a><a href="mailto:{MAIL}">{MAIL}</a></div>
    <div><b>Seiten</b><a href="./">Startseite</a><a href="./#orte">Abholgebiete</a><a href="ratgeber/">Ratgeber</a><a href="en/" lang="en">English</a></div>
    <div class="legal"><a href="impressum/">Impressum</a><a href="datenschutz/">Datenschutz</a></div>
  </div>
</footer>

<div class="bar">
  <a class="btn" href="{TEL_LINK}">Anrufen</a>
  <a class="btn line" href="{WA}">WhatsApp</a>
</div>

<script src="app.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    for s in STAEDTE:
        ziel = ZIEL / s["slug"] / "index.html"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(seite(s), encoding="utf-8")
        print("geschrieben:", ziel.relative_to(ZIEL.parent))
    import livegang
    livegang.nach_erzeugen()
