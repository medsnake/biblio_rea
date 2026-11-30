---
# ── Identification ──────────────────────────────────────────────
id: 2026-pitstop-remplissage-prehospitalier
titre_fr: "Remplissage vasculaire préhospitalier chez les patients suspects de sepsis : l'essai randomisé factoriel PITSTOP-Fluids"
acronyme: PITSTOP-Fluids
revue: JAMA
annee: 2026
doi: 10.1001/jama.2026.25614

# ── Fiche structurée (listes fermées : voir config/vocabulaire.yml) ──
type_etude: rct-grand
domaines: [sepsis, hemodynamique]
multicentrique: true
n_inclus: 1646
population: "Adultes fébriles (≥ 38,0 °C), hypotendus (PAS < 100 mm Hg), suspects d'infection, avec voie veineuse, pris en charge par 4 services paramédicaux ontariens"
intervention: "Remplissage préhospitalier libéral, jusqu'à 2 L de NaCl 0,9 %"
comparateur: "Soins usuels : remplissage seulement si PAS < 90 mm Hg, arrêt dès 100 mm Hg"
critere_principal: "Mortalité hospitalière jusqu'à J90"
effet:
  mesure: RR
  libelle: "RR de mortalité hospitalière"
  valeur: 0.98
  ic_bas: 0.80
  ic_haut: 1.20
  p: 0.82
effectifs:
  intervention: {evenements: 149, n: 830}
  controle: {evenements: 149, n: 816}
resultat: negatif
risque_biais: faible
acces: texte-integral

# ── Lecture en entonnoir ─────────────────────────────────────────
verdict: "Mortalité hospitalière 18,0 % vs 18,3 % (RR 0,98 ; 0,80–1,20)."
take_home: >-
  Un remplissage préhospitalier libéral (1500 vs 500 mL) n'a pas réduit la
  mortalité hospitalière (18,0 % vs 18,3 %).

# ── Relecture ────────────────────────────────────────────────────
statut: publie
relecteur: Loïc Ragot-Cosnefroy
date_relecture: 2026-11-30
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Chez l'adulte fébrile, hypotendu et suspect d'infection pris en charge par des paramédicaux, un remplissage préhospitalier libéral (jusqu'à 2 L de NaCl 0,9 %) réduit-il la mortalité hospitalière par rapport aux soins usuels ? Les patients étaient aussi randomisés pour la ceftriaxone IM contre placebo.

## Design & population

Quatre services ontariens ont inclus des adultes avec infection suspectée, température ≥ 38,0 °C, PAS < 100 mm Hg et voie veineuse posée. Sur 4799 dépistés, les principales exclusions étaient un anticoagulant, une allergie aux pénicillines ou céphalosporines et l'absence de voie veineuse. Sur 1686 randomisés, 1646 ont été analysés (830 vs 816) ; l'âge médian était de 76 ans et 57,0 % étaient des hommes.

## Intervention vs comparateur

Le bras usuel n'était rempli que si la PAS était < 90 mm Hg, avec arrêt dès 100 mm Hg. La séparation s'est limitée au préhospitalier, avec une médiane de 1500 vs 500 mL et une différence moyenne de 910,1 mL (IC95 % 857,3–962,9) sur environ 45 minutes [[T2]], puis s'est effacée à l'hôpital (différence sur 24 h −76,6 mL ; IC95 % −247,7 à 94,6) [[T3]].

## Critère de jugement principal

Mortalité hospitalière jusqu'à J90, obtenue par chaînage administratif [[p3]]. Les 17 secondaires comprenaient la mortalité à J90, les suppléances d'organe, l'admission en réanimation, les volumes et l'œdème pulmonaire ; l'insuffisance rénale aiguë a été ajoutée post hoc [[p3]].

## Résultats clés

La mortalité était de 149/830 (18,0 %) vs 149/816 (18,3 %), RR 0,98 (IC95 % 0,80–1,20), différence de risque −0,3 point (IC95 % −4,0 à 3,4 ; p = 0,82) [[p6]]. L'interaction avec la ceftriaxone n'était pas significative (p = 0,82) et la mortalité à J90 était similaire (26,6 % vs 26,0 %) [[T4]]. Le bras libéral restait moins souvent hypotendu avant l'arrivée hospitalière (44,9 % vs 55,9 %) [[T2]], sans différence pour les vasopresseurs à 24 h (22,0 % vs 18,2 % ; IC95 % de la différence −0,5 à 8,2) [[T3]] ni pour l'admission en réanimation (18,3 % vs 17,4 %) [[T4]]. L'œdème pulmonaire pendant le transport était plus fréquent (2,2 % vs 1,0 %) [[p6]].

## Méthodologie statistique

L'analyse portait sur les patients éligibles, sans ITT stricte : 40 randomisés ne sont pas analysés, dont 23 sans critère principal (18 vs 5) [[F1]]. Le modèle tenait compte de la stratification, et la puissance de 80 % visait une baisse de 23 % à 16 % [[p3]].

## Limites & risques de biais

Le contraste, environ 910 mL en 45 minutes, est effacé à l'hôpital : l'essai teste l'avance d'un premier remplissage plus que deux stratégies. L'IC exclut l'effet visé mais pas un effet de 2 à 3 points. L'absence d'aveugle expose à un biais de performance, atténué par un critère objectif. La sélection est forte : 610 anticoagulés exclus à cause de l'essai conjoint sur l'antibiothérapie et 693 éligibles non inclus [[F1]]. La baisse de l'insuffisance rénale aiguë (31,4 % vs 39,1 %), post hoc et fondée sur des codes CIM-10, reste exploratoire [[p8]].

## Financement & liens d'intérêts

Financement public (IRSC, ICES), sans rôle des financeurs ; plusieurs auteurs déclarent des liens avec l'industrie [[p9]].

## Solidité

- **Risque de biais : faible**, critère objectif issu du chaînage, 1,4 % de données manquantes.
- **Validité externe :** paramédicaux non médicalisés, transport court, population âgée ; transposition incertaine aux SMUR français.
