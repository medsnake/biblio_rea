# Consignes de Biblio réa — index

Ce dossier est la **source unique** de toutes les règles de l'outil : sélection des articles,
rédaction des résumés, publication, reprise d'une semaine. Il fait foi sur tout autre texte
(instructions du projet Claude, consigne de la tâche programmée, copie locale de Loïc, ancienne
discussion). En cas de doute ou de contradiction, ce dossier l'emporte.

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

Loïc ne code pas et n'ouvre pas GitHub. Une évolution se demande dans une discussion du projet
« Bibliographie hebdomadaire ». Claude :

1. Rattache le dépôt en écriture (add_repo : owner medsnake, repo biblio_rea, access push) et le
   clone.
2. Modifie le seul fichier où vit la règle (ce dossier pour une consigne, `config/` pour un réglage
   ou une liste fermée, `outils/` pour le site). Pour une consigne, vérifie qu'elle n'est pas déjà
   écrite ailleurs dans ce dossier et qu'elle ne contredit aucun autre fichier.
3. Si le code ou le contenu est touché : `python -m pytest -q` puis `python construire.py --verifier`.
4. Commit sur `main` (jamais de branche), message préfixé : « Consignes : … », « Site : … »,
   « Config : … » ; push.
5. Si `lanceurs.md` a changé : met à jour la tâche programmée « Biblio hebdo réa » avec le nouveau
   texte, et donne à Loïc le texte des instructions du projet à recoller (Claude ne peut pas les
   modifier lui-même).
6. Met à jour la copie locale de Loïc (voir ci-dessous) et le lui dit en une ligne.

### Copie locale de Loïc

Loïc garde une copie lisible du projet dans son dossier « Biblio reatheque » (iCloud,
PROJETS PERSO). Quand la discussion est reliée à son ordinateur, Claude met à jour après chaque
évolution :

- `3-Consignes/Consignes Biblio réa.md` : un seul fichier de lecture, reconstitué en mettant bout à
  bout `consignes/README.md`, `1-cadre.md` à `5-reprise.md` puis `lanceurs.md`, avec en tête la date
  et le commit du dépôt.
- `4-Code biblio_rea/` : copie du dépôt **sans** `contenu/articles/` ni `contenu/numeros/` (dossiers
  laissés vides) et sans `.git`.
- La ligne « Synchronisé avec le dépôt au commit … du … » de `LISEZMOI.md`.

La copie locale ne s'exécute jamais et n'est pas reliée à GitHub : une modification faite à la main
dedans ne part pas en ligne.
