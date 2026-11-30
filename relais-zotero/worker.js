/**
 * Relais « Se connecter avec Zotero » pour Réathèque (Cloudflare Worker, offre gratuite).
 *
 * Pourquoi un relais ? Zotero délivre ses clés par OAuth 1.0a, et ses adresses OAuth refusent
 * les appels venant directement d'une page web (CORS). Ce petit programme fait l'échange à la
 * place du navigateur, puis renvoie le lecteur sur la fiche avec sa clé.
 *
 * Il ne stocke rien : pas de base de données, pas de journal des clés. La clé transite une fois
 * (Zotero → relais → navigateur du lecteur) et n'est ensuite gardée que dans ce navigateur.
 *
 * Variables à déclarer dans Cloudflare (Settings → Variables and Secrets) :
 *   ZOTERO_CLE_CLIENT     « Client Key » de l'application enregistrée sur zotero.org/oauth/apps
 *   ZOTERO_SECRET_CLIENT  « Client Secret » (type Secret)
 *   SITE_URL              adresse du site, sans barre finale (https://medsnake.github.io/biblio_rea).
 *                         Plusieurs adresses possibles, séparées par des virgules.
 *
 * Adresses :
 *   GET /connexion?retour=<url de la fiche>   lance la connexion (bouton « Ajouter à Zotero »)
 *   GET /retour?etat=…&oauth_token=…&oauth_verifier=…   appelée par Zotero après « Accept »
 */

const ZOTERO = {
  demande: "https://www.zotero.org/oauth/request",
  autorisation: "https://www.zotero.org/oauth/authorize",
  acces: "https://www.zotero.org/oauth/access",
};

// Droits demandés au lecteur sur la page de consentement de Zotero.
// write_access : créer l'article et sa note. notes_access : nécessaire pour écrire une note.
// Aucun accès aux groupes.
const DROITS = { library_access: "1", notes_access: "1", write_access: "1", all_groups: "none" };

const DUREE_ETAT_MS = 20 * 60 * 1000; // le lecteur a 20 minutes pour accepter sur zotero.org

// ── OAuth 1.0a (HMAC-SHA1) ──────────────────────────────────────────

