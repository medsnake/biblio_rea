# 4. Publication : corrections et « ok N »

## 4.1 Correction demandée dans la discussion

Modifier la section de l'article **dans le doc** (jamais dans le dépôt), renvoyer seulement le
passage modifié, puis attendre l'« ok ».

## 4.2 « ok N » (ou « ok » pour tous les articles en attente)

1. **Relire la section N du doc telle qu'elle est maintenant**, avec les corrections de Loïc. C'est
   la seule version qui fait foi : ne jamais reprendre un texte antérieur ou celui de la
   conversation.
2. **Écrire `contenu/articles/<id>.md`** selon le `README.md` du dépôt, en suivant 4.3 et 4.4.
3. **Créer ou mettre à jour le numéro** de la semaine (4.5).
4. **Vérifier** : `python construire.py --verifier`, puis corriger les erreurs de fiche et traiter
   les avertissements « renvoi au PDF ». Si les dépendances Python manquent, le dire et laisser la
   vérification à l'action GitHub.
5. **Commit** « Publication : <id> » (plusieurs id séparés par des virgules pour un « ok » groupé)
   puis `git pull --rebase` et push sur `main`.
6. **Marquer le doc** : sous le titre de la section N, ajouter la ligne en italique « Publié sur le
   site le JJ/MM/AAAA ».
7. **Répondre en une ligne** avec le lien `https://medsnake.github.io/biblio_rea/articles/<id>.html`
   (en ligne 1 à 2 minutes plus tard).

## 4.3 Du doc au fichier

La critique reprend **mot pour mot** le texte validé du doc. Seule la forme change :

| Dans le doc | Dans le fichier |
| --- | --- |
| Rubrique en gras « **Question (PICO).** texte » | Titre `## Question (PICO)` puis le texte |
| Renvois (p. N), (Tab. N), (Fig. N), (p. 8 ; p. 9)… | **Retirés**, avec l'espace qui les précède |
| **Take-home.** | Champ `take_home` de la fiche, pas dans le corps |
| Encadré **Solidité** | `## Solidité` en liste, **sans la ligne « À vérifier »** |
| Ligne d'en-tête (revue · année · type · DOI) | Champs `revue`, `annee`, `type_etude`, `doi` de la fiche |
| Ligne « Publié sur le site le … » | Non recopiée |

## 4.4 Fiche structurée (en-tête du fichier)

Remplie à partir du doc et du texte intégral, avec les listes fermées de `config/vocabulaire.yml`.
Elle sert à la recherche et aux filtres ; elle n'est pas affichée au lecteur.

- `id` : `AAAA-acronyme-ou-sujet-court` en minuscules sans accents, identique au nom du fichier
  (ex. `2026-pitstop-ceftriaxone-prehospitaliere`).
- `type_etude` : pour un RCT, `rct-grand` ou `rct-petit` selon l'effectif et le nombre
  d'événements.
- `financement_industriel`, `insu`, `zone_geographique`, `nature_critere` : obligatoires, d'après
  le texte intégral et les rubriques Design, Critère principal et Financement du doc. Les règles
  d'attribution sont en commentaire au-dessus de chaque liste dans `config/vocabulaire.yml`.
- `effectifs` (événements / N par bras) quand le critère principal est binaire : le site en
  calcule le NNT et l'indice de fragilité.
- `risque_biais` : celui de l'encadré Solidité.
- `verdict` : la colonne « Résultat principal » de « La semaine en bref », en une ligne.
- `take_home` : la rubrique Take-home du doc.
- `genere_par: "Claude, consignes du projet V0"`.
- `statut: publie`, `relecteur: Loïc Ragot-Cosnefroy` (le site affiche « Relu et validé par LRC,
  le JJ/MM/AAAA »), `date_relecture` : date du jour.
- `avis_relecteur` : le commentaire de Loïc s'il en donne un ; sinon, champ absent.

## 4.5 Numéro et édito

À la **première publication de la semaine**, créer `contenu/numeros/<AAAA-MM-JJ du lundi>.yml` :
`date`, `titre` « Semaine du JJ/MM/AAAA », `edito`, `articles` (ordre d'affichage) et `non_retenus`
(titre + lien) pour les autres candidats de la liste courte. À **chaque publication suivante** de la
même semaine, ajouter l'article à `articles` et mettre l'édito à jour pour le présenter aussi.

Règles de l'édito, deux ou trois phrases :

- il présente rapidement les articles publiés pour donner envie de les lire : la question posée,
  la population, le type d'étude ;
- il ne dévoile jamais le résultat principal d'une étude : ni positif, ni négatif, ni chiffre ;
- il ne dit pas qui a choisi les articles ni qu'ils ont été lus sur le texte intégral ;
- il n'indique pas le nombre d'articles (ni « cinq par semaine », ni « quatre articles ») et
  n'annonce pas d'articles à venir.

Le champ facultatif `note` d'un numéro **s'affiche publiquement** : n'y mettre que ce qui est
destiné aux lecteurs, jamais de remarque sur la fenêtre de recherche ou le circuit interne.

## 4.6 Modifier un article déjà publié

Seulement sur demande explicite de Loïc, directement dans le fichier du dépôt (le doc n'est plus
modifié). Commit « Correction : <id> », puis renvoyer le passage modifié et le lien.
