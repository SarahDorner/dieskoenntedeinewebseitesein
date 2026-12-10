// Zählt Klicks auf "Anrufen" und "WhatsApp" auf nrw-autoverwertung.de.
// Schreibt pro Klick genau eine Protokollzeile: Art (tel, whatsapp, teile-tel, teile-whatsapp) und Seite. Sonst nichts:
// keine IP-Adresse, kein Gerät, keine Telefonnummer. Auswertung über das Funktionsprotokoll bei Netlify.
const ARTEN = ["tel", "whatsapp", "teile-tel", "teile-whatsapp"]; // "teile-" = Nummer für Autoteile

exports.handler = async (event) => {
  const q = event.queryStringParameters || {};
  const art = ARTEN.includes(q.a) ? q.a : null;
  if (!art || !["POST", "GET"].includes(event.httpMethod)) return { statusCode: 204 };
  const herkunft = String((event.headers && (event.headers.referer || event.headers.origin)) || "");
  if (herkunft && !/^https:\/\/((www\.)?nrw-autoverwertung\.de|nrw-autoverwertung\.netlify\.app)(\/|$)/.test(herkunft)) return { statusCode: 204 };
  const seite = String(q.s || "/").replace(/[^a-zA-Z0-9\/_-]/g, "").slice(0, 60) || "/";
  console.log(`Klick: ${art} ${seite}`);
  return { statusCode: 204 };
};