/** Encodage RFC 3986 exigé par OAuth (encodeURIComponent laisse passer !'()*). */
export function pct(s) {
  return encodeURIComponent(String(s)).replace(/[!'()*]/g, (c) => "%" + c.charCodeAt(0).toString(16).toUpperCase());
}

function octetsEnBase64(octets) {
  let bin = "";
  for (const o of new Uint8Array(octets)) bin += String.fromCharCode(o);
  return btoa(bin);
}

/** Signature OAuth 1.0a HMAC-SHA1 d'une requête. `params` : paramètres oauth_* et du corps. */
export async function signer(methode, url, params, secretClient, secretJeton = "") {
  const normalises = Object.keys(params)
    .map((k) => [pct(k), pct(params[k])])
    .sort((a, b) => (a[0] === b[0] ? (a[1] < b[1] ? -1 : 1) : a[0] < b[0] ? -1 : 1))
    .map(([k, v]) => k + "=" + v)
    .join("&");
  const base = [methode.toUpperCase(), pct(url), pct(normalises)].join("&");
  const cle = await crypto.subtle.importKey(
    "raw", new TextEncoder().encode(pct(secretClient) + "&" + pct(secretJeton)),
    { name: "HMAC", hash: "SHA-1" }, false, ["sign"]);
  return octetsEnBase64(await crypto.subtle.sign("HMAC", cle, new TextEncoder().encode(base)));
}

function nonce() {
  const o = new Uint8Array(16);
  crypto.getRandomValues(o);
  return [...o].map((x) => x.toString(16).padStart(2, "0")).join("");
}

/** Requête OAuth signée (POST, paramètres dans l'en-tête Authorization). Renvoie la réponse décodée. */
async function appelOAuth(env, url, extra, secretJeton = "") {
  const params = {
    oauth_consumer_key: env.ZOTERO_CLE_CLIENT,
    oauth_nonce: nonce(),
    oauth_signature_method: "HMAC-SHA1",
    oauth_timestamp: String(Math.floor(Date.now() / 1000)),
    oauth_version: "1.0",
    ...extra,
  };
  params.oauth_signature = await signer("POST", url, params, env.ZOTERO_SECRET_CLIENT, secretJeton);
  const entete = "OAuth " + Object.keys(params).map((k) => `${pct(k)}="${pct(params[k])}"`).join(", ");
  const rep = await fetch(url, { method: "POST", headers: { Authorization: entete } });
  const texte = await rep.text();
  if (!rep.ok) throw new Error(`Zotero ${rep.status} : ${texte.slice(0, 200)}`);
  return Object.fromEntries(new URLSearchParams(texte));
}

// ── État scellé (chiffré) transporté dans l'adresse de retour : aucun stockage côté relais ──

function b64url(octets) {
  return octetsEnBase64(octets).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
function deB64url(s) {
  const bin = atob(s.replace(/-/g, "+").replace(/_/g, "/"));
  return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function cleSceau(env) {
  const brut = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("reatheque-sceau:" + env.ZOTERO_SECRET_CLIENT));
  return crypto.subtle.importKey("raw", brut, "AES-GCM", false, ["encrypt", "decrypt"]);
}
export async function sceller(env, objet) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const chiffre = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await cleSceau(env),
    new TextEncoder().encode(JSON.stringify(objet)));
  const tout = new Uint8Array(12 + chiffre.byteLength);
  tout.set(iv);
  tout.set(new Uint8Array(chiffre), 12);
  return b64url(tout);
}
export async function desceller(env, jeton) {
  const tout = deB64url(jeton);
  const clair = await crypto.subtle.decrypt({ name: "AES-GCM", iv: tout.slice(0, 12) }, await cleSceau(env), tout.slice(12));
  return JSON.parse(new TextDecoder().decode(clair));
}

// ── Routes ──────────────────────────────────────────────────────────

/** Le retour doit être une page du site déclaré dans SITE_URL (pas de redirection ouverte). */
export function retourAutorise(env, retour) {
  if (!retour) return false;
  let u;
  try { u = new URL(retour); } catch { return false; }
  if (u.protocol !== "https:" && u.hostname !== "localhost" && u.hostname !== "127.0.0.1") return false;
  const sansDiese = u.origin + u.pathname;
  return String(env.SITE_URL || "").split(",").map((s) => s.trim().replace(/\/+$/, "")).filter(Boolean)
    .some((site) => sansDiese === site || sansDiese.startsWith(site + "/"));
}

function rediriger(url) {
  return new Response(null, { status: 302, headers: { Location: url, "Cache-Control": "no-store", "Referrer-Policy": "no-referrer" } });
}
function versSite(retour, fragment) {
  return rediriger(retour.split("#")[0] + "#" + fragment);
}
function texte(message, statut = 400) {
  return new Response(message, { status: statut, headers: { "Content-Type": "text/plain; charset=utf-8" } });
}

async function connexion(requete, env, url) {
  const retour = url.searchParams.get("retour");
  if (!retourAutorise(env, retour)) return texte("Adresse de retour non autorisée.");
  try {
    // 1. Le relais obtient un jeton temporaire, puis envoie le lecteur sur la page de consentement
    //    de Zotero. Le secret de ce jeton et l'adresse de retour sont chiffrés dans un cookie limité
    //    au relais, le temps de l'aller-retour : rien n'est stocké côté serveur. Un identifiant
    //    aléatoire relie l'adresse de rappel à ce cookie.
    const lien = nonce();
    const callback = new URL("/retour", url.origin);
    callback.searchParams.set("lien", lien);
    const temp = await appelOAuth(env, ZOTERO.demande, { oauth_callback: callback.toString() });
    if (!temp.oauth_token || !temp.oauth_token_secret) throw new Error("jeton temporaire absent");
    const etat = await sceller(env, {
      r: retour, e: Date.now() + DUREE_ETAT_MS, t: temp.oauth_token, s: temp.oauth_token_secret, l: lien });
    const autoriser = new URL(ZOTERO.autorisation);
    autoriser.searchParams.set("oauth_token", temp.oauth_token);
    autoriser.searchParams.set("name", "Réathèque");
    for (const [k, v] of Object.entries(DROITS)) autoriser.searchParams.set(k, v);
    const rep = rediriger(autoriser.toString());
    rep.headers.append("Set-Cookie", `zotero_etat=${etat}; Path=/retour; Max-Age=${DUREE_ETAT_MS / 1000}; HttpOnly; Secure; SameSite=Lax`);
    return rep;
  } catch (e) {
    console.log("connexion :", e.message);
    return versSite(retour, "zotero-erreur=relais");
  }
}

function lireCookie(requete, nom) {
  const brut = requete.headers.get("Cookie") || "";
  for (const morceau of brut.split(";")) {
    const [k, ...v] = morceau.trim().split("=");
    if (k === nom) return v.join("=");
  }
  return null;
}

async function retourZotero(requete, env, url) {
  const scelle = lireCookie(requete, "zotero_etat");
  if (!scelle) return texte("Connexion expirée : revenez sur la fiche et cliquez à nouveau sur « Ajouter à Zotero ».");
  let etat;
  try { etat = await desceller(env, scelle); } catch { return texte("Connexion invalide : recommencez depuis la fiche."); }
  const effacer = "zotero_etat=; Path=/retour; Max-Age=0; HttpOnly; Secure; SameSite=Lax";
  const fin = (rep) => { rep.headers.append("Set-Cookie", effacer); return rep; };

  if (Date.now() > etat.e || !retourAutorise(env, etat.r)) return fin(texte("Connexion expirée : recommencez depuis la fiche."));
  const jeton = url.searchParams.get("oauth_token");
  const verif = url.searchParams.get("oauth_verifier");
  if (url.searchParams.get("lien") !== etat.l || jeton !== etat.t) return fin(versSite(etat.r, "zotero-erreur=etat"));
  if (!verif) return fin(versSite(etat.r, "zotero-erreur=refus"));
  try {
    // 2. Échange contre la clé définitive. Chez Zotero, le « token secret » final est la clé d'API.
    const acces = await appelOAuth(env, ZOTERO.acces, { oauth_token: jeton, oauth_verifier: verif }, etat.s);
    const cle = acces.oauth_token_secret || acces.oauth_token;
    if (!cle || !acces.userID) throw new Error("réponse d'accès incomplète");
    const compte = { cle, id: Number(acces.userID), nom: acces.username || "" };
    return fin(versSite(etat.r, "zotero=" + encodeURIComponent(JSON.stringify(compte))));
  } catch (e) {
    console.log("retour :", e.message);
    return fin(versSite(etat.r, "zotero-erreur=relais"));
  }
}

export default {
  async fetch(requete, env) {
    const url = new URL(requete.url);
    if (!env.ZOTERO_CLE_CLIENT || !env.ZOTERO_SECRET_CLIENT || !env.SITE_URL) {
      return texte("Relais non configuré : déclarer ZOTERO_CLE_CLIENT, ZOTERO_SECRET_CLIENT et SITE_URL.", 500);
    }
    if (requete.method !== "GET") return texte("Méthode non prise en charge.", 405);
    if (url.pathname === "/connexion") return connexion(requete, env, url);
    if (url.pathname === "/retour") return retourZotero(requete, env, url);
    if (url.pathname === "/") return texte("Relais Zotero de Réathèque : en service.", 200);
    return texte("Introuvable.", 404);
  },
};
