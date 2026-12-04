# Réathèque — bibliothèque critique de réanimation

Chaque semaine, une sélection d'articles de réanimation adulte lus sur le texte intégral, résumés
de façon critique en français, relus et validés par un clinicien, puis versés dans une
bibliothèque consultable et filtrable : https://medsnake.github.io/biblio_rea

Le site est **statique** : pas de serveur, pas de base de données, pas de compte lecteur,
**aucune IA à la consultation**. Le contenu est un dossier de fichiers texte lisibles sans l'outil :
si le site disparaît, la bibliothèque reste.

---

## Organisation du dépôt

```
consignes/            les règles de l'outil (sélection, rédaction, publication) : source unique
config/
  site.yml            nom du site, adresse, contact, abonnement, mesure d'audience, avertissement
  vocabulaire.yml     listes fermées de la fiche (types d'étude, domaines…)
  tableau.yml         colonnes du tableau des articles (donnees/articles.csv)
contenu/
  articles/           un fichier .md par article publié (fiche + critique)
  numeros/            un fichier .yml par numéro hebdomadaire
donnees/
  articles.csv        tableau des articles publiés, GÉNÉRÉ à chaque publication (ne pas éditer)
outils/               le générateur (Python), les gabarits HTML, le CSS et le JS
tests/                vérifications automatiques
construire.py         construit le site dans _site/
.github/workflows/    publication automatique sur GitHub Pages
```

## Comment un article arrive ici

Tout le circuit est décrit dans [`consignes/`](consignes/README.md). En bref : la tâche programmée
du lundi propose une liste courte ; Claude rédige les résumés dans un Claude Doc que le relecteur
corrige ; à son « ok », Claude écrit l'article dans `contenu/articles/`, signé, et pousse sur `main`.
Le site se met à jour seul en 1 à 2 minutes. **Seuls des articles relus et validés entrent dans le
dépôt** : il n'y a pas de brouillon ici.

Si un fichier est invalide (domaine inconnu, effet hors de son IC, signature manquante), la
publication est **refusée** et l'onglet *Actions* du dépôt affiche l'erreur en français.

**Ce dépôt est la seule référence** pour le code et les consignes : ils ne sont recopiés nulle part
ailleurs. On peut les modifier directement ici (crayon « Edit this file », puis **Commit changes**
sur `main`) ou en le demandant à Claude : voir « Faire évoluer l'outil » dans
[`consignes/README.md`](consignes/README.md).

---

## Format d'un article

L'en-tête (entre les deux lignes `---`) est la **fiche structurée** : elle sert à la recherche et
aux filtres, elle n'est pas affichée au lecteur. Ce qui suit est la **critique** en Markdown
(`## Titre de section`, listes avec `-`).

| Champ | Obligatoire | Exemple / valeurs |
|---|---|---|
| `id` | oui | identique au nom du fichier, ex. `2026-pitstop-ceftriaxone-prehospitaliere` |
| `titre_fr`, `titre_original`, `acronyme` | `titre_fr` oui | titre traduit ; titre anglais (utilisé pour Zotero) |
| `revue`, `annee`, `reference`, `date_publication` | revue, année | `JAMA`, `2026`, `"30:599"`, `2026-08-24` |
| `doi`, `pmid`, `auteurs` | DOI ou PMID conseillé | `10.1001/…`, `[Calfee, McAuley]` |
| `type_etude` | oui | liste fermée : `rct-grand`, `rct-petit`, `meta-analyse`, `analyse-secondaire`… (étiquette descriptive, pas un niveau de preuve) |
| `domaines` | oui | liste fermée, plusieurs possibles : `[sepsis, infectiologie]` |
| `financement_industriel` | oui | liste fermée : `oui`, `non`, `non-precise` |
| `insu` | oui | liste fermée : `double-aveugle`, `simple-aveugle`, `ouvert-evaluation-aveugle`, `ouvert`, `sans-objet` |
| `zone_geographique` | oui | liste fermée : `france`, `europe`, `amerique-nord`, `international`… |
| `nature_critere` | oui | liste fermée (critère principal) : `mortalite`, `composite-mortalite`, `morbidite`, `devenir-fonctionnel`… |
| `population`, `intervention`, `comparateur`, `critere_principal` | non | texte libre court |
| `n_inclus`, `multicentrique` | non | `2048`, `true` |
| `effet` | non | `{mesure: RR, libelle: "...", valeur: 0.97, ic_bas: 0.81, ic_haut: 1.17, p: 0.77}` |
| `effectifs` | non | événements / N par bras → calcul automatique du NNT et de l'indice de fragilité |
| `resultat` | oui | `positif`, `negatif`, `non-conclusif`, `descriptif` |
| `risque_biais` | non | `faible`, `modere`, `eleve`, `non-evalue` |
| `acces` | oui | `texte-integral` ou `abstract-seul` |
| `verdict`, `take_home` | oui | une ligne ; 1 à 2 phrases |
| `statut`, `relecteur`, `date_relecture`, `avis_relecteur` | statut oui | `publie`, `Loïc Ragot-Cosnefroy`, `2026-11-30` (ou `30/11/2026`), commentaire facultatif |
| `genere_par` | non | `"Claude, consignes du projet V0"` |
| `position_recommandations` | non | `conforte`, `nuance`, `contredit`, `non-couvert` |

