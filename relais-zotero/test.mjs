// Tests du relais (Node 20+ : `node relais-zotero/test.mjs`). Aucun appel réseau réel.
import assert from "node:assert/strict";
import relais, { signer, sceller, desceller, retourAutorise } from "./worker.js";

// 1. Signature : exemple officiel de la RFC 5849 (§ 1.2, demande de jeton temporaire).
const sig = await signer("POST", "https://photos.example.net/initiate", {
  oauth_consumer_key: "dpf43f3p2l4k3l03", oauth_signature_method: "HMAC-SHA1",
  oauth_timestamp: "137131200", oauth_nonce: "wIjqoS", oauth_callback: "http://printer.example.com/ready",
}, "kd94hf93k423kf44");
assert.equal(sig, "74KNZJeDHnMBp0EMJ9ZHt/XKycU=");

const env = { ZOTERO_CLE_CLIENT: "client", ZOTERO_SECRET_CLIENT: "secret", SITE_URL: "https://medsnake.github.io/biblio_rea" };

// 2. État scellé : aller-retour, et refus d'un état falsifié.
const s = await sceller(env, { a: 1 });
assert.deepEqual(await desceller(env, s), { a: 1 });
await assert.rejects(desceller({ ...env, ZOTERO_SECRET_CLIENT: "autre" }, s));

// 3. Pas de redirection ouverte.
assert.ok(retourAutorise(env, "https://medsnake.github.io/biblio_rea/articles/x.html"));
assert.ok(!retourAutorise(env, "https://medsnake.github.io/biblio_rea-pirate/x.html"));
assert.ok(!retourAutorise(env, "https://exemple.com/biblio_rea/x.html"));
assert.ok(!retourAutorise(env, "javascript:alert(1)"));

// 4. Parcours complet avec un faux Zotero.
const vraiFetch = globalThis.fetch;
const appels = [];
globalThis.fetch = async (url, opts) => {
  appels.push({ url, auth: opts.headers.Authorization });
  if (url.endsWith("/oauth/request")) return new Response("oauth_token=TMP&oauth_token_secret=TMPSEC&oauth_callback_confirmed=true");
  if (url.endsWith("/oauth/access")) return new Response("oauth_token=CLE123&oauth_token_secret=CLE123&userID=4242&username=loic");
  return new Response("?", { status: 500 });
};
const fiche = "https://medsnake.github.io/biblio_rea/articles/2026-x.html";
const r1 = await relais.fetch(new Request("https://relais.example.workers.dev/connexion?retour=" + encodeURIComponent(fiche)), env);
assert.equal(r1.status, 302);
const versZotero = new URL(r1.headers.get("Location"));
assert.equal(versZotero.origin + versZotero.pathname, "https://www.zotero.org/oauth/authorize");
assert.equal(versZotero.searchParams.get("oauth_token"), "TMP");
assert.equal(versZotero.searchParams.get("write_access"), "1");
assert.equal(versZotero.searchParams.get("all_groups"), "none");
const cookie = r1.headers.get("Set-Cookie").split(";")[0];
const callback = /oauth_callback="([^"]+)"/.exec(appels[0].auth)[1];
const lien = new URL(decodeURIComponent(callback)).searchParams.get("lien");
assert.ok(lien);

// Zotero renvoie le lecteur sur /retour après « Accept ».
const r2 = await relais.fetch(new Request(
  `https://relais.example.workers.dev/retour?lien=${lien}&oauth_token=TMP&oauth_verifier=VERIF`,
  { headers: { Cookie: cookie } }), env);
assert.equal(r2.status, 302);
const final = r2.headers.get("Location");
assert.ok(final.startsWith(fiche + "#zotero="), final);
assert.deepEqual(JSON.parse(decodeURIComponent(final.split("#zotero=")[1])), { cle: "CLE123", id: 4242, nom: "loic" });
assert.match(appels[1].auth, /oauth_verifier="VERIF"/);

// Refus sur zotero.org (pas de verifier) → retour sur la fiche avec un message.
const r3 = await relais.fetch(new Request(
  `https://relais.example.workers.dev/retour?lien=${lien}&oauth_token=TMP`, { headers: { Cookie: cookie } }), env);
assert.equal(r3.headers.get("Location"), fiche + "#zotero-erreur=refus");

// Sans cookie (lien ouvert ailleurs) → message, pas de redirection.
const r4 = await relais.fetch(new Request(`https://relais.example.workers.dev/retour?lien=${lien}&oauth_token=TMP&oauth_verifier=V`), env);
assert.equal(r4.status, 400);

// Retour vers un autre site refusé.
const r5 = await relais.fetch(new Request("https://relais.example.workers.dev/connexion?retour=https%3A%2F%2Fpirate.example%2F"), env);
assert.equal(r5.status, 400);

globalThis.fetch = vraiFetch;
console.log("Relais Zotero : tous les tests passent.");
