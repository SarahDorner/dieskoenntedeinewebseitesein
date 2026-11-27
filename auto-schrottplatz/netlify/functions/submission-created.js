// Benachrichtigung für das Anfrageformular von Auto-Schrottplatz.de.
// Netlify ruft diese Funktion nach jeder geprüften Formular-Anfrage auf ("submission-created").
// Sie schickt eine Mail, in der die Fotos direkt zu sehen sind (eingebettet und als Anhang),
// über das Postfach des Kunden bei seinem eigenen Mail-Anbieter. Kein zusätzlicher Dienst, keine Pakete.
//
// Einstellungen (Netlify, Project configuration, Environment variables):
//   SMTP_USER  Absender-Postfach, zum Beispiel anfrage@auto-schrottplatz.de
//   SMTP_PASS  Passwort dieses Postfachs (geheim, trägt Sarah selbst ein)
//   SMTP_HOST  Standard smtp.webspace.bz
//   SMTP_PORT  Standard 465 (verschlüsselt); 587 nutzt STARTTLS
//   MAIL_TO    Empfänger, Standard verschrotter@mail.de
const net = require("net");
const tls = require("tls");
const crypto = require("crypto");

const FELDER = [
  ["marke", "Marke"], ["modell", "Modell"], ["baujahr", "Baujahr"], ["ort", "PLZ oder Ort"],
  ["zustand", "Zustand"], ["name", "Name"], ["telefon", "Telefon"], ["seite", "Gesendet von der Seite"]
];
const MAX_FOTOS = 3;
const MAX_BYTES = 6 * 1024 * 1024;

const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const b64zeilen = (buf) => buf.toString("base64").replace(/(.{76})/g, "$1\r\n");
const kopf = (s) => (/^[\x20-\x7e]*$/.test(s) ? s : "=?UTF-8?B?" + Buffer.from(s, "utf8").toString("base64") + "?=");

