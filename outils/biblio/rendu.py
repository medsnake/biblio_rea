"""Génération du site statique à partir du contenu validé."""

from __future__ import annotations

import datetime as dt
import html
import json
import re
import shutil
from email.utils import format_datetime
from pathlib import Path

import markdown
from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import calculs, exports, tableau
from .chargement import RENVOI_PDF, Article, Numero

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]

# Renvois vers le PDF : [[p4]] page 4, [[T2]] tableau 2, [[F1]] figure 1, [[S3]] supplément p. 3
RENVOI = re.compile(r"\[\[(p|T|F|S)\s?(\d+[a-z]?)\]\]")
LIBELLE_RENVOI = {"p": ("p.", "Page {} du PDF"), "T": ("Tab.", "Tableau {}"),
                  "F": ("Fig.", "Figure {}"), "S": ("Suppl.", "Supplément, page {}")}


# ── Filtres d'affichage ──────────────────────────────────────────────

def nombre_fr(x) -> str:
    if x is None:
        return ""
    if isinstance(x, str):
        return x.replace(".", ",")
    if isinstance(x, float) and x.is_integer() and abs(x) >= 1:
        return f"{x:.1f}".replace(".", ",")
    return format(x, "g").replace(".", ",").replace("-", "−")


def p_fr(p) -> str:
    if p is None:
        return ""
    if isinstance(p, str):
        return "p " + p.replace(".", ",")
    if p < 0.001:
        return "p < 0,001"
    return "p = " + nombre_fr(p)


def pourcent(x: float, dec: int = 1) -> str:
    return f"{100 * x:.{dec}f}".replace(".", ",").replace("-", "−") + " %"


def date_fr(d) -> str:
    if not isinstance(d, dt.date):
        return str(d or "")
    return f"{d.day} {MOIS[d.month - 1]} {d.year}"


def initiales(nom) -> str:
    """« Loïc Ragot-Cosnefroy » → « LRC ». Un sigle déjà court est rendu tel quel."""
    nom = str(nom or "").strip()
    if not nom or (nom.isupper() and " " not in nom):
        return nom
    return "".join(m[0].upper() for m in re.split(r"[\s\-]+", nom) if m)


def date_courte(d) -> str:
    return f"{d:%d/%m/%Y}" if isinstance(d, dt.date) else str(d or "")


def corps_html(texte: str) -> str:
    def remplace(m):
        court, long_ = LIBELLE_RENVOI[m.group(1)]
        return (f'<span class="renvoi" title="{long_.format(m.group(2))}">'
                f'{court}&nbsp;{m.group(2)}</span>')
    html_ = markdown.markdown(RENVOI.sub(remplace, texte),
                              extensions=["extra", "sane_lists"], output_format="html")
    # Les titres du corps deviennent des h3 (le h1/h2 sont réservés à la page)
    html_ = re.sub(r"<(/?)h2>", r"<\1h3>", html_)
    return html_


def texte_brut(html_: str) -> str:
    sans = re.sub(r"<[^>]+>", " ", html_)
    return re.sub(r"\s+", " ", html.unescape(sans)).strip()


# ── Construction ─────────────────────────────────────────────────────

