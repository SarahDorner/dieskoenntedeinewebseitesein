// Benachrichtigung für das Anfrageformular von autoverwertung.de.com.
// Gleicher Aufbau wie bei auto-schrottplatz.de (dort liegt das Original), angepasst an die Felder dieser Seite.
// Technische Kennungen (Message-ID, Content-ID der Fotos, EHLO) tragen bewusst die Domain des Absender-Postfachs,
// genau wie bei der ersten Seite, damit die Mail in Adams Postfach gleich behandelt wird.
// Netlify ruft diese Funktion nach jeder geprüften Formular-Anfrage auf ("submission-created").
// Sie schickt eine Mail, in der die Fotos direkt zu sehen sind (eingebettet und als Anhang),
// über das Postfach des Kunden bei seinem eigenen Mail-Anbieter. Kein zusätzlicher Dienst, keine Pakete.
//
// Einstellungen (Netlify, Project configuration, Environment variables):
//   SMTP_USER  Absender-Postfach, zum Beispiel anfrage@auto-schrottplatz.de (dasselbe Postfach wie bei der ersten Seite geht)
//   SMTP_PASS  Passwort dieses Postfachs (geheim, trägt Sarah selbst ein)
//   SMTP_HOST  Standard smtp.webspace.bz
//   SMTP_PORT  Standard 465 (verschlüsselt); 587 nutzt STARTTLS
//   MAIL_TO    Empfänger, Standard verschrotter@mail.de
const net = require("net");
const tls = require("tls");
const crypto = require("crypto");

const FELDER = [
  ["art", "Fahrzeugart"], ["marke", "Marke und Modell"], ["baujahr", "Baujahr"], ["zustand", "Zustand"],
  ["ort", "PLZ oder Ort"], ["name", "Name"], ["telefon", "Telefon"], ["seite", "Gesendet von der Seite"]
];
const MAX_FOTOS = 3;
const MAX_BYTES = 6 * 1024 * 1024;
const MAX_FELD = 300;
// Fotos lädt die Funktion nur von den Adressen, unter denen Netlify Formular-Uploads ablegt.
const FOTO_HOSTS = /^(d33wubrfki0l68\.cloudfront\.net|([a-z0-9-]+\.)*netlify\.(app|com)|autoverwertung\.de\.com)$/;
const jetzt = () => Date.now();

const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const b64zeilen = (buf) => buf.toString("base64").replace(/(.{76})/g, "$1\r\n");
const kopf = (s) => (/^[\x20-\x7e]*$/.test(s) ? s : "=?UTF-8?B?" + Buffer.from(s, "utf8").toString("base64") + "?=");

// Netlify liefert hochgeladene Dateien als Adresse, je nach Fassung als Text oder als Objekt mit "url".
function fotoAdressen(daten) {
  const gefunden = [];
  for (const [name, wert] of Object.entries(daten || {})) {
    if (!/^foto/i.test(name)) continue;
    const url = typeof wert === "string" ? wert : wert && wert.url;
    if (typeof url !== "string" || !url) continue;
    let host = "";
    try { const u = new URL(url); if (u.protocol === "https:") host = u.hostname.toLowerCase(); } catch (e) {}
    if (FOTO_HOSTS.test(host)) gefunden.push(url);
    else console.log("Foto-Adresse nicht zugelassen, übersprungen. Host:", host || "(ungültig)");
  }
  return gefunden.slice(0, MAX_FOTOS);
}

// Nur die bekannten Felder, als Text, in der Länge begrenzt, ohne Steuerzeichen.
function saubereDaten(roh) {
  const daten = {};
  for (const [k] of FELDER) {
    const w = roh && roh[k];
    if (typeof w === "string" || typeof w === "number") daten[k] = String(w).replace(/[\u0000-\u001f\u007f]+/g, " ").trim().slice(0, MAX_FELD);
  }
  return daten;
}