// Netlify liefert hochgeladene Dateien als Adresse, je nach Fassung als Text oder als Objekt mit "url".
function fotoAdressen(daten) {
  const gefunden = [];
  for (const [name, wert] of Object.entries(daten || {})) {
    if (!/^foto/i.test(name)) continue;
    const url = typeof wert === "string" ? wert : wert && wert.url;
    if (typeof url === "string" && /^https:\/\//.test(url)) gefunden.push(url);
  }
  return gefunden.slice(0, MAX_FOTOS);
}

async function ladeFotos(adressen) {
  const fotos = [];
  let summe = 0;
  for (const url of adressen) {
    try {
      const antwort = await fetch(url);
      if (!antwort.ok) continue;
      const typ = (antwort.headers.get("content-type") || "image/jpeg").split(";")[0];
      if (!/^image\//.test(typ)) continue;
      const inhalt = Buffer.from(await antwort.arrayBuffer());
      if (summe + inhalt.length > MAX_BYTES) continue;
      summe += inhalt.length;
      const endung = typ === "image/png" ? "png" : typ === "image/webp" ? "webp" : "jpg";
      fotos.push({ inhalt, typ, name: `foto-${fotos.length + 1}.${endung}`, cid: `foto${fotos.length + 1}@auto-schrottplatz.de`, url });
    } catch (fehler) {
      console.log("Foto nicht geladen:", fehler.message);
    }
  }
  return fotos;
}

function baueMail({ von, an, daten, fotos, fotoLinks }) {
  const marke = (daten.marke || "").trim(), modell = (daten.modell || "").trim(), ort = (daten.ort || "").trim();
  const betreff = `Neue Anfrage: ${[marke, modell].filter(Boolean).join(" ") || "Fahrzeug"}${ort ? ", " + ort : ""}`;
  const telefon = (daten.telefon || "").trim();
  const telLink = telefon.replace(/[^\d+]/g, "");

  const zeilenText = FELDER.filter(([k]) => daten[k]).map(([k, t]) => `${t}: ${daten[k]}`);
  const text = ["Neue Anfrage von auto-schrottplatz.de", "", ...zeilenText, "",
    fotos.length ? `${fotos.length} Foto(s) im Anhang.` : "Keine Fotos.",
    ...fotoLinks.filter((u) => !fotos.some((f) => f.url === u)).map((u) => "Foto (Link): " + u)].join("\r\n");

  const zeilenHtml = FELDER.filter(([k]) => daten[k]).map(([k, t]) =>
    `<tr><td style="padding:6px 14px 6px 0;color:#5b6770;vertical-align:top;white-space:nowrap">${esc(t)}</td><td style="padding:6px 0;font-weight:bold">${esc(daten[k])}</td></tr>`).join("");
  const bilderHtml = fotos.map((f, i) =>
    `<p style="margin:14px 0 0"><img src="cid:${f.cid}" alt="Foto ${i + 1}" style="max-width:100%;height:auto;border:1px solid #d5dbde"></p>`).join("");
  const html = `<!doctype html><html lang="de"><body style="margin:0;padding:16px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.45;color:#1b2327">
<p style="margin:0 0 4px;font-size:13px;color:#5b6770">Neue Anfrage von auto-schrottplatz.de</p>
<h1 style="margin:0 0 14px;font-size:22px">${esc([marke, modell].filter(Boolean).join(" ") || "Fahrzeug")}${ort ? ", " + esc(ort) : ""}</h1>
${telLink ? `<p style="margin:0 0 16px"><a href="tel:${esc(telLink)}" style="display:inline-block;background:#0097b2;color:#ffffff;text-decoration:none;font-weight:bold;padding:12px 18px">Anrufen: ${esc(telefon)}</a></p>` : ""}
<table cellpadding="0" cellspacing="0" style="border-collapse:collapse">${zeilenHtml}</table>
${fotos.length ? `<p style="margin:18px 0 0;font-size:13px;color:#5b6770">${fotos.length === 1 ? "1 Foto" : fotos.length + " Fotos"}</p>${bilderHtml}` : `<p style="margin:18px 0 0;color:#5b6770">Keine Fotos mitgeschickt.</p>`}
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
    `From: ${kopf("Auto-Schrottplatz.de Anfrage")} <${von}>`,
    `To: <${an}>`,
    `Subject: ${kopf(betreff)}`,
    `Date: ${new Date().toUTCString().replace("GMT", "+0000")}`,
    `Message-ID: <${crypto.randomBytes(16).toString("hex")}@auto-schrottplatz.de>`,
    "MIME-Version: 1.0",
    `Content-Type: multipart/related; type="multipart/alternative"; boundary="${g1}"`
  ];
  return { betreff, roh: kopfzeilen.join("\r\n") + "\r\n\r\n" + teile.join("\r\n") };
}

// Kleiner SMTP-Versand ohne Zusatzpaket.
function sendeSmtp({ host, port, user, pass, von, an, roh }) {
  return new Promise((fertig, abbruch) => {
    let socket, puffer = "", warten = null, erledigt = false;
    const ende = (fehler) => { if (erledigt) return; erledigt = true; try { socket.destroy(); } catch (e) {} fehler ? abbruch(fehler) : fertig(); };
    const zeit = setTimeout(() => ende(new Error("SMTP: Zeitüberschreitung")), 20000);
    const beiDaten = (stueck) => {
      puffer += stueck.toString("utf8");
      const zeilen = puffer.split("\r\n");
      for (let i = 0; i < zeilen.length - 1; i++) {
        if (/^\d{3} /.test(zeilen[i])) {
          const antwort = zeilen.slice(0, i + 1).join("\n");
          puffer = zeilen.slice(i + 1).join("\r\n");
          const w = warten; warten = null;
          if (w) w(antwort);
          return;
        }
      }
    };
    const lies = () => new Promise((r) => { warten = r; if (puffer) beiDaten(Buffer.alloc(0)); });
    const befehl = async (text, erwartet) => {
      if (text != null) socket.write(text + "\r\n");
      const antwort = await lies();
      if (!antwort.startsWith(String(erwartet))) throw new Error("SMTP: unerwartete Antwort " + antwort.slice(0, 120));
      return antwort;
    };
    const binde = (s) => { socket = s; s.on("data", beiDaten); s.on("error", ende); };
    const ablauf = async () => {
      if (port === 465) {
        await befehl(null, 220);
        await befehl("EHLO auto-schrottplatz.de", 250);
      } else {
        await befehl(null, 220);
        await befehl("EHLO auto-schrottplatz.de", 250);
        await befehl("STARTTLS", 220);
        const klar = socket; klar.removeAllListeners("data");
        await new Promise((ok) => binde(tls.connect({ socket: klar, servername: host }, ok)));
        await befehl("EHLO auto-schrottplatz.de", 250);
      }
      await befehl("AUTH LOGIN", 334);
      await befehl(Buffer.from(user).toString("base64"), 334);
      await befehl(Buffer.from(pass).toString("base64"), 235);
      await befehl(`MAIL FROM:<${von}>`, 250);
      await befehl(`RCPT TO:<${an}>`, 250);
      await befehl("DATA", 354);
      await befehl(roh.replace(/\r\n\./g, "\r\n..") + "\r\n.", 250);
      socket.write("QUIT\r\n");
    };
    const start = () => ablauf().then(() => { clearTimeout(zeit); ende(); }, (f) => { clearTimeout(zeit); ende(f); });
    if (port === 465) binde(tls.connect({ host, port, servername: host }, start));
    else binde(net.connect({ host, port }, start));
  });
}

exports.handler = async (event) => {
  try {
    const payload = (JSON.parse(event.body || "{}").payload) || {};
    if (payload.form_name && payload.form_name !== "anfrage") return { statusCode: 200, body: "anderes Formular" };
    const daten = payload.data || {};
    const user = process.env.SMTP_USER, pass = process.env.SMTP_PASS;
    if (!user || !pass) { console.log("SMTP_USER oder SMTP_PASS fehlt, keine Mail verschickt."); return { statusCode: 200, body: "nicht eingerichtet" }; }
    const fotoLinks = fotoAdressen(daten);
    const fotos = await ladeFotos(fotoLinks);
    const an = process.env.MAIL_TO || "verschrotter@mail.de";
    const mail = baueMail({ von: user, an, daten, fotos, fotoLinks });
    await sendeSmtp({
      host: process.env.SMTP_HOST || "smtp.webspace.bz",
      port: Number(process.env.SMTP_PORT || 465),
      user, pass, von: user, an, roh: mail.roh
    });
    console.log(`Mail verschickt: "${mail.betreff}", ${fotos.length} Foto(s).`);
    return { statusCode: 200, body: "ok" };
  } catch (fehler) {
    console.log("Benachrichtigung fehlgeschlagen:", fehler.message);
    return { statusCode: 200, body: "fehler" };
  }
};

exports._test = { baueMail, fotoAdressen, sendeSmtp };
