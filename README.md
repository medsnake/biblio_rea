# Réathèque — bibliothèque critique de réanimation

Chaque semaine, cinq articles de réanimation adulte lus sur le texte intégral,
résumés de façon critique en français, relus et signés par un clinicien, puis
versés dans une bibliothèque consultable et filtrable.

Le site est **statique** : pas de serveur, pas de base de données, pas de compte
lecteur, **aucune IA à la consultation**. Le contenu est un dossier de fichiers
texte lisibles sans l'outil : si le site disparaît, la bibliothèque reste.

---

## Organisation du dépôt

```
config/
  site.yml            nom du site, adresse, avertissement, proxy universitaire
  vocabulaire.yml     listes fermées de la fiche (types d'étude, domaines…)
contenu/
  articles/           un fichier .md par article (fiche + résumé)
  numeros/            un fichier .yml par numéro hebdomadaire
outils/               le générateur (Python), les gabarits HTML, le CSS et le JS
tests/                vérifications automatiques
construire.py         construit le site dans _site/
.github/workflows/    publication automatique sur GitHub Pages
```

**Tu n'as jamais besoin d'ouvrir `outils/`.** Ton travail se limite à `contenu/`
et, de temps en temps, à `config/`.

---

## Le geste du relecteur : valider et signer un article

Un article arrive en **brouillon**. Il n'apparaît pas sur le site public tant
qu'il n'est pas signé. Pour le publier, ouvre son fichier dans
`contenu/articles/`, vérifie les chiffres contre le PDF, corrige si besoin,
puis modifie le bas de l'en-tête :

```yaml
risque_biais: modere          # faible / modere / eleve
statut: publie                # au lieu de brouillon
relecteur: Loïc Ragot-Cosnefroy
date_relecture: 30/11/2026      # ou 2026-11-30
avis_relecteur: >-
  Facultatif. Place de l'essai par rapport aux précédents et aux
  recommandations, applicabilité en France…
```

Sur github.com : ouvre le fichier → icône crayon (« Edit this file ») →
modifie → bouton vert **Commit changes**. Le site se met à jour tout seul en
1 à 2 minutes. Si un champ est faux (domaine inconnu, effet hors de son IC,
signature manquante), la publication est **refusée** et l'onglet *Actions*
du dépôt affiche le message d'erreur en français.

---

## Format d'un article

L'en-tête (entre les deux lignes `---`) est la **fiche structurée** ; ce qui
suit est la **critique complète** en Markdown (`## Titre de section`, listes
avec `-`).

| Champ | Obligatoire | Exemple / valeurs |
|---|---|---|
| `id` | oui | identique au nom du fichier, ex. `2026-cemvis-vitamine-c-sepsis` |
| `titre_fr`, `titre_original` | `titre_fr` oui | titre traduit ; titre anglais (utilisé pour Zotero) |
| `revue`, `annee`, `reference`, `date_publication` | revue, année | `Critical Care`, `2026`, `"30:599"`, `2026-08-24` |
| `doi`, `pmid`, `auteurs` | DOI ou PMID conseillé | `10.1186/…`, `[Calfee, McAuley]` |
| `type_etude` | oui | liste fermée : `rct-grand`, `rct-petit`, `meta-analyse`, `essai-emule`, `cohorte-prospective`… (étiquette descriptive, pas un niveau de preuve) |
| `domaines` | oui | liste fermée, plusieurs possibles : `[sepsis, rein]` |
| `population`, `intervention`, `comparateur`, `critere_principal` | non | texte libre court |
| `n_inclus`, `multicentrique` | non | `231`, `true` |
| `effet` | non | `{mesure: OR, libelle: "...", valeur: 0.99, ic_bas: 0.56, ic_haut: 1.74, p: 0.97}` |
| `effectifs` | non | événements / N par bras → calcul automatique du NNT et de l'indice de fragilité |
| `resultat` | oui | `positif`, `negatif`, `non-conclusif`, `descriptif` |
| `risque_biais` | non | `faible`, `modere`, `eleve`, `non-evalue` |
| `acces` | oui | `texte-integral` ou `abstract-seul` |
| `verdict`, `take_home` | oui | une ligne ; 1 à 2 phrases |
| `statut`, `relecteur`, `date_relecture`, `avis_relecteur` | statut oui | voir plus haut |
| `position_recommandations` | non | `conforte`, `nuance`, `contredit`, `non-couvert` |

