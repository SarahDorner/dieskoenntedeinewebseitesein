"""Die sechs Autos für die Bühne auf autoverwertung-in-der-naehe.de.

Selbst gezeichnete Seitenansichten, bewusst ohne Marke, Logo oder erkennbares Modell (Sarah, 22.12.2026).
Alle schauen nach rechts und fahren von links nach rechts durchs Bild. viewBox 0 0 420 175, Boden bei y=162.
Jedes Auto: <g class="koerper"> (federt beim Anhalten nach) und zwei <g class="rad"> (drehen beim Fahren).
"""

FENSTER = ("#41566a", "#1f2b37")


def rad(cx, cy, r, nr):
    speichen = "".join(
        f'<rect x="{cx - r * 0.09:.1f}" y="{cy - r * 0.6:.1f}" width="{r * 0.18:.1f}" height="{r * 1.2:.1f}" rx="2" '
        f'fill="#8e969f" transform="rotate({w} {cx} {cy})"/>' for w in (0, 36, 72, 108, 144))
    return (f'<g class="rad">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1a1e22"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.66:.1f}" fill="#c9ced4"/>'
            f'{speichen}'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.66:.1f}" fill="none" stroke="#a7aeb6" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.2:.1f}" fill="#5a626b"/>'
            f'</g>')


def defs(nr):
    return (f'<defs><linearGradient id="g{nr}" x1="0" y1="0" x2="0.35" y2="1">'
            f'<stop offset="0" stop-color="{FENSTER[0]}"/><stop offset="1" stop-color="{FENSTER[1]}"/>'
            f'</linearGradient><clipPath id="k{nr}"><path d="{{body}}"/></clipPath></defs>')


def auto(nr, body, farbe, unten, fenster, extras_koerper="", extras_vorn="", raeder=((110, 133, 27), (300, 133, 27)),
         schweller_y=120, akzent="rgba(255,255,255,.32)", schulter="", boden=141, radhaus=None):
    d = defs(nr).replace("{body}", body)
    # dunkles Radhaus hinter den Rädern, damit im Radlauf nicht der Hintergrund durchscheint
    haeuser = "".join(f'<path d="M{cx - (radhaus or rr + 9) + 1} {boden} A{(radhaus or rr + 9) - 1} {(radhaus or rr + 9) - 1} 0 0 1 '
                      f'{cx + (radhaus or rr + 9) - 1} {boden} Z" fill="#14171a"/>' for cx, cy, rr in raeder)
    teile = [haeuser,
        f'<path d="{body}" fill="{farbe}"/>',
        f'<rect x="0" y="{schweller_y}" width="420" height="60" fill="{unten}" clip-path="url(#k{nr})"/>',
    ]
    if schulter:
        teile.append(f'<path d="{schulter}" fill="none" stroke="{akzent}" stroke-width="2.2" stroke-linecap="round"/>')
    teile.append(fenster.replace("FILL", f"url(#g{nr})"))
    teile.append(extras_koerper)
    r = "".join(rad(cx, cy, rr, nr) for cx, cy, rr in raeder)
    return (f'<svg class="auto-bild" viewBox="0 0 420 175" aria-hidden="true" focusable="false">{d}'
            f'<ellipse cx="210" cy="163" rx="178" ry="7" fill="#0b1a33" opacity=".35"/>'
            f'<g class="koerper">{"".join(teile)}</g>{r}{extras_vorn}</svg>')


def tuerlinie(d, w=1.6):
    return f'<path d="{d}" fill="none" stroke="rgba(0,0,0,.28)" stroke-width="{w}" stroke-linecap="round"/>'


def griff(x, y):
    return f'<rect x="{x}" y="{y}" width="16" height="4.5" rx="2.2" fill="rgba(0,0,0,.32)"/>'


def licht_vorn(d):
    return f'<path d="{d}" fill="#f6f2d8"/>'


def licht_hinten(d):
    return f'<path d="{d}" fill="#b4271f"/>'


def spiegel(x, y):
    return f'<path d="M{x} {y} q7 -9 15 -3 l-2 8 q-7 1 -13 -5z" fill="rgba(0,0,0,.35)"/>'


# 1 Kleinwagen (Fließheck, kurz)
KLEIN_BODY = ("M54 141 L50 104 Q50 90 57 82 L86 50 Q92 43 102 42 L214 40 Q225 40 233 47 L268 82 L326 91 "
              "Q347 95 350 112 L350 133 Q350 141 342 141 L332 141 A36 36 0 0 0 260 141 L146 141 "
              "A36 36 0 0 0 74 141 Z")
KLEIN = auto(
    1, KLEIN_BODY, "#d0473a", "#a8382d",
    '<path d="M98 82 L116 53 Q119 48 125 48 L170 47 L170 82 Z" fill="FILL"/>'
    '<path d="M178 82 L178 47 L211 46 Q218 46 223 52 L252 82 Z" fill="FILL"/>',
    extras_koerper=(tuerlinie("M174 50 L174 138") + tuerlinie("M256 86 Q252 112 258 138")
                    + griff(186, 92) + licht_vorn("M336 98 Q347 100 349 110 L336 108 Z")
                    + licht_hinten("M51 92 L58 92 L58 110 L51 110 Z") + spiegel(246, 74)),
    raeder=((110, 133, 27), (296, 133, 27)), schulter="M62 92 L326 94")

