#!/usr/bin/env python3
"""Construit le site dans le dossier _site/.

Usage :
    python construire.py               # site public : seuls les articles relus et signés
    python construire.py --brouillons  # prévisualisation éditeur : brouillons inclus
    python construire.py --verifier    # vérifie le contenu sans rien construire
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent
sys.path.insert(0, str(RACINE / "outils"))

from biblio.chargement import ErreurContenu, charger_contenu, charger_yaml  # noqa: E402
from biblio.rendu import Constructeur  # noqa: E402
from biblio.tableau import verifier_colonnes  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--brouillons", action="store_true", help="inclure les brouillons non relus")
    p.add_argument("--verifier", action="store_true", help="valider le contenu uniquement")
    p.add_argument("--sortie", default=str(RACINE / "_site"), help="dossier de sortie")
    args = p.parse_args(argv)

    site = charger_yaml(RACINE / "config" / "site.yml")
    vocab = charger_yaml(RACINE / "config" / "vocabulaire.yml")
    colonnes = charger_yaml(RACINE / "config" / "tableau.yml").get("colonnes")
    try:
        articles, numeros, avertissements = charger_contenu(RACINE, vocab)
        if erreurs_tableau := verifier_colonnes(colonnes):
            raise ErreurContenu(erreurs_tableau)
    except ErreurContenu as e:
        print("✗ Le contenu contient des erreurs à corriger :\n", file=sys.stderr)
        for err in e.erreurs:
            print("  •", err, file=sys.stderr)
        return 1
    for a in avertissements:
        print("  ⚠", a)

    nb_pub = sum(a.publie for a in articles)
    print(f"✓ Contenu valide : {len(articles)} article(s) dont {nb_pub} relu(s) et signé(s), "
          f"{len(numeros)} numéro(s).")
    if args.verifier:
        return 0

    bilan = Constructeur(RACINE, Path(args.sortie), site, vocab, articles, numeros,
                         brouillons=args.brouillons, colonnes_tableau=colonnes).construire()
    mode = "prévisualisation avec brouillons" if args.brouillons else "site public"
    print(f"✓ Site construit ({mode}) : {bilan['articles']} article(s), "
          f"{bilan['numeros']} numéro(s) → {args.sortie}")
    if not args.brouillons and bilan["articles"] == 0:
        print("  ℹ Aucun article n'est encore relu et signé : le site public est vide. "
              "Passe « statut: publie » et renseigne « relecteur » et « date_relecture ».")
    return 0


if __name__ == "__main__":
    sys.exit(main())