async function ladeEins(url) {
  try {
    const antwort = await fetch(url, { redirect: "error", signal: AbortSignal.timeout(8000) });
    if (!antwort.ok) return null;
    const typ = (antwort.headers.get("content-type") || "image/jpeg").split(";")[0].trim().toLowerCase();
    if (!/^image\/(jpeg|png|webp|gif|heic|heif)$/.test(typ)) return null;
    if (Number(antwort.headers.get("content-length") || 0) > MAX_BYTES) return null;
    return { inhalt: Buffer.from(await antwort.arrayBuffer()), typ, url };
  } catch (fehler) {
    console.log("Foto nicht geladen:", fehler.message);
    return null;
  }
}

async function ladeFotos(adressen) {
  const geladen = await Promise.all(adressen.map(ladeEins));
  const fotos = [];
  let summe = 0;
  for (const f of geladen) {
    if (!f || summe + f.inhalt.length > MAX_BYTES) continue;
    summe += f.inhalt.length;
    const endung = { "image/png": "png", "image/webp": "webp", "image/gif": "gif", "image/heic": "heic", "image/heif": "heif" }[f.typ] || "jpg";
    const nr = fotos.length + 1;
    fotos.push({ ...f, name: `foto-${nr}.${endung}`, cid: `foto${nr}@auto-schrottplatz.de` });
  }
  return fotos;
}

function baueMail({ von, an, daten, fotos, fotoLinks }) {
  const marke = (daten.marke || "").trim(), modell = (daten.art || "").trim(), ort = (daten.ort || "").trim();
  // Betreff nennt die Website, damit die Anfragen der beiden Seiten im Postfach auseinanderzuhalten sind.
  const betreff = `Autoverwertung.de.com: ${[modell, marke].filter(Boolean).join(", ") || "Fahrzeug"}${ort ? ", " + ort : ""}`;
  const telefon = (daten.telefon || "").trim();
  const telLink = telefon.replace(/[^\d+]/g, "");

  const zeilenText = FELDER.filter(([k]) => daten[k]).map(([k, t]) => `${t}: ${daten[k]}`);
  const text = ["Neue Anfrage von autoverwertung.de.com", "", ...zeilenText, "",
    fotos.length ? `${fotos.length} Foto(s) im Anhang.` : (fotoLinks.length ? "" : "Keine Fotos."),
    ...fotoLinks.filter((u) => !fotos.some((f) => f.url === u)).map((u) => "Foto (Link): " + u)].join("\r\n");

  const zeilenHtml = FELDER.filter(([k]) => daten[k]).map(([k, t]) =>
    `<tr><td style="padding:6px 14px 6px 0;color:#5b6770;vertical-align:top;white-space:nowrap">${esc(t)}</td><td style="padding:6px 0;font-weight:bold">${esc(daten[k])}</td></tr>`).join("");
  const bilderHtml = fotos.map((f, i) =>
    `<p style="margin:14px 0 0"><img src="cid:${f.cid}" alt="Foto ${i + 1}" style="max-width:100%;height:auto;border:1px solid #d5dbde"></p>`).join("");
  const html = `<!doctype html><html lang="de"><body style="margin:0;padding:16px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.45;color:#1b2327">
<p style="margin:0 0 4px;font-size:13px;color:#5b6770">Neue Anfrage von autoverwertung.de.com</p>
<h1 style="margin:0 0 14px;font-size:22px">${esc([modell, marke].filter(Boolean).join(": ") || "Fahrzeug")}${ort ? ", " + esc(ort) : ""}</h1>
${telLink ? `<p style="margin:0 0 16px"><a href="tel:${esc(telLink)}" style="display:inline-block;background:#15402f;color:#ffffff;text-decoration:none;font-weight:bold;padding:12px 18px">Anrufen: ${esc(telefon)}</a></p>` : ""}
<table cellpadding="0" cellspacing="0" style="border-collapse:collapse">${zeilenHtml}</table>
${fotos.length ? `<p style="margin:18px 0 0;font-size:13px;color:#5b6770">${fotos.length === 1 ? "1 Foto" : fotos.length + " Fotos"}</p>${bilderHtml}` : (fotoLinks.length ? "" : `<p style="margin:18px 0 0;color:#5b6770">Keine Fotos mitgeschickt.</p>`)}
${fotoLinks.filter((u) => !fotos.some((f) => f.url === u)).map((u, i) => `<p style="margin:14px 0 0"><a href="${esc(u)}">Foto ${fotos.length + i + 1} öffnen</a></p>`).join("")}
</body></html>`;

  const g1 = "rel-" + crypto.randomBytes(12).toString("hex");
  const g2 = "alt-" + crypto.randomBytes(12).toString("hex");
  const teile = [
    `--${g1}`, `Content-Type: multipart/alternative; boundary="${g2}"`, "",
    `--${g2}`, "Content-Type: text/plain; charset=utf-8", "Content-Transfer-Encoding: base64", "", b64zeilen(Buffer.from(text, "utf8")),
    `--${g2}`, "Content-Type: text/html; charset=utf-8", "Content-Transfer-Encoding: base64", "", b64zeilen(Buffer.from(html, "utf8")),
    `--${g2}--`
  ];
  for (const f of fotos) {
    teile.push(`--${g1}`, `Content-Type: ${f.typ}; name="${f.name}"`, "Content-Transfer-Encoding: base64",
      `Content-ID: <${f.cid}>`, `Content-Disposition: inline; filename="${f.name}"`, "", b64zeilen(f.inhalt));
  }
  teile.push(`--${g1}--`, "");

  const kopfzeilen = [
    `From: ${kopf("Autoverwertung.de.com Anfrage")} <${von}>`,
    `To: <${an}>`,
    `Subject: ${kopf(betreff)}`,
    `Date: ${new Date().toUTCString().replace("GMT", "+0000")}`,
    `Message-ID: <${crypto.randomBytes(16).toString("hex")}@auto-schrottplatz.de>`,
    "MIME-Version: 1.0",
    `Content-Type: multipart/related; type="multipart/alternative"; boundary="${g1}"`
  ];
  return { betreff, roh: kopfzeilen.join("\r\n") + "\r\n\r\n" + teile.join("\r\n") };
}