# 2 Kombi (lange Dachlinie, steile Heckklappe)
KOMBI_BODY = ("M44 141 L40 100 Q40 88 46 80 L64 52 Q70 44 80 43 L232 41 Q242 41 250 48 L284 82 L344 90 "
              "Q362 94 364 108 L364 133 Q364 141 356 141 L336 141 A36 36 0 0 0 264 141 L141 141 "
              "A36 36 0 0 0 69 141 Z")
KOMBI = auto(
    2, KOMBI_BODY, "#c5cdd5", "#9aa5b0",
    '<path d="M74 82 L84 54 Q87 49 94 49 L130 48 L130 82 Z" fill="FILL"/>'
    '<path d="M137 82 L137 48 L196 47 L196 82 Z" fill="FILL"/>'
    '<path d="M203 82 L203 47 L228 47 Q236 47 241 53 L268 82 Z" fill="FILL"/>',
    extras_koerper=(tuerlinie("M199 50 L199 139") + tuerlinie("M134 50 Q132 100 140 139")
                    + tuerlinie("M272 86 Q268 112 274 139") + griff(150, 92) + griff(212, 92)
                    + licht_vorn("M350 97 Q361 99 363 110 L350 108 Z")
                    + licht_hinten("M41 90 L49 90 L49 112 L41 112 Z") + spiegel(262, 74)
                    + '<path d="M84 39 L226 37" stroke="#7d8893" stroke-width="3.5" stroke-linecap="round"/>'),
    raeder=((105, 133, 27), (300, 133, 27)), schulter="M50 92 L344 96", akzent="rgba(255,255,255,.55)")

# 3 SUV (hoch, große Räder, Kunststoff an den Radläufen)
SUV_BODY = ("M50 137 L46 92 Q46 78 54 70 L72 36 Q77 28 88 28 L226 26 Q237 26 244 33 L278 70 L338 78 "
            "Q357 82 359 98 L359 129 Q359 137 351 137 L336 137 A41 41 0 0 0 254 137 L151 137 "
            "A41 41 0 0 0 69 137 Z")
SUV = auto(
    3, SUV_BODY, "#3a4048", "#23272c",
    '<path d="M80 68 L92 41 Q95 35 102 35 L140 34 L140 68 Z" fill="FILL"/>'
    '<path d="M147 68 L147 34 L190 33 L190 68 Z" fill="FILL"/>'
    '<path d="M197 68 L197 33 L222 33 Q230 33 235 39 L262 68 Z" fill="FILL"/>',
    extras_koerper=(tuerlinie("M193 36 L193 132", 1.8) + tuerlinie("M143 36 Q141 90 150 132", 1.8)
                    + tuerlinie("M266 72 Q262 104 268 132", 1.8) + griff(156, 80) + griff(206, 80)
                    + licht_vorn("M344 84 Q357 87 358 98 L344 96 Z")
                    + licht_hinten("M47 80 L55 80 L55 102 L47 102 Z") + spiegel(258, 60)
                    + '<path d="M66 137 A44 44 0 0 1 154 137" fill="none" stroke="#1c1f23" stroke-width="7"/>'
                    + '<path d="M251 137 A44 44 0 0 1 339 137" fill="none" stroke="#1c1f23" stroke-width="7"/>'
                    + '<path d="M96 22 L218 20 M110 22 L110 27 M204 20 L204 26" stroke="#8b939c" stroke-width="3" '
                      'stroke-linecap="round" fill="none"/>'),
    raeder=((110, 130, 31), (295, 130, 31)), schweller_y=114, boden=137, radhaus=41, schulter="M54 82 L338 84",
    akzent="rgba(255,255,255,.22)")

# 4 Transporter (Kastenwagen mit Schiebetür)
VAN_BODY = ("M44 141 L40 32 Q40 20 52 20 L266 20 Q279 20 287 30 L330 78 L357 86 Q371 90 372 104 "
            "L372 133 Q372 141 364 141 L355 141 A36 36 0 0 0 283 141 L137 141 A36 36 0 0 0 65 141 Z")
VAN = auto(
    4, VAN_BODY, "#f6f7f8", "#c9ced3",
    '<path d="M264 28 Q273 28 279 35 L316 76 L262 76 Q258 76 258 72 L258 34 Q258 28 264 28 Z" fill="FILL"/>',
    extras_koerper=(f'<path d="{VAN_BODY}" fill="none" stroke="#aab2ba" stroke-width="2"/>'
                    + tuerlinie("M250 24 L250 138") + tuerlinie("M150 24 L150 138") + tuerlinie("M240 24 L240 138", 1)
                    + '<path d="M150 112 L250 112" stroke="rgba(0,0,0,.18)" stroke-width="2"/>'
                    + griff(228, 86) + griff(262, 88)
                    + licht_vorn("M359 92 Q370 95 371 106 L359 104 Z")
                    + licht_hinten("M41 96 L49 96 L49 122 L41 122 Z") + spiegel(318, 66)
                    + '<path d="M44 52 L44 120" stroke="rgba(0,0,0,.15)" stroke-width="1.5"/>'),
    raeder=((101, 133, 27), (319, 133, 27)), schulter="")

