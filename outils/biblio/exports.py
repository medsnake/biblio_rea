"""Exports bibliographiques : RIS (Zotero, avec le résumé en note) et BibTeX."""

from __future__ import annotations

import re


def _titre(f: dict) -> str:
    return f.get("titre_original") or f.get("titre_fr") or ""


def volume_pages(f: dict) -> dict:
    """« 30:599 » ou « 335:1201-1210 » → {volume, premiere, derniere}."""
    m = re.match(r"\s*(\d+)\s*:\s*([\w–-]+)", str(f.get("reference") or ""))
    if not m:
        return {}
    pages = m.group(2).replace("–", "-")
    premiere, _, derniere = pages.partition("-")
    return {"volume": m.group(1), "premiere": premiere, "derniere": derniere}


def ris(article, url_article: str, note_texte: str) -> str:
    """Notice RIS. Zotero importe le champ N1 comme note attachée à l'article."""
    f = article.fiche
    lignes = ["TY  - JOUR", f"TI  - {_titre(f)}"]
    if f.get("titre_original") and f.get("titre_fr"):
        lignes.append(f"ST  - {f['titre_fr']}")
    lignes.append(f"T2  - {f.get('revue', '')}")
    lignes.append(f"JO  - {f.get('revue', '')}")
    for auteur in f.get("auteurs") or []:
        lignes.append(f"AU  - {auteur}")
    lignes.append(f"PY  - {f.get('annee', '')}")
    if f.get("date_publication"):
        lignes.append(f"DA  - {f['date_publication']:%Y/%m/%d}")
    ref = str(f.get("reference") or "")
    m = re.match(r"\s*(\d+)\s*:\s*([\w–-]+)", ref)
    if m:
        lignes.append(f"VL  - {m.group(1)}")
        pages = m.group(2).replace("–", "-")
        if "-" in pages:
            sp, ep = pages.split("-", 1)
            lignes += [f"SP  - {sp}", f"EP  - {ep}"]
        else:
            lignes.append(f"SP  - {pages}")
    if f.get("doi"):
        lignes.append(f"DO  - {f['doi']}")
    if f.get("pmid"):
        lignes.append(f"AN  - PMID:{f['pmid']}")
    lignes.append(f"UR  - {url_article}")
    lignes.append("LA  - en")
    lignes.append("KW  - Réathèque")
    # Une seule note, sans saut de ligne RIS parasite : Zotero accepte le HTML.
    lignes.append("N1  - " + note_texte.replace("\r", "").replace("\n", "<br/>"))
    lignes.append("ER  - ")
    return "\r\n".join(lignes) + "\r\n"


def _bib_echap(s: str) -> str:
    return (s or "").replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")


def bibtex(article, url_article: str) -> str:
    f = article.fiche
    cle = re.sub(r"[^A-Za-z0-9]", "", (f.get("acronyme") or f["id"]))[:30] + str(f.get("annee", ""))
    champs = {
        "title": _titre(f),
        "journal": f.get("revue"),
        "year": f.get("annee"),
        "doi": f.get("doi"),
        "url": url_article,
        "note": f"Résumé critique : {url_article}",
    }
    if f.get("auteurs"):
        champs["author"] = " and ".join(f["auteurs"])
    ref = str(f.get("reference") or "")
    m = re.match(r"\s*(\d+)\s*:\s*([\w–-]+)", ref)
    if m:
        champs["volume"] = m.group(1)
        champs["pages"] = m.group(2).replace("–", "--")
    corps = ",\n".join(f"  {k} = {{{_bib_echap(str(v))}}}" for k, v in champs.items() if v)
    return f"@article{{{cle},\n{corps}\n}}\n"