// Kleiner SMTP-Versand ohne Zusatzpaket. "roh" darf ein Promise sein: Dann wird die Verbindung
// schon aufgebaut und angemeldet, während die Fotos noch laden.
function sendeSmtp({ host, port, user, pass, von, an, roh, zeiten = {} }) {
  return new Promise((fertig, abbruch) => {
    const t0 = jetzt();
    let socket, puffer = "", warten = null, erledigt = false;
    const ende = (fehler) => { if (erledigt) return; erledigt = true; clearTimeout(zeit); try { socket.destroy(); } catch (e) {} fehler ? abbruch(fehler) : fertig(); };
    const zeit = setTimeout(() => ende(new Error("SMTP: Zeitüberschreitung")), 25000);
    const pruefe = () => {
      if (!warten) return;
      const zeilen = puffer.split("\r\n");
      for (let i = 0; i < zeilen.length - 1; i++) {
        if (/^\d{3}( |$)/.test(zeilen[i])) {
          const antwort = zeilen.slice(0, i + 1).join("\n");
          puffer = zeilen.slice(i + 1).join("\r\n");
          const w = warten; warten = null;
          w(antwort);
          return;
        }
      }
    };
    const beiDaten = (stueck) => { puffer += stueck.toString("utf8"); pruefe(); };
    const lies = () => new Promise((r) => { warten = r; pruefe(); });
    const erwarte = async (code) => {
      const antwort = await lies();
      if (!antwort.startsWith(String(code))) throw new Error("SMTP: unerwartete Antwort " + antwort.replace(/\s+/g, " ").slice(0, 120));
      return antwort;
    };
    const befehl = (text, code) => { socket.write(text + "\r\n"); return erwarte(code); };
    const binde = (s) => { socket = s; s.on("data", beiDaten); s.on("error", ende); s.on("close", () => ende(new Error("SMTP: Verbindung geschlossen"))); };
    const ablauf = async () => {
      zeiten.verbunden = jetzt() - t0;
      await erwarte(220);
      zeiten.begruessung = jetzt() - t0;
      let kann = await befehl("EHLO auto-schrottplatz.de", 250);
      if (port !== 465) {
        await befehl("STARTTLS", 220);
        const klar = socket; klar.removeAllListeners("data"); klar.removeAllListeners("close");
        await new Promise((ok) => binde(tls.connect({ socket: klar, servername: host }, ok)));
        kann = await befehl("EHLO auto-schrottplatz.de", 250);
      }
      if (/^250[ -]AUTH\b.*\bPLAIN\b/im.test(kann)) {
        await befehl("AUTH PLAIN " + Buffer.from("\u0000" + user + "\u0000" + pass, "utf8").toString("base64"), 235);
      } else {
        await befehl("AUTH LOGIN", 334);
        await befehl(Buffer.from(user).toString("base64"), 334);
        await befehl(Buffer.from(pass).toString("base64"), 235);
      }
      zeiten.angemeldet = jetzt() - t0;
      const inhalt = await roh;
      zeiten.mailFertig = jetzt() - t0;
      if (/^250[ -]PIPELINING\b/im.test(kann)) {
        socket.write(`MAIL FROM:<${von}>\r\nRCPT TO:<${an}>\r\nDATA\r\n`);
        await erwarte(250); await erwarte(250); await erwarte(354);
      } else {
        await befehl(`MAIL FROM:<${von}>`, 250);
        await befehl(`RCPT TO:<${an}>`, 250);
        await befehl("DATA", 354);
      }
      await befehl(inhalt.replace(/\r\n\./g, "\r\n..") + "\r\n.", 250);
      zeiten.gesendet = jetzt() - t0;
      erledigt = true; clearTimeout(zeit);
      try { socket.end("QUIT\r\n"); } catch (e) {}
      fertig();
    };
    const start = () => ablauf().catch(ende);
    if (port === 465) binde(tls.connect({ host, port, servername: host }, start));
    else binde(net.connect({ host, port }, start));
  });
}

