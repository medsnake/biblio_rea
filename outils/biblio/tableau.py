"""Tableau des articles publiés (CSV), une ligne par article.

Les colonnes sont réglées dans config/tableau.yml ; les libellés des listes fermées
viennent de config/vocabulaire.yml. Rien n'est saisi à la main.
"""

from __future__ import annotations

import csv
import datetime as dt
import io

# Champs connus de la fiche (racine du chemin, avant un éventuel point).
CHAMPS_FICHE = {
    "id", "titre_fr", "titre_original", "acronyme", "revue", "annee", "reference",
    "date_publication", "doi", "pmid", "auteurs", "type_etude", "domaines",
    "financement_industriel", "insu", "zone_geographique", "nature_critere",
    "population", "intervention", "comparateur", "critere_principal", "n_inclus",
    "multicentrique", "effet", "effectifs", "resultat", "risque_biais", "acces",
    "verdict", "take_home", "statut", "relecteur", "date_relecture", "avis_relecteur",
    "genere_par", "position_recommandations",
}
COLONNES_CALCULEES = {"semaine", "lien", "nnt_nnh", "indice_fragilite"}
# Champ → liste fermée dont il affiche le libellé (par défaut : la liste du même nom).
# effet.mesure garde volontairement son sigle (RR, OR, HR…), plus lisible en tableau.
VOCABULAIRE_DU_CHAMP: dict[str, str | None] = {"effet.mesure": None}


def verifier_colonnes(colonnes: dict) -> list[str]:
    """Erreurs de config/tableau.yml, formulées pour l'éditeur."""
    if not isinstance(colonnes, dict) or not colonnes:
        return ["config/tableau.yml : la rubrique « colonnes » est vide ou mal écrite "
                "(une ligne « champ: En-tête » par colonne)."]
    erreurs = []
    for champ in colonnes:
        champ = str(champ)
        if champ not in COLONNES_CALCULEES and champ.split(".")[0] not in CHAMPS_FICHE:
            erreurs.append(
                f"config/tableau.yml : colonne « {champ} » inconnue. Utilise un champ de la "
                f"fiche (README, « Format d'un article ») ou une colonne calculée : "
                f"{', '.join(sorted(COLONNES_CALCULEES))}."
            )
    return erreurs


def _valeur_brute(fiche: dict, chemin: str):
    v = fiche
    for morceau in chemin.split("."):
        if not isinstance(v, dict):
            return None
        v = v.get(morceau)
    return v


def _format(v, libelles: dict | None) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "Oui" if v else "Non"
    if isinstance(v, list):
        return " ; ".join(_format(x, libelles) for x in v)
    if isinstance(v, (dt.date, dt.datetime)):
        return v.isoformat()
    if libelles is not None:
        return str(libelles.get(str(v), v))
    if isinstance(v, dict):
        return ""
    return str(v)


def _calculee(champ: str, e: dict, url_absolue) -> str:
    if champ == "semaine":
        return e["numero"].slug if e["numero"] else ""
    if champ == "lien":
        return url_absolue(e["url"])
    diff = e["calc"].get("diff")
    if champ == "nnt_nnh":
        if not diff or diff.nnt is None:
            return ""
        # Même arrondi que la fiche du site, avec l'IC (notation d'Altman si non significatif)
        return f"{diff.sens} {int(diff.nnt + 0.5)} ({diff.altman})"
    if champ == "indice_fragilite":
        frag = e["calc"].get("fragilite")
        if not frag or frag.valeur is None:
            return ""
        return f"{frag.valeur} (inverse)" if frag.inverse else str(frag.valeur)
    return ""


def tableau_csv(enrichis: list[dict], colonnes: dict, vocab: dict, url_absolue) -> str:
    """CSV (séparateur virgule, UTF-8) des articles publiés uniquement."""
    sortie = io.StringIO()
    w = csv.writer(sortie, lineterminator="\n")
    w.writerow([str(t) for t in colonnes.values()])
    for e in enrichis:
        if not e["a"].publie:
            continue
        ligne = []
        for champ in map(str, colonnes):
            if champ in COLONNES_CALCULEES:
                ligne.append(_calculee(champ, e, url_absolue))
                continue
            liste = VOCABULAIRE_DU_CHAMP.get(champ, champ)
            ligne.append(_format(_valeur_brute(e["f"], champ), vocab.get(liste) if liste else None))
        w.writerow(ligne)
    return sortie.getvalue()
