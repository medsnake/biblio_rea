---
# ── Identification ──────────────────────────────────────────────
id: 2026-cemvis-vitamine-c-sepsis
titre_fr: "Vitamine C à mégadose dans le sepsis : l'essai randomisé CEMVIS"
acronyme: CEMVIS
revue: Critical Care
annee: 2026
date_publication: 2026-08-24
reference: "30:599"
doi: 10.1186/s13054-026-06280-7

# ── Fiche structurée (listes fermées : voir config/vocabulaire.yml) ──
type_etude: rct
niveau_preuve: 2
domaines: [sepsis]
multicentrique: true
n_inclus: 231
population: "Adultes de 18 à 80 ans en sepsis (Sepsis-3) avec PCT ≥ 2 ng/mL, quatre réanimations universitaires chinoises"
intervention: "Vitamine C IV 24 g/j (12 g en 6 h toutes les 12 h) pendant 4 jours"
comparateur: "Placebo (glucosé 5 %, volume équivalent)"
critere_principal: "Mortalité toutes causes à J28"
effet:
  mesure: OR
  libelle: "OR ajusté sur le centre"
  valeur: 0.99
  ic_bas: 0.56
  ic_haut: 1.74
  p: 0.97
effectifs:
  intervention: {evenements: 35, n: 114}
  controle: {evenements: 36, n: 116}
resultat: negatif
risque_biais: non-evalue
acces: texte-integral

# ── Lecture en entonnoir ─────────────────────────────────────────
verdict: "Mortalité à J28 de 30,7 % vs 31,0 % (OR 0,99 ; 0,56–1,74) ; plus d'hypernatrémies sous vitamine C."
take_home: >-
  Dans cet essai de 231 patients, la vitamine C à 24 g/j pendant 4 jours ne modifie
  pas la mortalité à J28 du sepsis (OR 0,99) et augmente l'hypernatrémie.
  L'interaction avec le choc septique, bénéfice apparent sans choc et tendance
  délétère avec choc, reste exploratoire.

# ── Relecture ────────────────────────────────────────────────────
statut: brouillon
relecteur: LRC
date_relecture: 28/11/2026
avis_relecteur: RAS
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Chez l'adulte en sepsis en réanimation, la vitamine C IV à mégadose (24 g/j pendant 4 jours) réduit-elle la mortalité à J28 par rapport à un placebo ? Les auteurs cherchaient aussi à savoir si l'effet varie selon la présence d'un choc septique.

## Design & population

Il s'agit d'un essai multicentrique mené dans les réanimations de quatre hôpitaux universitaires chinois, de février 2022 à décembre 2024. La randomisation 1:1 se faisait par blocs permutés de 4, 6 ou 8, stratifiée sur la présence d'un choc septique. Étaient inclus les adultes de 18 à 80 ans en sepsis (Sepsis-3) avec une PCT ≥ 2 ng/mL. Sur 1336 patients évalués, 1102 ont été exclus et 234 randomisés ; 231 ont été analysés en mITT (114 vitamine C, 117 placebo). Les principaux motifs d'exclusion étaient les suivants :

- néoplasie avancée (302) ;
- affection non infectieuse rapidement fatale (270) ;
- statut post-RCP (118) ;
- infarctus du myocarde de moins de 3 mois (106) ;
- hémopathie maligne non contrôlée (101) ;
- immunodépression (68) ;
- greffe (38) ;
- limitation des soins (26) ;
- source infectieuse non contrôlable (26) ;
- déficit en G6PD (7).

À l'inclusion, 65,8 % des patients du groupe vitamine C et 59 % du groupe placebo étaient en choc septique. Les scores étaient comparables : APACHE II 21,6 ± 6,7 vs 22,2 ± 7,1, SOFA 9,7 ± 3,5 vs 9,4 ± 3,5. Environ 80 % des patients étaient ventilés.

## Intervention vs comparateur

Le groupe intervention recevait 12 g de vitamine C IV en 6 heures toutes les 12 heures (24 g/j), pendant 4 jours ou jusqu'à la sortie de réanimation. Le groupe contrôle recevait un volume équivalent de glucosé 5 % au même débit. Le placebo n'était pas identique au produit actif. Les perfusions étaient préparées par des infirmières selon l'allocation, puis conditionnées dans des seringues de 50 mL identiques. Les patients, les familles, les évaluateurs et les statisticiens étaient en aveugle. La formulation de vitamine C contenait du sodium.

## Critère de jugement principal

Le critère principal était la mortalité toutes causes à J28. Les critères secondaires étaient :

- variation du SOFA entre l'inclusion et H96 ;
- durée de séjour en réanimation ;
- sevrage de la ventilation mécanique et des vasopresseurs, et durée jusqu'au sevrage ;
- durée de l'EER continue ;
- évolution des biomarqueurs (CRP, IL-6, PCT, fonctions hépatique et rénale, lactate, P/F) jusqu'à H96 ;
- événements indésirables.

