"""Calculs déterministes faits à la publication (aucune IA).

- test exact de Fisher bilatéral (sans dépendance externe) ;
- indice de fragilité (Walsh 2014) et indice de fragilité inverse ;
- différence absolue de risque, NNT / NNH avec IC95 % (méthode de Wald,
  notation d'Altman quand l'intervalle de la différence contient 0).

Ces calculs portent sur les effectifs bruts : ils ne sont pas ajustés et ne
remplacent pas l'analyse des auteurs. Le site l'affiche explicitement.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

SEUIL_ALPHA = 0.05


def _hypergeom_pmf(k: int, ligne1: int, col1: int, total: int) -> float:
    return math.comb(col1, k) * math.comb(total - col1, ligne1 - k) / math.comb(total, ligne1)


def fisher_bilateral(a: int, b: int, c: int, d: int) -> float:
    """p bilatéral du test exact de Fisher pour le tableau [[a, b], [c, d]].

    a = événements bras 1, b = non-événements bras 1,
    c = événements bras 2, d = non-événements bras 2.
    """
    ligne1 = a + b
    col1 = a + c
    total = a + b + c + d
    k_min = max(0, ligne1 + col1 - total)
    k_max = min(ligne1, col1)
    p_obs = _hypergeom_pmf(a, ligne1, col1, total)
    p = 0.0
    for k in range(k_min, k_max + 1):
        pk = _hypergeom_pmf(k, ligne1, col1, total)
        if pk <= p_obs * (1 + 1e-7):
            p += pk
    return min(1.0, p)


@dataclass
class Fragilite:
    valeur: int | None
    inverse: bool          # True = indice de fragilité inverse (essai non significatif)
    p_initial: float
    explication: str


def indice_fragilite(ei: int, ni: int, ec: int, nc: int) -> Fragilite:
    """Indice de fragilité (si p < 0,05) ou indice inverse (si p ≥ 0,05)."""
    p0 = fisher_bilateral(ei, ni - ei, ec, nc - ec)

    if p0 < SEUIL_ALPHA:
        # Walsh : on ajoute des événements dans le bras qui en a le moins
        # jusqu'à perdre la significativité.
        if ei / ni <= ec / nc:
            e, n, autre_e, autre_n, bras = ei, ni, ec, nc, "intervention"
        else:
            e, n, autre_e, autre_n, bras = ec, nc, ei, ni, "contrôle"
        compte = 0
        while e < n:
            e += 1
            compte += 1
            p = fisher_bilateral(e, n - e, autre_e, autre_n - autre_e)
            if p >= SEUIL_ALPHA:
                return Fragilite(
                    compte, False, p0,
                    f"Il suffirait que {compte} patient(s) du bras {bras} passe(nt) "
                    f"de « sans événement » à « événement » pour que p dépasse 0,05.",
                )
        return Fragilite(None, False, p0, "Non calculable.")

    # Indice inverse : nombre minimal de changements de statut pour devenir
    # significatif, en éloignant les deux bras l'un de l'autre.
    meilleur: int | None = None
    if ei / ni >= ec / nc:
        haut = ("intervention", ei, ni)
        bas = ("contrôle", ec, nc)
    else:
        haut = ("contrôle", ec, nc)
        bas = ("intervention", ei, ni)
    # Stratégie 1 : ajouter des événements dans le bras au taux le plus haut
    _, e_h, n_h = haut
    _, e_b, n_b = bas
    compte, e = 0, e_h
    while e < n_h:
        e += 1
        compte += 1
        if fisher_bilateral(e, n_h - e, e_b, n_b - e_b) < SEUIL_ALPHA:
            meilleur = compte
            break
    # Stratégie 2 : retirer des événements dans le bras au taux le plus bas
    compte, e = 0, e_b
    while e > 0:
        e -= 1
        compte += 1
        if meilleur is not None and compte >= meilleur:
            break
        if fisher_bilateral(e_h, n_h - e_h, e, n_b - e) < SEUIL_ALPHA:
            meilleur = compte
            break
    if meilleur is None:
        return Fragilite(None, True, p0, "Non calculable.")
    return Fragilite(
        meilleur, True, p0,
        f"Il faudrait que {meilleur} patient(s) change(nt) de statut pour que la "
        f"différence devienne significative (p < 0,05).",
    )


@dataclass
class DifferenceRisque:
    risque_i: float
    risque_c: float
    diff: float            # risque contrôle − risque intervention (positif = bénéfice)
    ic_bas: float
    ic_haut: float
    nnt: float | None      # NNT si bénéfice, NNH si nuisance (signe dans `sens`)
    sens: str              # "NNT" ou "NNH"
    significatif: bool
    altman: str            # libellé de l'IC du NNT


def difference_risque(ei: int, ni: int, ec: int, nc: int) -> DifferenceRisque:
    ri, rc = ei / ni, ec / nc
    diff = rc - ri
    se = math.sqrt(ri * (1 - ri) / ni + rc * (1 - rc) / nc)
    bas, haut = diff - 1.96 * se, diff + 1.96 * se
    sens = "NNT" if diff > 0 else "NNH"
    nnt = (1 / abs(diff)) if diff != 0 else None
    significatif = (bas > 0) or (haut < 0)

    def arrondi_sup(x: float) -> int:
        return math.ceil(abs(1 / x)) if x != 0 else 0

    if significatif:
        b, h = sorted((arrondi_sup(bas), arrondi_sup(haut)))
        altman = f"IC95 % {b} à {h}"
    else:
        # Notation d'Altman : l'IC passe par l'infini
        nntb = arrondi_sup(haut) if haut > 0 else None
        nnth = arrondi_sup(bas) if bas < 0 else None
        morceaux = []
        if nntb:
            morceaux.append(f"NNT {nntb}")
        morceaux.append("∞")
        if nnth:
            morceaux.append(f"NNH {nnth}")
        altman = "IC95 % " + " → ".join(morceaux)
    return DifferenceRisque(ri, rc, diff, bas, haut, nnt, sens, significatif, altman)