Les nombres s'écrivent avec un **point** dans l'en-tête (`0.99`) ; le site les
affiche avec une virgule.

**Renvois vers le PDF.** Dans le texte, `[[p4]]` affiche « p. 4 », `[[T2]]`
« Tab. 2 », `[[F1]]` « Fig. 1 », `[[S3]]` « Suppl. 3 ». Ils servent à vérifier
chaque chiffre vite pendant la relecture.

**Modifier les listes fermées.** Tout se passe dans `config/vocabulaire.yml`
(ajouter un domaine = ajouter une ligne `cle: Libellé`).

---

## Format d'un numéro

`contenu/numeros/2026-11-23.yml` : date, titre, édito, ordre des articles,
articles repérés mais non retenus. Un numéro n'apparaît sur le site public que
s'il contient au moins un article signé.

---

## Ce que voit le lecteur

- **Semaine** : le dernier numéro, « La semaine en bref », une carte par article.
- **Fiche article** : verdict et take-home (15 s) → résumé critique
  (3 min) → NNT et indice de fragilité (repliés) → relecture signée.
  La fiche structurée (en-tête du fichier) **ne s'affiche pas** : elle sert
  uniquement à la recherche et aux filtres de la bibliothèque.
- **Bibliothèque** : recherche plein texte et filtres (domaine, type, résultat,
  biais, revue, année). L'adresse de la page garde les filtres : un lien
  `bibliotheque.html#domaine=sepsis&type=rct` se partage tel quel.
- **Ma liste** : articles « à lire », articles lus, notes personnelles, stockés
  dans le navigateur du lecteur ; sauvegarde et restauration par fichier.
- **Zotero** : le bouton « Ajouter à Zotero » télécharge une notice RIS ;
  ouverte, elle crée l'article dans Zotero **avec le résumé en note**.
- **Flux RSS** (`flux.xml`) : un élément par numéro. Il alimente aussi la
  newsletter : Brevo lit ce flux et envoie chaque nouveau numéro aux abonnés.
- **Abonnement** (`abonnement.html`) : formulaire Brevo intégré.
- **Mesure d'audience** : GoatCounter, sans cookie, uniquement sur le site public
  (tableau de bord : https://reatheque.goatcounter.com).

---

## Mise en ligne (une seule fois)

1. Sur github.com, crée un dépôt public (ici `medsnake/biblio_rea`).
2. Le code y est poussé (par Claude, une fois GitHub relié à claude.ai).
3. Dans le dépôt : **Settings → Pages → Build and deployment → Source :
   GitHub Actions**.
4. Dans `config/site.yml`, remplace l'adresse `url:` par
   `https://medsnake.github.io/biblio_rea`.
5. Onglet **Actions** : le premier passage doit être vert. Le site est à
   l'adresse ci-dessus.

> GitHub Free ne publie un site que depuis un **dépôt public**. Le dépôt
> contient alors le code et les résumés, y compris les brouillons non relus
> (jamais les PDF, exclus par `.gitignore`). Pour un dépôt privé, il faut
> GitHub Pro.

---

## Pour qui veut lancer le site sur son ordinateur

```bash
pip install -r requirements.txt
python construire.py --brouillons     # aperçu avec les brouillons, dans _site/
python construire.py --verifier       # vérifie le contenu sans construire
python -m pytest                      # tests
```

Puis ouvrir `_site/index.html` dans un navigateur.

---

## Règles du projet

- Aucun PDF dans le dépôt ni sur le site. Lien éditeur systématique.
- Rien n'est publié sans relecteur nommé et date de relecture.
- Chaque résumé indique qu'il est généré par IA puis relu.
- Les résumés sont une aide à la lecture critique, pas une recommandation de pratique.