## Résultats clés

La mortalité à J28 n'a pas différé : 35/114 (30,7 %) dans le groupe vitamine C contre 36/116 (31,0 %) sous placebo. L'OR ajusté sur le centre était de 0,99 (IC95 % 0,56–1,74 ; p = 0,97) et le HR de Cox de 0,99 (IC95 % 0,62–1,58). Aucun critère secondaire n'a différé :

- durée de séjour : 7,0 [3,7–11,9] vs 7,0 [3,8–12,3] jours (p = 0,56) ;
- variation du SOFA : différence de −0,29 (IC95 % −0,98 à 0,39 ; p = 0,40) ;
- sevrage de la ventilation : 64,9 % vs 65,3 % ;
- sevrage des vasopresseurs : 71,9 % vs 72,2 % ;
- durée de l'EER continue : 109,0 vs 86,0 h (p = 0,78).

L'analyse en sous-groupes prédéfinie montre une interaction avec le choc septique (p = 0,026). Sans choc (n = 87), la mortalité était de 15,4 % contre 34,0 % (OR 0,35 ; IC95 % 0,12–1,02 ; HR 0,39 ; 0,15–0,99). Avec choc, elle était de 38,7 % contre 29,0 % (OR 1,52 ; 0,75–3,08). L'analyse bayésienne post hoc donne un RR de 0,45 (ICr95 % 0,18–0,96) sans choc, avec 97,3 % de probabilité d'une réduction relative d'au moins 5 %. En cas de choc, le RR est de 1,31 (0,83–2,10), avec 82,4 % de probabilité d'une augmentation d'au moins 5 %. Une spline sur le lactate initial (interaction p = 0,03) place le basculement vers un effet délétère autour de 2,6 mmol/L. L'hypernatrémie (≥ 155 mmol/L) était plus fréquente sous vitamine C : 40/114 (35,1 %) vs 24/117 (20,5 %) ; OR 2,1 (IC95 % 1,16–3,78) ; p = 0,02. Deux hémolyses sont survenues sous vitamine C, chez deux porteurs hétérozygotes du variant G6PD c.1376G>T.

## Méthodologie statistique

L'analyse était en mITT : patients ayant reçu au moins une dose et ayant au moins une évaluation après l'inclusion. La régression logistique et le modèle de Cox étaient ajustés sur le centre ; les biomarqueurs étaient analysés par modèles mixtes. Le calcul d'effectif supposait une mortalité de 34,7 % dans le groupe contrôle, abaissée à 17 % par la vitamine C (RR 0,49 issu de CITRIS-ALI), avec α = 0,05 et une puissance de 80 %. Il fallait 93 patients par bras, portés à 117 pour 20 % de pertes, soit 234 au total. Les analyses en sous-groupes n'ont pas été corrigées pour la multiplicité. Le modèle bayésien (brms, priors faiblement informatifs) a été ajouté après coup. Les données manquantes (3 retraits avant traitement, 1 perdu de vue) ont été explorées par des scénarios extrêmes en analyse de sensibilité.

## Limites & risques de biais

L'effet attendu (réduction relative d'environ 50 % de la mortalité) était irréaliste : l'essai n'avait pas la puissance d'exclure un effet modeste, comme le montre l'IC de l'OR (0,56–1,74). Le simple aveugle, avec un placebo non identique préparé par des infirmières connaissant l'allocation, expose à un biais de performance, même si le critère principal est objectif. La mITT exclut 3 patients du bras vitamine C retirés pour limitation des soins après randomisation. Le signal « sans choc » repose sur 87 patients, sans correction de multiplicité, et son IC frôle 1. Le cadre bayésien a été choisi après avoir vu l'interaction, et 9,8 % des patients étaient mal classés vis-à-vis du choc lors de la stratification. Ces éléments font de ce signal une hypothèse, pas un résultat. La sélection est très forte (1102 exclus sur 1336), avec une borne d'âge à 80 ans, une PCT ≥ 2 ng/mL et des centres uniquement chinois, ce qui limite la généralisabilité. Les concentrations de vitamine C n'ont pas été mesurées. Le placebo glucosé et la charge sodée de la formulation sont des facteurs de confusion pour la natrémie.

## Financement & liens d'intérêts

L'essai a été financé par la National Natural Science Foundation of China (82472176), la China Postdoctoral Science Foundation (2024M761330) et un programme de recherche clinique de la Southern Medical University (LC2019ZD014). Les auteurs ne déclarent aucun lien d'intérêts. Ils indiquent avoir utilisé des outils d'IA (DeepSeek, Kimi) pour l'édition de l'anglais et la relecture du code statistique.
