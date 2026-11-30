/* Réathèque — code du navigateur.
 * Aucune IA, aucun serveur : recherche, filtres, liste de lecture et notes
 * fonctionnent entièrement dans le navigateur du lecteur.
 */
(function () {
  "use strict";

  // ── Stockage local (peut être indisponible : navigation privée, etc.) ──
  var CLE = { liste: "biblio:liste", lus: "biblio:lus", notes: "biblio:notes" };
  function lire(cle, defaut) {
    try {
      var v = window.localStorage.getItem(cle);
      return v ? JSON.parse(v) : defaut;
    } catch (e) { return defaut; }
  }
  function ecrire(cle, valeur) {
    try { window.localStorage.setItem(cle, JSON.stringify(valeur)); return true; }
    catch (e) { return false; }
  }
  function basculer(cle, id) {
    var l = lire(cle, []);
    var i = l.indexOf(id);
    if (i >= 0) l.splice(i, 1); else l.unshift(id);
    ecrire(cle, l);
    return i < 0;
  }

  // ── Boutons « À lire », « Lu » et notes, présents sur plusieurs pages ──
  function majBoutons() {
    var liste = lire(CLE.liste, []), lus = lire(CLE.lus, []);
    document.querySelectorAll(".js-liste").forEach(function (b) {
      var dedans = liste.indexOf(b.dataset.id) >= 0;
      b.setAttribute("aria-pressed", dedans);
      b.textContent = dedans ? "★ Dans ma liste" : "☆ À lire";
    });
    document.querySelectorAll(".js-lu").forEach(function (b) {
      var lu = lus.indexOf(b.dataset.id) >= 0;
      b.setAttribute("aria-pressed", lu);
      b.textContent = lu ? "✓ Lu" : "Marquer comme lu";
    });
  }
  function brancherBoutons(racine) {
    racine = racine || document;
    racine.querySelectorAll(".js-liste, .js-lu").forEach(function (b) {
      if (b.dataset.branche) return;      // éviter un double branchement
      b.dataset.branche = "1";
      var cle = b.classList.contains("js-liste") ? CLE.liste : CLE.lus;
      b.addEventListener("click", function () { basculer(cle, b.dataset.id); majBoutons(); });
    });
    majBoutons();
  }
  function brancherNotes() {
    var notes = lire(CLE.notes, {});
    document.querySelectorAll(".js-note").forEach(function (t) {
      t.value = notes[t.dataset.id] || "";
      var minuterie;
      t.addEventListener("input", function () {
        clearTimeout(minuterie);
        minuterie = setTimeout(function () {
          var n = lire(CLE.notes, {});
          if (t.value.trim()) n[t.dataset.id] = t.value; else delete n[t.dataset.id];
          ecrire(CLE.notes, n);
        }, 300);
      });
    });
  }

  // ── Outils ──
  function normaliser(s) {
    return (s || "").toString().normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  }
  function el(balise, attrs, enfants) {
    var n = document.createElement(balise);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "texte") n.textContent = attrs[k];
      else if (k === "classe") n.className = attrs[k];
      else n.setAttribute(k, attrs[k]);
    });
    (enfants || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }
  function donnees(id) {
    var n = document.getElementById(id);
    return n ? JSON.parse(n.textContent) : null;
  }
  function telecharger(nom, contenu, type) {
    var blob = new Blob([contenu], { type: type });
    var a = el("a", { href: URL.createObjectURL(blob), download: nom });
    document.body.appendChild(a); a.click(); a.remove();
  }

  var LIB_RES = { positif: "positif", negatif: "négatif", "non-conclusif": "non conclusif", descriptif: "descriptif" };

  // Même rendu que le gabarit _macros.html (item)
  function carte(a, racine, vocab) {
    var meta = el("p", { classe: "item-meta" });
    var morceaux = [
      vocab ? vocab.type_etude[a.type] : a.type,
      (vocab ? vocab.resultat[a.resultat] : LIB_RES[a.resultat]).toLowerCase()
    ];
    if (vocab && a.biais && a.biais !== "non-evalue") morceaux.push("biais " + vocab.risque_biais[a.biais].toLowerCase());
    morceaux.push(a.revue + " " + a.annee);
    if (a.n) morceaux.push("N = " + a.n);
    meta.textContent = morceaux.join(" · ");
    if (a.statut !== "publie") {
      meta.appendChild(document.createTextNode(" · "));
      meta.appendChild(el("span", { classe: "marque-brouillon", texte: "brouillon" }));
    }
    return el("li", { classe: "item" }, [
      meta,
      el("h3", { classe: "item-titre" }, [el("a", { href: racine + a.url, texte: a.titre })]),
      el("p", { classe: "item-verdict", texte: a.verdict }),
      el("button", { classe: "etoile js-liste", type: "button", "data-id": a.id, texte: "☆ À lire" })
    ]);
  }

  // ── Bibliothèque : recherche plein texte + filtres structurés ──
  function bibliotheque(racine) {
    var articles = donnees("donnees") || [];
    var vocab = donnees("vocabulaire") || {};
    articles.forEach(function (a) {
      a._titre = normaliser([a.titre, a.acronyme].join(" "));
      a._court = normaliser([a.verdict, a.take_home, a.revue, a.doi].join(" "));
      a._long = normaliser(a.texte);
    });

    var etat = { q: "", domaine: [], type: [], resultat: [], biais: [], revue: "", annee: "", tri: "date", liste: false };
    var champs = { domaine: "domaines", type: "type_etude", resultat: "resultat", biais: "risque_biais" };

    // Puces de filtres : seulement les valeurs présentes dans la bibliothèque
    Object.keys(champs).forEach(function (f) {
      var conteneur = document.getElementById("f-" + f);
      var presents = {};
      articles.forEach(function (a) {
        var v = f === "domaine" ? a.domaines : [f === "type" ? a.type : a[f]];
        v.forEach(function (x) { presents[x] = (presents[x] || 0) + 1; });
      });
      Object.keys(vocab[champs[f]] || {}).forEach(function (cle) {
        if (!presents[cle]) return;
        var b = el("button", { type: "button", classe: "puce", "data-f": f, "data-v": cle, "aria-pressed": "false" },
          [document.createTextNode(vocab[champs[f]][cle] + " "), el("span", { classe: "discret", texte: presents[cle] })]);
        b.addEventListener("click", function () {
          var l = etat[f], i = l.indexOf(cle);
          if (i >= 0) l.splice(i, 1); else l.push(cle);
          rendre();
        });
        conteneur.appendChild(b);
      });
      if (!conteneur.children.length) conteneur.closest("fieldset").hidden = true;
    });
    var revues = Array.from(new Set(articles.map(function (a) { return a.revue; }))).sort();
    revues.forEach(function (r) { document.getElementById("f-revue").appendChild(el("option", { value: r, texte: r })); });
    var annees = Array.from(new Set(articles.map(function (a) { return a.annee; }))).sort().reverse();
    annees.forEach(function (y) { document.getElementById("f-annee").appendChild(el("option", { value: y, texte: "≥ " + y })); });

    // État initial depuis l'adresse (#domaine=sepsis&q=...), pour les liens partageables
    new URLSearchParams(location.hash.slice(1)).forEach(function (v, k) {
      if (Array.isArray(etat[k])) etat[k] = v.split(",").filter(Boolean);
      else if (k === "liste") etat.liste = v === "1";
      else if (k in etat) etat[k] = v;
    });
    var q = document.getElementById("q");
    q.value = etat.q;
    ["revue", "annee", "tri"].forEach(function (k) {
      var s = document.getElementById("f-" + k);
      s.value = etat[k];
      s.addEventListener("change", function () { etat[k] = s.value; rendre(); });
    });
    var cbListe = document.getElementById("f-liste");
    cbListe.checked = etat.liste;
    cbListe.addEventListener("change", function () { etat.liste = cbListe.checked; rendre(); });
    var minuterie;
    q.addEventListener("input", function () {
      clearTimeout(minuterie);
      minuterie = setTimeout(function () { etat.q = q.value; rendre(); }, 120);
    });
    document.getElementById("raz").addEventListener("click", function () {
      etat = { q: "", domaine: [], type: [], resultat: [], biais: [], revue: "", annee: "", tri: "date", liste: false };
      q.value = ""; cbListe.checked = false;
      ["revue", "annee"].forEach(function (k) { document.getElementById("f-" + k).value = ""; });
      document.getElementById("f-tri").value = "date";
      rendre();
    });

    function score(a, mots) {
      var s = 0;
      for (var i = 0; i < mots.length; i++) {
        var m = mots[i], t = 0;
        if (a._titre.indexOf(m) >= 0) t += 5;
        if (a._court.indexOf(m) >= 0) t += 3;
        if (a._long.indexOf(m) >= 0) t += 1;
        if (!t) return 0;   // tous les mots doivent être présents
        s += t;
      }
      return s;
    }

    function rendre() {
      var mots = normaliser(etat.q).split(/\s+/).filter(Boolean);
      var liste = lire(CLE.liste, []);
      var res = [];
      articles.forEach(function (a) {
        if (etat.domaine.length && !etat.domaine.some(function (d) { return a.domaines.indexOf(d) >= 0; })) return;
        if (etat.type.length && etat.type.indexOf(a.type) < 0) return;
        if (etat.resultat.length && etat.resultat.indexOf(a.resultat) < 0) return;
        if (etat.biais.length && etat.biais.indexOf(a.biais) < 0) return;
        if (etat.revue && a.revue !== etat.revue) return;
        if (etat.annee && String(a.annee) < etat.annee) return;
        if (etat.liste && liste.indexOf(a.id) < 0) return;
        var s = mots.length ? score(a, mots) : 1;
        if (s) res.push({ a: a, s: s });
      });
      res.sort(function (x, y) {
        if (etat.tri === "pertinence" && mots.length && y.s !== x.s) return y.s - x.s;
        return (y.a.date || "").localeCompare(x.a.date || "");
      });

      document.querySelectorAll(".puce").forEach(function (b) {
        b.setAttribute("aria-pressed", etat[b.dataset.f].indexOf(b.dataset.v) >= 0);
      });
      var nbF = etat.domaine.length + etat.type.length + etat.resultat.length + etat.biais.length +
        (etat.revue ? 1 : 0) + (etat.annee ? 1 : 0) + (etat.liste ? 1 : 0);
      document.getElementById("nb-filtres").textContent = nbF ? "(" + nbF + " actif" + (nbF > 1 ? "s" : "") + ")" : "";
      document.getElementById("compteur").textContent =
        res.length + " article" + (res.length > 1 ? "s" : "") + " sur " + articles.length;

      var zone = document.getElementById("resultats");
      zone.textContent = "";
      if (!res.length) zone.appendChild(el("li", { classe: "vide", texte: "Aucun article ne correspond. Essayez d'enlever un filtre." }));
      res.forEach(function (r) { zone.appendChild(carte(r.a, racine, vocab)); });
      brancherBoutons(zone);

      // Adresse partageable
      var p = new URLSearchParams();
      Object.keys(etat).forEach(function (k) {
        var v = etat[k];
        if (Array.isArray(v) ? v.length : (v && !(k === "tri" && v === "date"))) p.set(k, Array.isArray(v) ? v.join(",") : (v === true ? "1" : v));
      });
      history.replaceState(null, "", p.toString() ? "#" + p.toString() : location.pathname);
    }
    rendre();
  }

  // ── Ma liste ──
  function ris(a, note) {
    var l = ["TY  - JOUR", "TI  - " + a.titre, "T2  - " + a.revue, "JO  - " + a.revue, "PY  - " + a.annee];
    if (a.doi) l.push("DO  - " + a.doi);
    l.push("UR  - " + new URL(a.url, document.baseURI).href);
    l.push("KW  - Réathèque");
    var n = "<p><b>Verdict.</b> " + a.verdict + "</p><p><b>Take-home.</b> " + a.take_home + "</p>";
    if (note) n += "<p><b>Ma note.</b> " + note.replace(/\n/g, "<br/>") + "</p>";
    l.push("N1  - " + n);
    l.push("ER  - ");
    return l.join("\r\n") + "\r\n";
  }

  function monEspace(racine) {
    var articles = donnees("donnees") || [];
    var parId = {};
    articles.forEach(function (a) { parId[a.id] = a; });

    function rendre() {
      var liste = lire(CLE.liste, []).filter(function (id) { return parId[id]; });
      var notes = lire(CLE.notes, {});
      var zl = document.getElementById("ma-liste");
      zl.textContent = "";
      document.getElementById("nb-liste").textContent = "(" + liste.length + ")";
      if (!liste.length) zl.appendChild(el("li", { classe: "vide", texte: "Votre liste est vide. Ajoutez des articles avec le bouton « ☆ À lire »." }));
      liste.forEach(function (id) { zl.appendChild(carte(parId[id], racine)); });
      brancherBoutons(zl);
      zl.querySelectorAll(".js-liste").forEach(function (b) { b.addEventListener("click", rendre); });

      var zn = document.getElementById("mes-notes");
      zn.textContent = "";
      var ids = Object.keys(notes).filter(function (id) { return parId[id]; });
      document.getElementById("nb-notes").textContent = "(" + ids.length + ")";
      if (!ids.length) zn.appendChild(el("p", { classe: "vide", texte: "Aucune note. Vous pouvez en écrire une en bas de chaque fiche article." }));
      ids.forEach(function (id) {
        zn.appendChild(el("div", { classe: "note-carte" }, [
          el("a", { href: racine + parId[id].url, texte: parId[id].titre }),
          el("p", { texte: notes[id] })
        ]));
      });
    }

    document.getElementById("export-ris").addEventListener("click", function () {
      var liste = lire(CLE.liste, []).filter(function (id) { return parId[id]; });
      if (!liste.length) { alert("Votre liste de lecture est vide."); return; }
      var notes = lire(CLE.notes, {});
      telecharger("reatheque-ma-liste.ris", liste.map(function (id) { return ris(parId[id], notes[id]); }).join(""), "application/x-research-info-systems");
    });
    document.getElementById("sauver").addEventListener("click", function () {
      var s = { version: 1, date: new Date().toISOString(), liste: lire(CLE.liste, []), lus: lire(CLE.lus, []), notes: lire(CLE.notes, {}) };
      telecharger("reatheque-ma-liste.json", JSON.stringify(s, null, 2), "application/json");
    });
    document.getElementById("restaurer").addEventListener("change", function (ev) {
      var f = ev.target.files[0];
      if (!f) return;
      f.text().then(function (t) {
        var s = JSON.parse(t);
        var union = function (a, b) { return Array.from(new Set((a || []).concat(b || []))); };
        ecrire(CLE.liste, union(lire(CLE.liste, []), s.liste));
        ecrire(CLE.lus, union(lire(CLE.lus, []), s.lus));
        ecrire(CLE.notes, Object.assign({}, s.notes || {}, lire(CLE.notes, {})));
        rendre();
      }).catch(function () { alert("Fichier illisible."); });
    });
    rendre();
  }

  // ── Bouton « Ajouter à Zotero » (API web de Zotero, clé du lecteur gardée dans son navigateur) ──
  // Avec un relais configuré (site.yml : zotero_relais), le premier clic envoie le lecteur sur
  // zotero.org pour autoriser Réathèque, puis le ramène ici avec sa clé : l'article est alors
  // ajouté automatiquement. Les clics suivants ajoutent directement. Sans relais, le lecteur
  // colle une clé créée à la main.
  var CLE_ZOTERO = "biblio:zotero", CLE_AJOUTES = "biblio:zotero-ajoutes", CLE_ATTENTE = "biblio:zotero-attente";
  function apiZotero(cle, chemin, options) {
    options = options || {};
    options.headers = Object.assign({ "Zotero-API-Key": cle, "Zotero-API-Version": "3" }, options.headers || {});
    return fetch("https://api.zotero.org" + chemin, options).then(function (r) {
      if (!r.ok) { var err = new Error("HTTP " + r.status); err.statut = r.status; throw err; }
      return r.json();
    });
  }
  function creerZotero(compte, objets) {
    return apiZotero(compte.cle, "/users/" + compte.id + "/items", {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(objets)
    }).then(function (rep) {
      var ok = rep.successful && rep.successful["0"];
      if (!ok) { var err = new Error("refus"); err.detail = rep.failed && rep.failed["0"] && rep.failed["0"].message; throw err; }
      return ok.key;
    });
  }
  function brancherZotero() {
    var bouton = document.querySelector(".js-zotero");
    var donneesZ = donnees("zotero-item");
    if (!bouton || !donneesZ) return;
    var panneau = document.getElementById("zotero-panneau");
    var etat = document.querySelector(".js-zotero-etat");
    var form = document.querySelector(".js-zotero-form");
    var relais = (bouton.dataset.relais || "").replace(/\/+$/, "");

    function oublierCompte() { try { localStorage.removeItem(CLE_ZOTERO); } catch (e) {} }
    function seConnecter() {
      // Mémorise l'article à ajouter au retour de zotero.org (30 min), puis part s'y connecter.
      ecrire(CLE_ATTENTE, { id: donneesZ.id, t: Date.now() });
      bouton.disabled = true;
      bouton.textContent = "Connexion à Zotero…";
      window.location.href = relais + "/connexion?retour=" + encodeURIComponent(window.location.href.split("#")[0]);
    }

    function dire(texte) { etat.textContent = texte; }
    function majEtat() {
      var compte = lire(CLE_ZOTERO, null);
      var deja = lire(CLE_AJOUTES, []).indexOf(donneesZ.id) >= 0;
      bouton.textContent = deja ? "✓ Dans Zotero" : "Ajouter à Zotero";
      bouton.setAttribute("aria-pressed", deja);
      etat.textContent = "";
      if (compte) {
        etat.appendChild(document.createTextNode("Zotero relié (" + compte.nom + "). "));
        var delier = el("a", { href: "#", texte: "Délier ce navigateur" });
        delier.addEventListener("click", function (ev) {
          ev.preventDefault();
          oublierCompte();
          majEtat();
        });
        etat.appendChild(delier);
      }
    }
    function ajouter(compte) {
      bouton.disabled = true;
      bouton.textContent = "Ajout en cours…";
      creerZotero(compte, [donneesZ.item]).then(function (cleParent) {
        return creerZotero(compte, [{ itemType: "note", parentItem: cleParent, note: donneesZ.note, tags: [] }]);
      }).then(function () {
        var l = lire(CLE_AJOUTES, []);
        if (l.indexOf(donneesZ.id) < 0) l.push(donneesZ.id);
        ecrire(CLE_AJOUTES, l);
        majEtat();
        dire("✓ Ajouté à votre bibliothèque Zotero, avec le résumé en note.");
      }).catch(function (e) {
        if (e.statut === 403 && relais) {
          oublierCompte();
          majEtat();
          dire("Zotero n'accepte plus l'accès de Réathèque (autorisation retirée ?). Cliquez à nouveau pour vous reconnecter.");
          return;
        }
        majEtat();
        if (e.statut === 403) dire("Zotero refuse la clé : elle doit autoriser l'écriture (Allow write access). Déliez puis reliez avec une nouvelle clé.");
        else dire("L'ajout a échoué (" + (e.detail || e.message) + "). Vérifiez la connexion puis réessayez.");
      }).then(function () { bouton.disabled = false; });
    }

    bouton.addEventListener("click", function () {
      var compte = lire(CLE_ZOTERO, null);
      if (!compte && relais) { seConnecter(); return; }
      if (!compte) { panneau.hidden = !panneau.hidden; if (!panneau.hidden) form.cle.focus(); return; }
      if (lire(CLE_AJOUTES, []).indexOf(donneesZ.id) >= 0) {
        dire("Déjà ajouté depuis ce navigateur. Recliquez dans les 5 secondes pour l'ajouter une nouvelle fois.");
        if (bouton.dataset.confirme) { delete bouton.dataset.confirme; ajouter(compte); return; }
        bouton.dataset.confirme = "1";
        setTimeout(function () { delete bouton.dataset.confirme; }, 5000);
        return;
      }
      ajouter(compte);
    });

    if (form) form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var cle = form.cle.value.trim();
      if (!cle) return;
      dire("Vérification de la clé…");
      apiZotero(cle, "/keys/current").then(function (k) {
        var acces = k.access && k.access.user;
        if (!acces || !acces.write) { dire("Cette clé ne permet pas d'écrire dans votre bibliothèque : cochez Allow write access en la créant."); return; }
        var compte = { cle: cle, id: k.userID, nom: k.username || ("utilisateur " + k.userID) };
        if (!ecrire(CLE_ZOTERO, compte)) { dire("Ce navigateur n'autorise pas l'enregistrement local (navigation privée ?)."); return; }
        form.reset();
        panneau.hidden = true;
        majEtat();
        ajouter(compte);
      }).catch(function () { dire("Clé non reconnue par Zotero. Vérifiez-la et réessayez."); });
    });

    majEtat();
    // Retour arrière depuis zotero.org : la page restaurée du cache garde un bouton grisé.
    window.addEventListener("pageshow", function (ev) { if (ev.persisted) { bouton.disabled = false; majEtat(); } });

    // Retour de zotero.org via le relais : #zotero={cle,id,nom} ou #zotero-erreur=…
    var diese = window.location.hash;
    if (/^#zotero(-erreur)?=/.test(diese)) {
      history.replaceState(null, "", window.location.pathname + window.location.search);
      var attente = lire(CLE_ATTENTE, null);
      try { localStorage.removeItem(CLE_ATTENTE); } catch (e) {}
      var enAttente = attente && attente.id === donneesZ.id && Date.now() - attente.t < 30 * 60 * 1000;
      if (diese.indexOf("#zotero=") === 0) {
        var compte;
        try { compte = JSON.parse(decodeURIComponent(diese.slice(8))); } catch (e) { compte = null; }
        if (compte && compte.cle && compte.id) {
          if (!compte.nom) compte.nom = "utilisateur " + compte.id;
          if (!ecrire(CLE_ZOTERO, compte)) { dire("Ce navigateur n'autorise pas l'enregistrement local (navigation privée ?)."); return; }
          majEtat();
          if (enAttente) ajouter(compte);
          else dire("Zotero relié. Cliquez sur « Ajouter à Zotero » pour enregistrer cet article.");
        } else dire("La connexion à Zotero a échoué. Réessayez.");
      } else if (diese.indexOf("refus") >= 0) {
        dire("Connexion à Zotero annulée : rien n'a été ajouté.");
      } else {
        dire("La connexion à Zotero a échoué. Réessayez dans un moment.");
      }
    }
  }

  // Branchement par défaut sur toutes les pages
  document.addEventListener("DOMContentLoaded", function () {
    brancherBoutons();
    brancherNotes();
    brancherZotero();
  });

  window.BiblioRea = { bibliotheque: bibliotheque, monEspace: monEspace };
})();