# Stufenheck als Grundform für Unfallwagen und Motorschaden
LIMO_HINTEN = "M48 141 L46 104 Q46 94 54 90 L94 84 L120 50 Q126 43 136 43 L222 42 Q232 42 240 49 L276 82 "
LIMO_FENSTER = ('<path d="M104 82 L124 54 Q128 49 135 49 L176 48 L176 82 Z" fill="FILL"/>'
                '<path d="M183 82 L183 48 L219 48 Q227 48 232 54 L259 82 Z" fill="FILL"/>')

# 5 Unfallwagen: Front eingedrückt, Stoßstange hängt, Warnblinker an
UNFALL_BODY = (LIMO_HINTEN + "L298 76 L307 89 L319 79 L331 93 L344 88 L351 99 L344 106 L356 114 L350 124 "
               "L356 133 Q354 141 346 141 L336 141 A36 36 0 0 0 264 141 L146 141 A36 36 0 0 0 74 141 Z")
UNFALL = auto(
    5, UNFALL_BODY, "#5d8f4c", "#466f39",
    LIMO_FENSTER,
    extras_koerper=(tuerlinie("M179 50 L179 139") + tuerlinie("M263 86 Q259 112 265 139") + griff(191, 92)
                    + licht_hinten("M47 96 L55 96 L55 112 L47 112 Z")
                    + '<path d="M300 92 L318 104 L311 112 L326 122" fill="none" stroke="rgba(0,0,0,.35)" stroke-width="1.6"/>'
                    + '<path d="M330 128 L366 136 L364 143 L328 135 Z" fill="#2f3439"/>'
                    + '<path d="M196 54 L210 66 L203 76 M210 66 L224 62" fill="none" stroke="rgba(255,255,255,.6)" stroke-width="1.3"/>'
                    + spiegel(250, 74)
                    + '<circle class="blinker" cx="51" cy="118" r="4.5" fill="#ff9d1c"/>'
                    + '<circle class="blinker" cx="341" cy="112" r="4.5" fill="#ff9d1c"/>'),
    raeder=((110, 133, 27), (300, 133, 27)), schulter="M56 94 L292 92")

# 6 Motorschaden: Motorhaube offen, es dampft
MOTOR_BODY = (LIMO_HINTEN + "L344 90 Q362 94 364 108 L364 133 Q364 141 356 141 L336 141 A36 36 0 0 0 264 141 "
              "L146 141 A36 36 0 0 0 74 141 Z")
DAMPF = "".join(f'<circle class="dampf d{i}" cx="{cx}" cy="70" r="{r}" fill="#ffffff"/>'
                for i, (cx, r) in enumerate([(312, 10), (326, 13), (300, 9), (318, 11)]))
MOTOR = auto(
    6, MOTOR_BODY, "#e4d8bf", "#c4b694",
    LIMO_FENSTER,
    extras_koerper=(tuerlinie("M179 50 L179 139") + tuerlinie("M263 86 Q259 112 265 139") + griff(191, 92)
                    + licht_vorn("M350 97 Q361 99 363 110 L350 108 Z")
                    + licht_hinten("M47 96 L55 96 L55 112 L47 112 Z") + spiegel(250, 74)
                    + '<path d="M278 82 L276 84 L346 91 L350 88 Z" fill="#3b3f44"/>'
                    + '<path d="M276 82 L334 37 Q340 32 346 37 L353 46 L286 88 Z" fill="#d6c9ad"/>'
                    + '<path d="M290 84 L340 44" stroke="rgba(0,0,0,.18)" stroke-width="2"/>'
                    + '<path d="M304 86 L326 58" stroke="#6d6f72" stroke-width="2.2"/>'),
    extras_vorn=f'<g class="dampfwolke">{DAMPF}</g>',
    raeder=((110, 133, 27), (300, 133, 27)), schulter="M56 94 L344 96")

# Reihenfolge auf der Bühne: (Wort hinter dem Auto, Beispielort auf dem Ortsschild, SVG, Satz für Screenreader)
# Bochum bewusst nicht als Beispielort (Wunsch Adam 10.12. und 28.12.2026).
AUTOS = [
    ("Kleinwagen", "Oldenburg", KLEIN, "Ein roter Kleinwagen"),
    ("Kombi", "Krefeld", KOMBI, "Ein silberner Kombi"),
    ("SUV", "Stuttgart", SUV, "Ein dunkler SUV"),
    ("Transporter", "Beckum", VAN, "Ein weißer Transporter"),
    ("Unfallwagen", "Leipzig", UNFALL, "Ein grünes Auto mit Unfallschaden"),
    ("Motorschaden", "Würzburg", MOTOR, "Ein Auto mit offener Motorhaube, aus dem Motor dampft es"),
]
