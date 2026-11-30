"""Lecture et validation du contenu (articles Markdown + numéros YAML).

Toute erreur est formulée en français, avec le nom du fichier, pour que
l'éditeur puisse corriger sans lire le code.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

SEPARATEUR = re.compile(r"^---\s*$", re.MULTILINE)

# Renvois vers les pages du PDF. Ils servent à la relecture dans le doc de la semaine
# et ne doivent pas figurer dans un article publié (consignes/4-publication.md) :
# [[p4]] (notation du dépôt) ou (p. 4), (Tab. 2), (Fig. 1), (p. 8 ; p. 9) (notation du doc).
RENVOI_PDF = re.compile(
    r"[  ]?(?:\[\[(?:p|T|F|S)\s?\d+[a-z]?\]\]"
    r"|\((?:p\.|Tab\.|Fig\.|Suppl\.)\s?\d[^()]*\))"
)

CHAMPS_OBLIGATOIRES = [
    "id", "titre_fr", "revue", "annee", "type_etude", "domaines",
    "financement_industriel", "insu", "zone_geographique", "nature_critere",
    "resultat", "acces", "verdict", "take_home", "statut",
]
CHAMPS_VOCABULAIRE_SIMPLES = {
    "type_etude": "type_etude",
    "financement_industriel": "financement_industriel",
    "insu": "insu",
    "zone_geographique": "zone_geographique",
    "nature_critere": "nature_critere",
    "resultat": "resultat",
    "risque_biais": "risque_biais",
    "acces": "acces",
    "statut": "statut",
    "position_recommandations": "position_recommandations",
}


class ErreurContenu(Exception):
    """Levée quand le contenu ne passe pas la validation."""

    def __init__(self, erreurs: list[str]):
        self.erreurs = erreurs
        super().__init__("\n".join(erreurs))


@dataclass
class Article:
    fiche: dict
    corps: str
    chemin: Path
    numero: str | None = None   # date du numéro qui l'a publié

    @property
    def id(self) -> str:
        return self.fiche["id"]

    @property
    def publie(self) -> bool:
        return self.fiche.get("statut") == "publie"

    def __getitem__(self, cle):
        return self.fiche.get(cle)


@dataclass
class Numero:
    date: dt.date
    titre: str
    articles: list[str]
    edito: str = ""
    note: str = ""
    non_retenus: list[dict] = field(default_factory=list)
    chemin: Path | None = None

    @property
    def slug(self) -> str:
        return self.date.isoformat()


DATE_FR = re.compile(r"^\s*(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})\s*$")
CHAMPS_DATE = ("date_publication", "date_relecture", "date")


def normaliser_dates(d: dict) -> dict:
    """Accepte aussi les dates à la française (JJ/MM/AAAA) en plus de AAAA-MM-JJ."""
    for champ in CHAMPS_DATE:
        v = d.get(champ)
        if isinstance(v, str):
            m = DATE_FR.match(v)
            if m:
                try:
                    d[champ] = dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
                except ValueError:
                    pass  # date impossible (ex. 31/02) : la validation la signalera
            else:
                try:
                    d[champ] = dt.date.fromisoformat(v.strip())
                except ValueError:
                    pass
    return d


def charger_yaml(chemin: Path) -> dict:
    with chemin.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def lire_article(chemin: Path) -> Article:
    texte = chemin.read_text(encoding="utf-8")
    morceaux = SEPARATEUR.split(texte, maxsplit=2)
    if len(morceaux) < 3 or morceaux[0].strip():
        raise ErreurContenu([
            f"{chemin.name} : l'en-tête doit commencer par une ligne « --- » "
            f"et se terminer par une seconde ligne « --- »."
        ])
    try:
        fiche = normaliser_dates(yaml.safe_load(morceaux[1]) or {})
    except yaml.YAMLError as e:
        raise ErreurContenu([f"{chemin.name} : en-tête YAML illisible ({e})."]) from e
    return Article(fiche=fiche, corps=morceaux[2].strip(), chemin=chemin)


def _cles(vocabulaire: dict, champ: str) -> set[str]:
    return {str(k) for k in (vocabulaire.get(champ) or {})}


def valider_article(article: Article, vocabulaire: dict) -> tuple[list[str], list[str]]:
    """Renvoie (erreurs, avertissements)."""
    f = article.fiche
    nom = article.chemin.name
    erreurs: list[str] = []
    avert: list[str] = []

    for champ in CHAMPS_OBLIGATOIRES:
        if f.get(champ) in (None, "", []):
            erreurs.append(f"{nom} : le champ « {champ} » est obligatoire.")

    if f.get("id") and f["id"] != article.chemin.stem:
        erreurs.append(
            f"{nom} : l'id « {f['id']} » doit être identique au nom du fichier "
            f"(« {article.chemin.stem} »)."
        )

    for champ, liste in CHAMPS_VOCABULAIRE_SIMPLES.items():
        valeur = f.get(champ)
        if valeur in (None, ""):
            continue
        if str(valeur) not in _cles(vocabulaire, liste):
            erreurs.append(
                f"{nom} : « {champ}: {valeur} » n'est pas dans la liste fermée. "
                f"Valeurs possibles : {', '.join(sorted(_cles(vocabulaire, liste)))}."
            )

    domaines = f.get("domaines") or []
    if not isinstance(domaines, list):
        erreurs.append(f"{nom} : « domaines » doit être une liste, ex. [sepsis, rein].")
    else:
        for d in domaines:
            if str(d) not in _cles(vocabulaire, "domaines"):
                erreurs.append(
                    f"{nom} : domaine « {d} » inconnu. Ajoute-le dans "
                    f"config/vocabulaire.yml ou choisis une valeur existante."
                )

    effet = f.get("effet")
    if effet:
        if str(effet.get("mesure")) not in _cles(vocabulaire, "mesure_effet"):
            erreurs.append(f"{nom} : effet.mesure « {effet.get('mesure')} » inconnue.")
        v, b, h = effet.get("valeur"), effet.get("ic_bas"), effet.get("ic_haut")
        if None not in (v, b, h):
            try:
                if not (float(b) <= float(v) <= float(h)):
                    erreurs.append(
                        f"{nom} : l'effet {v} n'est pas compris dans son IC "
                        f"[{b} ; {h}] — faute de frappe ?"
                    )
            except (TypeError, ValueError):
                erreurs.append(f"{nom} : effet.valeur / ic_bas / ic_haut doivent être des nombres.")

    effectifs = f.get("effectifs")
    if effectifs:
        for bras in ("intervention", "controle"):
            b = effectifs.get(bras) or {}
            e, n = b.get("evenements"), b.get("n")
            if not isinstance(e, int) or not isinstance(n, int) or not (0 <= e <= n) or n == 0:
                erreurs.append(
                    f"{nom} : effectifs.{bras} doit contenir des entiers "
                    f"0 ≤ evenements ≤ n (reçu : {b})."
                )

    if f.get("statut") == "publie":
        if not f.get("relecteur"):
            erreurs.append(f"{nom} : un article publié doit avoir un « relecteur ».")
        if not isinstance(f.get("date_relecture"), dt.date):
            erreurs.append(
                f"{nom} : un article publié doit avoir une « date_relecture » "
                f"valide (JJ/MM/AAAA ou AAAA-MM-JJ)."
            )

    if f.get("statut") == "publie":
        renvois = RENVOI_PDF.findall(article.corps)
        if renvois:
            avert.append(
                f"{nom} : {len(renvois)} renvoi(s) au PDF dans un article publié "
                f"(ex. « {renvois[0].strip()} ») : à retirer du fichier ; "
                f"ils sont masqués automatiquement sur le site."
            )

    if not f.get("doi") and not f.get("pmid"):
        avert.append(f"{nom} : ni DOI ni PMID — le dédoublonnage et le lien éditeur seront impossibles.")
    if f.get("date_publication") and not isinstance(f["date_publication"], dt.date):
        erreurs.append(f"{nom} : « date_publication » doit être une date valide (JJ/MM/AAAA ou AAAA-MM-JJ).")

    return erreurs, avert


def charger_contenu(racine: Path, vocabulaire: dict) -> tuple[list[Article], list[Numero], list[str]]:
    """Charge et valide tout le contenu. Lève ErreurContenu si une erreur bloque."""
    erreurs: list[str] = []
    avert: list[str] = []
    articles: list[Article] = []

    for chemin in sorted((racine / "contenu" / "articles").glob("*.md")):
        try:
            art = lire_article(chemin)
        except ErreurContenu as e:
            erreurs.extend(e.erreurs)
            continue
        e, a = valider_article(art, vocabulaire)
        erreurs.extend(e)
        avert.extend(a)
        articles.append(art)

    par_id = {a.id: a for a in articles if a.fiche.get("id")}
    dois: dict[str, str] = {}
    for a in articles:
        doi = str(a["doi"] or "").lower()
        if doi:
            if doi in dois:
                erreurs.append(f"DOI en double : {a.chemin.name} et {dois[doi]}.")
            dois[doi] = a.chemin.name

    numeros: list[Numero] = []
    for chemin in sorted((racine / "contenu" / "numeros").glob("*.yml")):
        d = normaliser_dates(charger_yaml(chemin))
        if not isinstance(d.get("date"), dt.date):
            erreurs.append(f"{chemin.name} : « date » manquante ou pas au format AAAA-MM-JJ.")
            continue
        ids = d.get("articles") or []
        for i in ids:
            if i not in par_id:
                erreurs.append(f"{chemin.name} : l'article « {i} » n'existe pas dans contenu/articles.")
            elif par_id[i].numero and par_id[i].numero != d["date"].isoformat():
                erreurs.append(f"{chemin.name} : « {i} » figure déjà dans le numéro {par_id[i].numero}.")
            else:
                par_id[i].numero = d["date"].isoformat()
        numeros.append(Numero(
            date=d["date"], titre=d.get("titre") or f"Semaine du {d['date']:%d/%m/%Y}",
            articles=list(ids), edito=d.get("edito") or "", note=d.get("note") or "",
            non_retenus=d.get("non_retenus") or [], chemin=chemin,
        ))

    if erreurs:
        raise ErreurContenu(erreurs)
    numeros.sort(key=lambda n: n.date, reverse=True)
    return articles, numeros, avert
