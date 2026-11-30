---
# ── Identification ──────────────────────────────────────────────
id: 2026-aid-icu-haloperidol-cognition-1-an
titre_fr: "Fonction cognitive à long terme après halopéridol vs placebo chez les patients de réanimation en délirium : suivi à 1 an de l'essai AID-ICU"
acronyme: AID-ICU
revue: Critical Care Medicine
annee: 2026
doi: 10.1097/CCM.0000000000007418

# ── Fiche structurée (listes fermées : voir config/vocabulaire.yml) ──
type_etude: analyse-secondaire
domaines: [sedation, devenir]
multicentrique: true
n_inclus: 624
population: "Adultes en délirium en réanimation, suivis à 1 an dans trois réanimations universitaires danoises de l'essai AID-ICU"
intervention: "Halopéridol 2,5 mg trois fois par jour (jusqu'à 20 mg/j) pendant le délirium en réanimation, 90 jours au maximum"
comparateur: "Placebo (sérum salé)"
critere_principal: "Score global RBANS à 1 an, décédés cotés à la pire valeur (40)"
effet:
  mesure: DM
  libelle: "Différence de moyennes du score global RBANS (ITT)"
  valeur: 1.9
  ic_bas: -3.2
  ic_haut: 7.2
  p: 0.48
resultat: non-conclusif
risque_biais: eleve
acces: texte-integral

# ── Lecture en entonnoir ─────────────────────────────────────────
verdict: "RBANS global : DM 1,9 (–3,2 à 7,2) ; 61 % des survivants non testés."
take_home: >-
  Aucune différence de cognition à 1 an n'est observée sous halopéridol (DM 1,9 ;
  IC95 % –3,2 à 7,2), mais avec 61 % de survivants non testés, aucun effet n'est exclu.

# ── Relecture ────────────────────────────────────────────────────
statut: publie
relecteur: Loïc Ragot-Cosnefroy
date_relecture: 2026-11-30
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Chez l'adulte en délirium en réanimation, l'halopéridol améliore-t-il la cognition globale à 1 an par rapport au placebo ?

## Design & population

Ce suivi préplanifié d'AID-ICU (RCT en aveugle, 1000 patients, 16 réanimations) concerne trois réanimations universitaires danoises [[p3]]. Sur 632 patients randomisés, 624 ont été analysés (317 halopéridol, 307 placebo) [[F1]]. À 1 an, 281 (45 %) étaient décédés (134 vs 147), et seuls 134 des 343 survivants (39 %, 67 par bras) ont été évalués [[p4]]. Les données manquantes tenaient aux retraits de consentement (10 vs 13), aux perdus de vue (44 vs 30) et à la pandémie de COVID-19 (62 vs 50) [[F1]]. Chez les évalués, l'âge médian était de 69,0 vs 67,0 ans, le SMS-ICU de 20,0 vs 19,0 et l'IQCODE initial de 3,0 dans les deux bras [[T1]].

## Intervention vs comparateur

L'halopéridol était donné à 2,5 mg trois fois par jour (jusqu'à 20 mg/j) pendant le délirium en réanimation, au maximum 90 jours, contre du sérum salé [[p2]] ; l'exposition réelle n'est pas rapportée.

## Critère de jugement principal

Le critère principal était le score global RBANS à 1 an (référence scandinave 100 ± 15), mesuré en aveugle [[p3]]. Les décédés recevaient la pire valeur (40), ce qui en fait un composite mortalité-cognition [[p4]]. Les secondaires étaient les cinq index de domaine de la RBANS et les Trail Making Tests A et B [[p3]].

## Résultats clés

En ITT (n = 624), le score global médian était de 40,0 dans les deux bras, avec une différence de moyennes de 1,9 (IC95 % –3,2 à 7,2 ; p = 0,48) [[p4]]. Aucun secondaire ne différait, par exemple l'attention (DM 3,8 ; –1,7 à 9,5 ; p = 0,19) [[T2]]. Chez les 343 survivants, la DM du score global était de –0,9 (–9,0 à 7,3 ; p = 0,82) et celle du domaine langage de –5,8 (–14,1 à 0,9 ; p = 0,14) [[T3]]. Les scénarios best-worst et worst-best donnaient +30,0 (24,1 à 35,7) et –26,5 (–32,6 à –20,5) [[p5]].

## Méthodologie statistique

L'« ITT » est en réalité une ITT modifiée excluant 8 patients non traités, et l'étude, exploratoire, n'a fait l'objet d'aucun calcul d'effectif [[p3]]. Les données manquantes des survivants ont été imputées (50 jeux, predictive mean matching) [[p3]]. Les comparaisons reposaient sur une régression linéaire ajustée avec G-computation et bootstrap [[p4]] ; aucune correction de multiplicité n'est rapportée.

## Limites & risques de biais

L'attrition domine : 61 % des survivants n'ont pas été évalués, de façon déséquilibrée (67/183 vs 67/160). La cotation des décès à 40 fait peser la différence de mortalité sur un critère tronqué et bimodal, analysé par régression linéaire sans alternative rapportée. L'analyse des survivants n'est plus protégée par la randomisation et repose sur 209 valeurs imputées sur 343 [[T3]]. Les évalués différaient entre les bras (EER 28,4 % vs 19,4 %, cancer métastatique 6,0 % vs 0,0 %) [[T1]]. Sans calcul de puissance, l'IC des survivants n'exclut pas un effet pertinent dans les deux sens. Trois centres danois sur 16 limitent la généralisabilité.

## Financement & liens d'intérêts

Le financement du suivi n'est pas précisé.

## Solidité

- **Risque de biais : élevé**, 61 % des survivants non évalués et hypothèse que les valeurs manquantes sont dues au hasard peu plausible.
- **Validité externe :** trois réanimations danoises sur 16 issues de l'essai initial et 39 % des survivants testés : transposition limitée.
- **À vérifier :** DM 1,9 (–3,2 à 7,2) [[p4]] ; DM survivants –0,9 [[T3]] ; +30,0 et –26,5 [[p5]].
