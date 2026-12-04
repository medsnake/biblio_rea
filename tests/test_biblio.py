"""Tests du générateur : calculs, validation et construction."""
import shutil
import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "outils"))

from biblio import calculs  # noqa: E402
from biblio.chargement import ErreurContenu, charger_contenu, charger_yaml, lire_article, valider_article  # noqa: E402
from biblio.rendu import Constructeur  # noqa: E402

VOCAB = charger_yaml(RACINE / "config" / "vocabulaire.yml")


def test_fisher_valeurs_de_reference():
    # Valeurs vérifiées avec scipy.stats.fisher_exact
    assert calculs.fisher_bilateral(10, 90, 25, 75) == pytest.approx(0.0085035714786, rel=1e-9)
    assert calculs.fisher_bilateral(35, 79, 36, 80) == pytest.approx(1.0)


def test_indice_de_fragilite():
    fr = calculs.indice_fragilite(10, 100, 25, 100)
    assert fr.valeur == 4 and not fr.inverse
    inv = calculs.indice_fragilite(35, 114, 36, 116)
    assert inv.inverse and inv.valeur is not None


def test_nnt():
    d = calculs.difference_risque(10, 100, 25, 100)
    assert d.sens == "NNT" and d.significatif
    assert round(d.nnt, 2) == pytest.approx(6.67, abs=0.01)


# Les tests marqués « contenu » vérifient les articles du dépôt : ils sont ignorés dans une copie
# vierge (contenu/ vide), comme la copie locale de Loïc.
contenu = pytest.mark.skipif(not any((RACINE / "contenu" / "articles").glob("*.md")),
                             reason="copie sans articles (contenu/ vide)")


@contenu
def test_contenu_du_depot_valide():
    articles, numeros, _ = charger_contenu(RACINE, VOCAB)
    assert articles and numeros


def _article(tmp_path, entete, nom="essai.md"):
    p = tmp_path / nom
    p.write_text(f"---\n{entete}\n---\n\nCorps.\n", encoding="utf-8")
    return lire_article(p)


ENTETE_OK = """id: essai
titre_fr: Titre
revue: NEJM
annee: 2026
type_etude: rct-petit
domaines: [sepsis]
financement_industriel: non
insu: double-aveugle
zone_geographique: europe
nature_critere: mortalite
resultat: negatif
acces: texte-integral
verdict: Verdict.
take_home: Take-home.
statut: brouillon
doi: 10.1/x"""


def test_article_valide(tmp_path):
    erreurs, _ = valider_article(_article(tmp_path, ENTETE_OK), VOCAB)
    assert erreurs == []


def test_vocabulaire_ferme(tmp_path):
    a = _article(tmp_path, ENTETE_OK.replace("[sepsis]", "[sepsis-grave]"))
    erreurs, _ = valider_article(a, VOCAB)
    assert any("sepsis-grave" in e for e in erreurs)


def test_libelles_courts_des_domaines():
    # domaines_court ne doit contenir que des clés existantes de domaines
    inconnus = set(VOCAB.get("domaines_court") or {}) - set(VOCAB["domaines"])
    assert not inconnus, f"Clés de domaines_court absentes de domaines : {inconnus}"


def test_publication_exige_une_signature(tmp_path):
    a = _article(tmp_path, ENTETE_OK.replace("statut: brouillon", "statut: publie"))
    erreurs, _ = valider_article(a, VOCAB)
    assert any("relecteur" in e for e in erreurs)


def test_effet_hors_ic(tmp_path):
    a = _article(tmp_path, ENTETE_OK + "\neffet: {mesure: OR, valeur: 2.5, ic_bas: 0.5, ic_haut: 1.7}")
    erreurs, _ = valider_article(a, VOCAB)
    assert any("IC" in e for e in erreurs)


@contenu
def test_site_public_exclut_les_brouillons(tmp_path):
    site = charger_yaml(RACINE / "config" / "site.yml")
    articles, numeros, _ = charger_contenu(RACINE, VOCAB)
    sortie = tmp_path / "site"
    Constructeur(RACINE, sortie, site, VOCAB, articles, numeros, brouillons=False).construire()
    publies = {a.id for a in articles if a.publie}
    pages = {p.stem for p in (sortie / "articles").glob("*.html")} if (sortie / "articles").exists() else set()
    assert pages == publies


@contenu
def test_apercu_inclut_les_brouillons(tmp_path):
    site = charger_yaml(RACINE / "config" / "site.yml")
    articles, numeros, _ = charger_contenu(RACINE, VOCAB)
    sortie = tmp_path / "apercu"
    Constructeur(RACINE, sortie, site, VOCAB, articles, numeros, brouillons=True).construire()
    assert len(list((sortie / "articles").glob("*.html"))) == len(articles)
    ris = (sortie / "exports" / f"{articles[0].id}.ris").read_text(encoding="utf-8")
    assert ris.startswith("TY  - JOUR") and "N1  - " in ris


def test_dates_a_la_francaise(tmp_path):
    entete = ENTETE_OK.replace("statut: brouillon", "statut: publie\nrelecteur: LRC\ndate_relecture: 28/11/2026")
    a = _article(tmp_path, entete)
    erreurs, _ = valider_article(a, VOCAB)
    assert erreurs == []
    import datetime as dt
    assert a.fiche["date_relecture"] == dt.date(2026, 11, 28)


