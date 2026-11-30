# Consignes de Biblio réa — index

Ce dossier est la **source unique** de toutes les règles de l'outil : sélection des articles,
rédaction des résumés, publication, reprise d'une semaine. Il fait foi sur tout autre texte
(instructions du projet Claude, consigne de la tâche programmée, ancienne discussion, fichier
hors du dépôt). En cas de doute ou de contradiction, ce dossier l'emporte.

**GitHub est la seule référence.** Les consignes et le code ne sont recopiés nulle part ailleurs,
ni dans un projet Claude ni dans un dossier local, pour qu'il n'existe jamais deux versions.

**Règle d'or : une règle n'est écrite qu'à un seul endroit.** Les autres textes y renvoient.

## Les fichiers

| Fichier | Contenu | Lu par |
| --- | --- | --- |
| `1-cadre.md` | Le projet en bref, ton, outils autorisés, sécurité, économie de contexte, où vit l'état de la semaine | Toujours, en premier |
| `2-selection.md` | Recrutement des candidats et liste courte du lundi | Tâche du lundi, au lancement |
| `3-redaction.md` | Doc de la semaine, format de la critique, encadré Solidité, règles de style | Tâche du lundi, après le choix de Loïc |
| `4-publication.md` | Corrections, « ok N », passage du doc au fichier du dépôt, numéro et édito | À chaque correction ou « ok N » |
| `5-reprise.md` | « Reprends la biblio de la semaine » dans une nouvelle discussion | Discussion du projet |
| `lanceurs.md` | Textes courts collés dans la tâche programmée et dans les instructions du projet | Pour les mettre à jour |

Le format technique des fichiers d'article (champs de la fiche, listes fermées) est décrit dans le
`README.md` à la racine du dépôt et dans `config/vocabulaire.yml`.

## Les noms

| Nom | Ce que c'est |
| --- | --- |
| **Réathèque** | Nom public du site (provisoire) : https://medsnake.github.io/biblio_rea |
| **Biblio réa** | Nom interne du circuit : tâche « Biblio hebdo réa », docs « Biblio réa — semaine du … » |
| `medsnake/biblio_rea` | Dépôt GitHub public : code, consignes, articles publiés |
| « Bibliographie hebdomadaire » | Projet claude.ai où Loïc travaille |
| biblio.reatheque@gmail.com | Boîte dédiée qui reçoit les newsletters ; contact public du site |

## Faire évoluer l'outil

Une évolution (consigne, site, réglage, liste fermée) se fait **directement dans le dépôt**, de
l'une de ces deux façons.

### A. Loïc la demande à Claude

Dans une discussion du projet « Bibliographie hebdomadaire ». Claude :

1. Rattache le dépôt en écriture (add_repo : owner medsnake, repo biblio_rea, access push) et le
   clone, ou fait `git pull` : il part toujours de la version à jour, qui peut contenir des
   modifications faites par Loïc sur GitHub.
2. Modifie le seul fichier où vit la règle (ce dossier pour une consigne, `config/` pour un réglage
   ou une liste fermée, `outils/` pour le site). Pour une consigne, vérifie qu'elle n'est pas déjà
   écrite ailleurs dans ce dossier et qu'elle ne contredit aucun autre fichier.
3. Si le code ou le contenu est touché : `python -m pytest -q` puis `python construire.py --verifier`.
4. Commit sur `main` (jamais de branche), message préfixé : « Consignes : … », « Site : … »,
   « Config : … » ; `git pull --rebase`, puis push.
5. Si `lanceurs.md` a changé : met à jour la tâche programmée « Biblio hebdo réa » avec le nouveau
   texte, et donne à Loïc le texte des instructions du projet à recoller (Claude ne peut pas les
   modifier lui-même).
6. Répond en une ligne : ce qui a changé et dans quel fichier.

### B. Loïc modifie lui-même sur GitHub

Loïc peut modifier directement un fichier Markdown, YAML ou de code sur github.com : ouvrir le
fichier, icône crayon (« Edit this file »), modifier, bouton **Commit changes** sur `main`.

- Ses modifications font foi dès leur commit. Claude ne les écrase jamais : il relit le dépôt à jour
  avant chaque action et ne repart jamais d'une copie antérieure.
- Une modification de `contenu/`, `config/` ou `outils/` republie le site en 1 à 2 minutes ; si un
  fichier est invalide, la publication est refusée et l'onglet *Actions* affiche l'erreur. Claude
  peut l'aider à la corriger.
- S'il modifie `lanceurs.md`, le changement ne s'applique pas tout seul : il demande ensuite à
  Claude de mettre à jour la tâche programmée et recolle lui-même les instructions du projet.
- S'il modifie une consigne, il veille à la règle d'or ; au besoin, Claude peut relire le dossier et
  signaler une contradiction.

### Dossier local de Loïc

Le dossier « Biblio reatheque » sur l'ordinateur de Loïc ne contient **ni les consignes ni le
code** : il garde ses PDF, les documents de conception et les archives. Ne rien y recopier depuis
le dépôt.