Les nombres s'écrivent avec un **point** dans l'en-tête (`0.97`) ; le site les affiche avec une
virgule. Un article `statut: brouillon` reste possible techniquement (jamais affiché sur le site
public) mais n'est plus utilisé : les brouillons vivent dans le Claude Doc de la semaine.

**Renvois vers le PDF.** Les renvois de relecture, (p. 4) ou `[[p4]]`, restent dans le doc de la
semaine et ne doivent pas figurer dans un article publié. Par sécurité, le site les masque et
`construire.py --verifier` les signale.

**Listes fermées.** Tout se passe dans `config/vocabulaire.yml` (ajouter un domaine = ajouter une
ligne `cle: Libellé`). Les règles d'attribution de chaque liste (ce qui compte comme financement
industriel, quelle zone choisir…) sont écrites en commentaire au-dessus de la liste. Un nouveau
domaine peut aussi recevoir un libellé court dans `domaines_court` (affiché dans les listes
d'articles) ; sans lui, le libellé long s'affiche.

## Apparence du site

| Pour changer… | Fichier |
| --- | --- |
| couleurs, largeurs, arrondis (mode sombre compris), couleurs des étiquettes résultat et biais | `outils/statique/style.css`, variables de `:root` en tête du fichier |
| mise en page de l'accueil (numéro + colonne d'encarts) | `outils/gabarits/accueil.html` et section « Accueil » de `style.css` |
| présentation d'un article dans une liste (domaines, titre, verdict, étiquettes, « À lire ») | macro `item` de `outils/gabarits/_macros.html` **et** fonction `carte` de `outils/statique/app.js` (même rendu, pour la bibliothèque et « Ma liste ») |
| en-tête, navigation, bouton S'abonner, pied de page | `outils/gabarits/base.html` |
| libellés courts des domaines | `domaines_court` dans `config/vocabulaire.yml` |

## Tableau des articles

`donnees/articles.csv` contient une ligne par article publié et une colonne par caractéristique.
Il est **généré** à chaque publication par l'action GitHub, à partir des fiches : on ne le remplit
jamais à la main. Les colonnes se règlent dans `config/tableau.yml` (une ligne `champ: En-tête` par
colonne) ; les cellules reprennent les libellés de `config/vocabulaire.yml`. Une colonne inconnue
bloque la publication avec un message explicite. Le tableau est aussi téléchargeable en bas de la
page Bibliothèque.

## Format d'un numéro

`contenu/numeros/2026-11-30.yml` : `date`, `titre`, `edito`, `articles` (ordre d'affichage),
`non_retenus` (titre + lien des autres candidats de la liste courte) et `note` facultative,
**affichée publiquement**. Un numéro n'apparaît sur le site que s'il contient au moins un article
publié. Règles de l'édito : `consignes/4-publication.md`.

---

## Ce que voit le lecteur

- **Semaine** : le dernier numéro, son édito, une carte par article.
- **Fiche article** : verdict et take-home (15 s) → résumé critique (3 min) → NNT et indice de
  fragilité (repliés) → « Relu et validé par LRC, le JJ/MM/AAAA ».
- **Bibliothèque** : recherche plein texte et filtres (domaine, type, résultat, biais, revue,
  année). L'adresse garde les filtres : `bibliotheque.html#domaine=sepsis&type=rct-grand` se
  partage tel quel.
- **Ma liste** : articles « à lire », articles lus, notes personnelles, stockés dans le navigateur
  du lecteur ; sauvegarde et restauration par fichier.
- **Zotero** : le bouton « Ajouter à Zotero » affiche le mode d'emploi du connecteur Zotero
  (icône de l'extension sur ordinateur, Partager → Zotero sur iPhone), qui lit les métadonnées
  `citation_*` de la fiche. En secours : notice `.ris` (résumé en note) et BibTeX par article.
- **Flux RSS** (`flux.xml`) : un élément par numéro ; il alimente aussi la lettre hebdomadaire.
- **Abonnement** (`abonnement.html`) : formulaire Brevo ; Brevo lit le flux RSS et envoie chaque
  nouveau numéro.
- **Mesure d'audience** : GoatCounter, sans cookie, uniquement sur le site public
  (https://reatheque.goatcounter.com).
- **À propos** et **Mentions légales**, avec le contact biblio.reatheque@gmail.com.

---

## Lancer le site sur un ordinateur

```bash
pip install -r requirements.txt
python construire.py                  # site public, dans _site/
python construire.py --brouillons     # aperçu avec les éventuels brouillons
python construire.py --verifier       # vérifie le contenu sans construire
python -m pytest -q                   # tests (ceux du contenu sont ignorés si contenu/ est vide)
```

Puis ouvrir `_site/index.html` dans un navigateur.

## Hébergement

Dépôt public sur GitHub Free, publié par GitHub Pages (Settings → Pages → Source : GitHub Actions).
À chaque push sur `main`, l'action teste, construit et publie, sauf si seul `consignes/` a changé.
Aucun PDF n'est versionné (`.gitignore`).

## Règles du projet

- Aucun PDF dans le dépôt ni sur le site ; lien éditeur systématique.
- Rien n'est publié sans relecteur nommé et date de relecture.
- Chaque résumé indique qu'il est généré par IA puis relu.
- Les résumés sont une aide à la lecture critique, pas une recommandation de pratique.