def test_date_impossible_refusee(tmp_path):
    entete = ENTETE_OK.replace("statut: brouillon", "statut: publie\nrelecteur: LRC\ndate_relecture: 31/02/2026")
    erreurs, _ = valider_article(_article(tmp_path, entete), VOCAB)
    assert any("date_relecture" in e for e in erreurs)


def test_compteur_seulement_sur_le_site_public(tmp_path):
    site = charger_yaml(RACINE / "config" / "site.yml")
    articles, numeros, _ = charger_contenu(RACINE, VOCAB)
    pub, apercu = tmp_path / "pub", tmp_path / "apercu"
    Constructeur(RACINE, pub, site, VOCAB, articles, numeros, brouillons=False).construire()
    Constructeur(RACINE, apercu, site, VOCAB, articles, numeros, brouillons=True).construire()
    if site.get("goatcounter"):
        assert "goatcounter" in (pub / "index.html").read_text(encoding="utf-8")
    assert "goatcounter.com/count" not in (apercu / "index.html").read_text(encoding="utf-8")


def test_renvois_pdf_signales_et_masques_si_publie(tmp_path):
    from biblio.chargement import RENVOI_PDF
    corps = "Mortalité 18,0 % (p. 6) contre 18,4 % [[T2]], RR 0,97 (Tab. 3 ; p. 7)."
    assert RENVOI_PDF.sub("", corps) == "Mortalité 18,0 % contre 18,4 %, RR 0,97."
    entete = ENTETE_OK.replace("statut: brouillon", "statut: publie\nrelecteur: LRC\ndate_relecture: 28/11/2026")
    p = tmp_path / "essai.md"
    p.write_text(f"---\n{entete}\n---\n\n{corps}\n", encoding="utf-8")
    erreurs, avert = valider_article(lire_article(p), VOCAB)
    assert erreurs == [] and any("renvoi" in a for a in avert)


def test_nouveaux_champs_obligatoires_et_fermes(tmp_path):
    a = _article(tmp_path, ENTETE_OK.replace("insu: double-aveugle\n", ""))
    erreurs, _ = valider_article(a, VOCAB)
    assert any("insu" in e for e in erreurs)
    a = _article(tmp_path, ENTETE_OK.replace("zone_geographique: europe", "zone_geographique: lyon"))
    erreurs, _ = valider_article(a, VOCAB)
    assert any("lyon" in e for e in erreurs)


def test_colonnes_du_tableau_verifiees():
    from biblio.tableau import verifier_colonnes
    colonnes = charger_yaml(RACINE / "config" / "tableau.yml")["colonnes"]
    assert verifier_colonnes(colonnes) == []
    assert verifier_colonnes({"revue": "Revue", "champ_invente": "X"})


def test_tableau_publies_seulement_et_libelles(tmp_path):
    import csv
    entete = ENTETE_OK.replace("statut: brouillon", "statut: publie\nrelecteur: LRC\ndate_relecture: 28/11/2026")
    entete += "\neffet: {mesure: RR, valeur: 0.97, ic_bas: 0.81, ic_haut: 1.17}"
    entete += "\neffectifs: {intervention: {evenements: 182, n: 1009}, controle: {evenements: 186, n: 1011}}"
    (tmp_path / "contenu" / "articles").mkdir(parents=True)
    (tmp_path / "contenu" / "numeros").mkdir()
    (tmp_path / "contenu" / "articles" / "essai.md").write_text(f"---\n{entete}\n---\n\nCorps.\n", encoding="utf-8")
    brouillon = ENTETE_OK.replace("id: essai", "id: brouillon").replace("doi: 10.1/x", "doi: 10.1/y")
    (tmp_path / "contenu" / "articles" / "brouillon.md").write_text(f"---\n{brouillon}\n---\n\nCorps.\n", encoding="utf-8")
    shutil.copytree(RACINE / "outils", tmp_path / "outils")
    articles, numeros, _ = charger_contenu(tmp_path, VOCAB)
    sortie = tmp_path / "site"
    colonnes = {"titre_fr": "Titre", "type_etude": "Type", "domaines": "Domaines", "insu": "Insu",
                "effet.mesure": "Mesure", "effet.valeur": "Effet", "nnt_nnh": "NNT", "lien": "Lien"}
    site = {**charger_yaml(RACINE / "config" / "site.yml"), "url": "https://exemple.org/"}
    Constructeur(tmp_path, sortie, site, VOCAB, articles, numeros, brouillons=True,
                 colonnes_tableau=colonnes).construire()
    lignes = list(csv.DictReader((sortie / "donnees" / "articles.csv").open(encoding="utf-8")))
    assert len(lignes) == 1                      # le brouillon n'entre jamais dans le tableau
    l = lignes[0]
    assert l["Type"] == VOCAB["type_etude"]["rct-petit"]
    assert l["Insu"] == "Double aveugle" and l["Mesure"] == "RR" and l["Effet"] == "0.97"
    assert l["NNT"].startswith("NNT ") and "∞" in l["NNT"]
    assert l["Lien"] == "https://exemple.org/articles/essai.html"
