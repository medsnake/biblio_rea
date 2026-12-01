# 3. Rédaction : les résumés dans le doc de la semaine

Exécuté après la réponse de Loïc à la liste courte. **Rien n'est écrit dans le dépôt à cette
étape.**

## 3.1 Préparer

1. Rattacher le dépôt en écriture (add_repo : owner medsnake, repo biblio_rea, access push), le
   cloner, lire `README.md`, `config/vocabulaire.yml` et un article publié de `contenu/articles/`
   comme modèle. Si l'accès est refusé, le dire en une ligne et continuer : la publication attendra.
2. Texte intégral obligatoire : accès libre ou PDF fourni par Loïc. Si le texte manque, le dire et
   laisser l'article de côté ; ne jamais résumer depuis le seul abstract.
3. Lire les PDF comme indiqué dans `1-cadre.md` (sous-agent par article, ou `pdftotext`).

## 3.2 Le doc de la semaine

Créer un Claude Doc intitulé exactement **« Biblio réa — semaine du JJ/MM/AAAA »** (date du lundi de
la liste courte), sans suffixe. S'il existe déjà un doc de ce titre, le reprendre plutôt que d'en
créer un second. Structure :

```
# Biblio réa — semaine du JJ/MM/AAAA
[date du jour] · [Loïc]

Corrige directement dans le doc ; écris « ok N » dans la discussion pour publier l'article N sur le site.

## La semaine en bref
| Article | Revue | Type | N | Résultat principal |      ← une ligne par article : « N. Acronyme ou titre court »

## 1. Titre traduit en français
*Revue* · année · type d'étude · [DOI](https://doi.org/…)
**Question (PICO).** …
**Design & population.** …
… (une ligne en gras par rubrique du format ci-dessous)
**Take-home.** …
**Solidité**
- **Risque de biais : …** …
- …

## 2. …
```

Remplir le doc section par section. L'en-tête d'article ne porte **pas** de niveau de preuve.

## 3.3 Format de la critique

**Article clinique (essai, cohorte)**, une rubrique en gras par point :

1. **Question (PICO).**
2. **Design & population.** Schéma, mono ou multicentrique, N, inclusion et exclusion, cadre.
3. **Intervention vs comparateur.**
4. **Critère de jugement principal.** Avec les secondaires.
5. **Résultats clés.** Taille d'effet, IC95 %, p ; NNT ou NNH si pertinent.
6. **Méthodologie statistique.** ITT ou per protocole, ajustements, données manquantes, calcul de
   puissance.
7. **Limites & risques de biais.** Être critique même si les auteurs minimisent : sélection,
   confusion, puissance, généralisabilité.
8. **Financement & liens d'intérêts.** « Non précisé » si absent du texte.
9. **Take-home.** Une ou deux phrases factuelles sur ce que l'étude montre.

Adaptations selon le type :

- **Méta-analyse** : les points 2 à 6 portent sur la stratégie de recherche, le nombre d'études et
  de patients, l'hétérogénéité, le risque de biais des études incluses, le biais de publication.
- **Étude pronostique** : le point 3 devient **Facteurs pronostiques étudiés.**
- **Revue narrative** : **Objectif & périmètre**, **Méthode**, **Messages clés** (liste),
  **Nouveauté par rapport à l'existant**, puis les points 7 à 9.
- **Science fondamentale** : **Hypothèse & objectif**, **Modèle**, **Méthodes**, **Résultats clés**,
  **Nouveauté**, **Pertinence translationnelle**, puis les points 7 à 9.

## 3.4 Longueur et contenu obligatoire

Version **intermédiaire** : environ 700 mots par article (650 à 750), encadré Solidité compris,
soit environ 3 minutes de lecture. Elle contient obligatoirement :

- le parcours des patients (examinés → randomisés → analysés) ;
- quelques caractéristiques de la population et les principales exclusions ;
- 3 ou 4 résultats secondaires ou de sécurité chiffrés ;
- les points de méthode : population analysée, données manquantes, puissance ;
- 4 à 6 limites ;
- les incohérences relevées dans le PDF.

**Renvois au PDF** : dans le doc, mettre la source entre parenthèses après chaque chiffre clé,
(p. N), (Tab. N) ou (Fig. N), pour faciliter la relecture. Ils ne passent jamais sur le site
(`4-publication.md`).

## 3.5 Encadré Solidité

Il termine chaque section, en liste à puces :

- **Risque de biais : faible / modéré / élevé** (ou « non évalué » pour une revue narrative), avec
  sa raison en une ligne ;
- **NNT / NNH et indice de fragilité**, seulement s'ils sont calculables (sinon pas de ligne) ;
- **Validité externe** en une ou deux phrases : population, cadre de soins, transposabilité à une
  réanimation française ;
- **À vérifier** : les deux ou trois chiffres à vérifier en priorité dans le PDF, avec leur page
  (pas de ligne s'il n'y a rien à vérifier). Cette ligne sert à la relecture et ne passe pas sur le
  site.

## 3.6 Règles de rédaction

- Chiffres exacts uniquement : chaque valeur doit figurer dans le texte intégral. Donnée absente :
  « non rapporté ». Vérifier chaque chiffre contre le texte intégral avant d'écrire la section.
- Distinguer ce que les données montrent de ce que les auteurs concluent. La synthèse d'une
  newsletter n'est jamais une source de résultat : seul le texte intégral fait foi.
- Pas d'interprétation pour la pratique ni de recommandation.
- Ne pas conclure sur les critères secondaires. 
- Points 1 à 7 en phrases complètes et fluides, sans style télégraphique, en intégrant toutes les
  valeurs chiffrées (effectifs, IC, p, taille d'effet) : la forme rédigée ne fait perdre aucune
  information.
- Énumérations courtes réservées aux vraies listes d'éléments discrets : critères d'exclusion,
  critères secondaires, composantes d'un critère composite, messages clés d'une revue.
- Rester concis : la mise en phrases ne doit pas allonger le texte au-delà de la version
  intermédiaire.
- Les abréviations qui ne sont pas de la pratique classique nécessite le mot entier à la première occasion

## 3.7 Message à Loïc

Un seul SendUserMessage, sans recopier les résumés :

- le lien du doc ;
- une ligne par article : numéro, titre court, verdict en quelques mots ;
- « Corrige directement dans le doc, puis réponds « ok N » pour publier l'article N (ou « ok »
  pour tous). Si la discussion devient trop longue, ouvre une nouvelle discussion dans le projet
  Bibliographie hebdomadaire et écris « reprends la biblio de la semaine ». »
