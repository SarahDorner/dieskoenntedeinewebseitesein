# entwurf.snackable-ads.de

Website-Entwürfe von Snackable Ads, gehostet mit GitHub Pages unter https://entwurf.snackable-ads.de (DNS: CNAME entwurf auf sarahdorner.github.io bei IONOS).

| Pfad | Entwurf |
|---|---|
| `/auto-schrottplatz/` | Auto-Schrottplatz.de (Autoverwertung Bochum, Abholung deutschlandweit): neue Startseite mit 3D-Scroll-Szene (Abschleppwagen lädt das Auto auf) plus Muster-Ortsseite `/auto-schrottplatz/hamburg/`. HTML und CSS ohne Build, Schriften lokal, Logo wird von auto-schrottplatz.de geladen. Anfrageformular öffnet WhatsApp mit den Angaben |
| `/autoverwertung/` | autoverwertung.de.com (zweite Seite von Adam, Thema Ankauf und Verwertung von PKW, Transportern, LKW, Bussen und Baumaschinen): Auswahlseite plus zwei Varianten, `/autoverwertung/a/` (Maschinengelb) und `/autoverwertung/b/` (Flaschengrün). Erzeugt aus `quelltext/autoverwertung/bauen.py`, Formular öffnet im Entwurf WhatsApp |
| `/autoverwertung-de-com/` | Fertige Website autoverwertung.de.com (gewählte Variante B, Flaschengrün) mit Anfrageformular samt Fotos, Impressum, Datenschutz, Danke-Seite, Weiterleitungen und Netlify-Funktionen. Der Ordner ist die Netlify-Basis der Live-Seite. Erzeugt aus `quelltext/autoverwertung/seite.py`; Livegang über die Schalter-Datei `quelltext/autoverwertung/LIVE` (nimmt noindex und Vorschau-Hinweis heraus, schreibt robots.txt und sitemap.xml) |
| `/nrw-autoverwertung/` | Entwurf für nrw-autoverwertung.de (dritte Seite von Adam, Thema Verwertung mit Papieren und Verwertungsnachweis, Region NRW): Startseite, Muster-Stadtseite `/nrw-autoverwertung/siegen/`, Impressum. Eigenes Aussehen (Ziegelrot, Zilla Slab). Stadtseiten nur für NRW-Orte, die auto-schrottplatz.de nicht hat. Bochum steht auf Adams Wunsch nur im Impressum. Erzeugt aus `quelltext/nrw-autoverwertung/bauen.py`, Formular öffnet im Entwurf WhatsApp |
| `/nancyoga/` | NANCYOGA, Yoga in Taucha (Niranjana Nancy Hayner, Lead aus der Webseiten-Ad): Neufassung ihrer selbst gebauten Seite. Hell und ruhig, eigene Fotos, Kurse als Tabelle, ein gemeinsames WhatsApp-Formular für Zusage, Absage, Probestunde, Kinderkurs und Gutschein, Atem-Animation (Lotus, reines CSS). Eine HTML-Datei ohne Build, Schrift lokal. Freie Plätze kommen erst auf der fertigen Seite aus `zaehler.php`. Unterseite `/nancyoga/anmeldeformular/` (druckbares Anmeldeformular, Teilnahmebedingungen noch Platzhalter). Seit 17.12.2026 feste Fassung "Sand und Türkis" (Nancys Wahl; die Regeln für `lagune` und `morgen` stehen noch im CSS, sind aber nicht mehr umschaltbar), Neuigkeiten-Zeile unter dem Kopf, automatisches Abdunkeln durch den Browser abgeschaltet |
| `/legalpythia/` | Legal Pythia, Prototyp mit Partikel-Animation in 7 Kapiteln (Auge, Dokument, Netz, Fallakten, Festpreis-Siegel, Software, Schluss) |

## Legal Pythia neu bauen

```bash
cd quelltext/legalpythia
npm install three gsap esbuild @fontsource-variable/bodoni-moda @fontsource-variable/schibsted-grotesk @fontsource-variable/plus-jakarta-sans
node build.mjs
# Ergebnis liegt in dist/site/legalpythia, nach /legalpythia kopieren
```

## Auto-Schrottplatz: 3D-Szene neu bauen

Quelltext: `quelltext/auto-schrottplatz/szene.js` (Three.js 0.170). Die Szene lädt erst, wenn der Abschnitt "So läuft es ab" in die Nähe kommt. Ohne WebGL oder bei reduzierter Bewegung bleiben die drei Schritte als normale Liste stehen.

```bash
npm install three@0.170 esbuild
npx esbuild quelltext/auto-schrottplatz/szene.js --bundle --format=esm --minify --target=es2020 --outfile=auto-schrottplatz/szene.js
```