exports.handler = async (event) => {
  const t0 = jetzt();
  try {
    if (event.httpMethod && event.httpMethod !== "POST") return { statusCode: 405, body: "" };
    if ((event.body || "").length > 200000) return { statusCode: 413, body: "" };
    const payload = (JSON.parse(event.body || "{}").payload) || {};
    // Nur echte Anfragen aus dem Formular "anfrage" dieser Website.
    if (payload.form_name !== "anfrage") return { statusCode: 200, body: "anderes Formular" };
    if (payload.site_url && !/autoverwertung/i.test(String(payload.site_url))) return { statusCode: 200, body: "andere Website" };
    const roh = payload.data || {};
    if (typeof roh.website === "string" && roh.website.trim()) return { statusCode: 200, body: "ok" }; // Honigtopf-Feld gefüllt
    const daten = saubereDaten(roh);
    if (!daten.telefon && !daten.name && !daten.marke) return { statusCode: 200, body: "leer" };
    const user = process.env.SMTP_USER, pass = process.env.SMTP_PASS;
    if (!user || !pass) { console.log("SMTP_USER oder SMTP_PASS fehlt, keine Mail verschickt."); return { statusCode: 200, body: "nicht eingerichtet" }; }
    const an = process.env.MAIL_TO || "verschrotter@mail.de";
    const fotoLinks = fotoAdressen(roh);
    const zeiten = {};
    let anzahl = 0, betreff = "";
    const mail = ladeFotos(fotoLinks).then((fotos) => {
      zeiten.fotosGeladen = jetzt() - t0;
      anzahl = fotos.length;
      const m = baueMail({ von: user, an, daten, fotos, fotoLinks });
      betreff = m.betreff;
      return m.roh;
    });
    mail.catch(() => {});
    await sendeSmtp({
      host: process.env.SMTP_HOST || "smtp.webspace.bz",
      port: Number(process.env.SMTP_PORT || 465),
      user, pass, von: user, an, roh: mail, zeiten
    });
    console.log(`Mail verschickt: "${betreff}", ${anzahl} Foto(s). Zeiten in ms: ${JSON.stringify(zeiten)}, gesamt ${jetzt() - t0}`);
    return { statusCode: 200, body: "ok" };
  } catch (fehler) {
    console.log("Benachrichtigung fehlgeschlagen:", fehler.message);
    return { statusCode: 200, body: "fehler" };
  }
};

exports._test = { baueMail, fotoAdressen, sendeSmtp, saubereDaten };