class Constructeur:
    def __init__(self, racine: Path, sortie: Path, site: dict, vocab: dict,
                 articles: list[Article], numeros: list[Numero], brouillons: bool,
                 colonnes_tableau: dict | None = None):
        self.racine = racine
        if colonnes_tableau is None:
            from .chargement import charger_yaml
            colonnes_tableau = charger_yaml(racine / "config" / "tableau.yml").get("colonnes") or {}
        self.colonnes_tableau = colonnes_tableau
        self.sortie = sortie
        self.site = site
        self.vocab = {k: {str(c): v for c, v in (d or {}).items()} for k, d in vocab.items()}
        self.brouillons = brouillons
        visibles = [a for a in articles if brouillons or a.publie]
        self.articles = sorted(visibles, key=self._cle_tri, reverse=True)
        self.par_id = {a.id: a for a in self.articles}
        self.numeros = []
        for n in numeros:
            ids = [i for i in n.articles if i in self.par_id]
            if ids:
                n.articles = ids
                self.numeros.append(n)
        gabarits = racine / "outils" / "gabarits"
        self.env = Environment(loader=FileSystemLoader(gabarits),
                               autoescape=select_autoescape(["html", "xml"]),
                               trim_blocks=True, lstrip_blocks=True)
        self.env.filters.update(initiales=initiales, nombre=nombre_fr, p=p_fr, pourcent=pourcent,
                                date_fr=date_fr, date_courte=date_courte)
        self.env.globals.update(volume_pages=exports.volume_pages, site=site, vocab=self.vocab, mode_brouillon=brouillons,
                                annee_courante=dt.date.today().year)

    @staticmethod
    def _cle_tri(a: Article):
        d = a["date_publication"]
        return (a.numero or "", d.isoformat() if isinstance(d, dt.date) else "")

    def url_absolue(self, chemin: str) -> str:
        return self.site.get("url", "").rstrip("/") + "/" + chemin

    def ecrire(self, chemin_relatif: str, contenu: str):
        cible = self.sortie / chemin_relatif
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(contenu, encoding="utf-8", newline="")

    def page(self, gabarit: str, chemin_relatif: str, **ctx):
        profondeur = chemin_relatif.count("/")
        ctx.setdefault("racine", "../" * profondeur)
        ctx.setdefault("chemin", chemin_relatif)
        self.ecrire(chemin_relatif, self.env.get_template(gabarit).render(**ctx))

    # Données calculées par article
    def enrichir(self, a: Article) -> dict:
        f = a.fiche
        # Les renvois au PDF ne servent qu'à la relecture : jamais affichés pour un article publié.
        corps = corps_html(RENVOI_PDF.sub("", a.corps) if a.publie else a.corps)
        calc = {}
        eff = f.get("effectifs")
        if eff:
            ei, ni = eff["intervention"]["evenements"], eff["intervention"]["n"]
            ec, nc = eff["controle"]["evenements"], eff["controle"]["n"]
            calc["diff"] = calculs.difference_risque(ei, ni, ec, nc)
            calc["fragilite"] = calculs.indice_fragilite(ei, ni, ec, nc)
            calc["effectifs"] = (ei, ni, ec, nc)
        numero = next((n for n in self.numeros if a.id in n.articles), None)
        return {"a": a, "f": f, "corps": corps, "calc": calc, "numero": numero,
                "url": f"articles/{a.id}.html",
                "lien_editeur": f"https://doi.org/{f['doi']}" if f.get("doi")
                else (f"https://pubmed.ncbi.nlm.nih.gov/{f['pmid']}/" if f.get("pmid") else None)}

    @staticmethod
    def json_sur(obj) -> str:
        """JSON insérable dans une balise <script> sans risque de la refermer."""
        return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

    def note_zotero(self, e: dict) -> str:
        f = e["f"]
        signature = (f"Relu et validé par {initiales(f['relecteur'])}, le {date_courte(f['date_relecture'])}."
                     if e["a"].publie else "BROUILLON IA, NON RELU.")
        morceaux = [f"<h1>Réathèque — {html.escape(f['titre_fr'])}</h1>",
                    f"<p><b>Verdict.</b> {html.escape(f['verdict'])}</p>",
                    f"<p><b>Take-home.</b> {html.escape(f['take_home'])}</p>",
                    e["corps"]]
        if f.get("avis_relecteur"):
            morceaux.append(f"<h3>Avis du relecteur</h3><p>{html.escape(f['avis_relecteur'])}</p>")
        morceaux.append(f"<p><i>{signature} Généré par IA ({html.escape(f.get('genere_par') or 'non précisé')}). "
                        f"Fiche en ligne : {self.url_absolue(e['url'])}</i></p>")
        return "".join(morceaux)

    def item_zotero(self, e: dict) -> dict:
        """Article au format de l'API Zotero, plus la note (résumé) à rattacher."""
        f = e["f"]
        vp = exports.volume_pages(f)
        d = f.get("date_publication")
        item = {
            "itemType": "journalArticle",
            "title": f.get("titre_original") or f["titre_fr"],
            "publicationTitle": f.get("revue") or "",
            "date": d.isoformat() if isinstance(d, dt.date) else str(f.get("annee") or ""),
            "creators": [{"creatorType": "author", "name": a} for a in (f.get("auteurs") or [])],
            "tags": [{"tag": "Réathèque"}],
        }
        if f.get("doi"):
            item["DOI"] = f["doi"]
            item["url"] = f"https://doi.org/{f['doi']}"
        else:
            item["url"] = self.url_absolue(e["url"])
        if vp:
            item["volume"] = vp["volume"]
            item["pages"] = vp["premiere"] + (f"-{vp['derniere']}" if vp["derniere"] else "")
        if f.get("pmid"):
            item["extra"] = f"PMID: {f['pmid']}"
        return {"id": e["a"].id, "item": item, "note": self.note_zotero(e)}

    def index_bibliotheque(self, enrichis: list[dict], avec_texte: bool) -> list[dict]:
        sortie = []
        for e in enrichis:
            f = e["f"]
            d = f.get("date_publication")
            item = {
                "id": e["a"].id, "url": e["url"], "titre": f["titre_fr"],
                "acronyme": f.get("acronyme") or "", "revue": f["revue"],
                "annee": f["annee"], "date": d.isoformat() if isinstance(d, dt.date) else "",
                "type": f["type_etude"], "domaines": f["domaines"], "resultat": f["resultat"],
                "biais": f.get("risque_biais") or "non-evalue",
                "statut": f["statut"],
                "verdict": f["verdict"], "take_home": f["take_home"], "n": f.get("n_inclus"),
                "numero": e["numero"].slug if e["numero"] else "", "doi": f.get("doi") or "",
            }
            if avec_texte:
                item["texte"] = " ".join(filter(None, [
                    f.get("population"), f.get("intervention"), f.get("comparateur"),
                    f.get("critere_principal"), f.get("avis_relecteur"), texte_brut(e["corps"])]))
            sortie.append(item)
        return sortie

    def construire(self) -> dict:
        if self.sortie.exists():
            shutil.rmtree(self.sortie)
        self.sortie.mkdir(parents=True)
        shutil.copytree(self.racine / "outils" / "statique", self.sortie / "statique")
        (self.sortie / ".nojekyll").write_text("")

        enrichis = [self.enrichir(a) for a in self.articles]
        par_id = {e["a"].id: e for e in enrichis}

        # Fiches article + exports
        ris_tous = []
        for e in enrichis:
            url_abs = self.url_absolue(e["url"])
            r = exports.ris(e["a"], url_abs, self.note_zotero(e))
            ris_tous.append(r)
            self.ecrire(f"exports/{e['a'].id}.ris", r)
            self.ecrire(f"exports/{e['a'].id}.bib", exports.bibtex(e["a"], url_abs))
            self.page("article.html", e["url"], e=e, titre_page=e["f"]["titre_fr"],
                      zotero_json=self.json_sur(self.item_zotero(e)))
        self.ecrire("exports/bibliotheque.ris", "".join(ris_tous))

        # Tableau des articles publiés (copié dans donnees/ du dépôt par l'action de publication)
        self.ecrire("donnees/articles.csv",
                    tableau.tableau_csv(enrichis, self.colonnes_tableau, self.vocab, self.url_absolue))

        # Numéros
        for n in self.numeros:
            self.page("numero.html", f"numeros/{n.slug}.html", n=n,
                      items=[par_id[i] for i in n.articles], titre_page=n.titre)
        self.page("numeros.html", "numeros/index.html", numeros=self.numeros,
                  par_id=par_id, titre_page="Tous les numéros")

        # Accueil, bibliothèque, mon espace, à propos
        dernier = self.numeros[0] if self.numeros else None
        self.page("accueil.html", "index.html", n=dernier,
                  items=[par_id[i] for i in dernier.articles] if dernier else [],
                  autres=self.numeros[1:6], nb_articles=len(enrichis), titre_page=None)
        self.page("bibliotheque.html", "bibliotheque.html", titre_page="Bibliothèque",
                  donnees=self.json_sur(self.index_bibliotheque(enrichis, True)))
        self.page("ma-liste.html", "ma-liste.html", titre_page="Ma liste",
                  donnees=self.json_sur(self.index_bibliotheque(enrichis, False)))
        self.page("a-propos.html", "a-propos.html", titre_page="À propos")
        self.page("mentions-legales.html", "mentions-legales.html", titre_page="Mentions légales")
        self.page("abonnement.html", "abonnement.html", titre_page="Recevoir les résumés par mail")

        # Flux RSS des numéros (permet aussi un envoi par mail automatique)
        self.ecrire("flux.xml", self.env.get_template("flux.xml").render(
            numeros=self.numeros[:20], par_id=par_id, url_absolue=self.url_absolue,
            date_rss=lambda d: format_datetime(dt.datetime(d.year, d.month, d.day, 7, 0,
                                                           tzinfo=dt.timezone.utc))))
        return {"articles": len(enrichis), "numeros": len(self.numeros),
                "brouillons": sum(1 for a in self.articles if not a.publie)}
