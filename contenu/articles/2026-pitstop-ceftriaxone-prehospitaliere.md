---
# ── Identification ──────────────────────────────────────────────
id: 2026-pitstop-ceftriaxone-prehospitaliere
titre_fr: "Antibiothérapie préhospitalière dans l'ambulance chez les patients suspects de sepsis : l'essai randomisé factoriel PITSTOP-Antibiotics"
acronyme: PITSTOP-Antibiotics
revue: JAMA
annee: 2026
doi: 10.1001/jama.2026.25627

# ── Fiche structurée (listes fermées : voir config/vocabulaire.yml) ──
type_etude: rct-grand
domaines: [sepsis, infectiologie]
financement_industriel: non
insu: double-aveugle
zone_geographique: amerique-nord
nature_critere: mortalite
multicentrique: true
n_inclus: 2048
population: "Adultes suspects de sepsis, fébriles (≥ 38,0 °C) et hypotendus (PAS < 100 mm Hg), pris en charge par 4 services paramédicaux ontariens"
intervention: "Ceftriaxone 1 g IM en dose unique, injectée dans l'ambulance"
comparateur: "Placebo (NaCl 0,9 %) puis soins usuels aux urgences"
critere_principal: "Mortalité hospitalière jusqu'à J90"
effet:
  mesure: RR
  libelle: "RR de mortalité hospitalière"
  valeur: 0.97
  ic_bas: 0.81
  ic_haut: 1.17
  p: 0.77
effectifs:
  intervention: {evenements: 182, n: 1009}
  controle: {evenements: 186, n: 1011}
resultat: negatif
risque_biais: faible
acces: texte-integral

# ── Lecture en entonnoir ─────────────────────────────────────────
verdict: "Mortalité hospitalière 18,0 % vs 18,4 % (RR 0,97 ; 0,81–1,17)."
take_home: >-
  Dans l'ambulance, 1 g de ceftriaxone IM en dose unique ne réduit pas la
  mortalité hospitalière (18,0 % contre 18,4 %).

# ── Relecture ────────────────────────────────────────────────────
statut: publie
relecteur: Loïc Ragot-Cosnefroy
date_relecture: 2026-11-30
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Chez l'adulte suspect de sepsis, la ceftriaxone IM injectée dans l'ambulance réduit-elle la mortalité hospitalière par rapport au placebo suivi des soins usuels aux urgences ?

## Design & population

Cet essai factoriel 2 × 2, dont le second volet (PITSTOP-Fluids) est publié séparément, a été mené de 2020 à 2025 dans 4 services ontariens. Il incluait des adultes infectés, fébriles (≥ 38,0 °C) et hypotendus (PAS < 100 mm Hg), en excluant notamment les autres causes d'hypotension, les allergies aux céphalosporines ou à la pénicilline et les patients anticoagulés. Sur 4799 patients dépistés, 2091 ont été randomisés et 2048 analysés (1026 contre 1022). L'âge médian était de 75 ans, la PAS moyenne de 90,4 contre 92,1 mm Hg et le qSOFA ≥ 2 présent chez 72,5 % contre 72,8 %.

## Intervention vs comparateur

Les paramédicaux injectaient 1 g de ceftriaxone IM ou du NaCl 0,9 % en flacons identiques, en moyenne 37,1 contre 38,9 minutes après leur arrivée. À l'hôpital, 92,5 % contre 92,2 % ont reçu un antibiotique, en moyenne 247,3 contre 252,8 minutes après l'arrivée des paramédicaux, soit un avancement d'environ 3 heures.

## Critère de jugement principal

Le critère principal était la mortalité hospitalière jusqu'à J90. Les 17 secondaires couvraient la mortalité à J90, les suppléances, l'admission en réanimation, la durée de séjour, la microbiologie et la sécurité.

## Résultats clés

La mortalité hospitalière n'a pas différé : 182/1009 (18,0 %) contre 186/1011 (18,4 %), RR 0,97 (IC95 % 0,81–1,17 ; p = 0,77), différence de risque −0,4 % (−3,7 à 3,0). La mortalité à J90 (27,1 % contre 25,2 % ; RR 1,07 ; 0,93–1,24) et l'admission en réanimation (18,9 % contre 17,2 %) ne différaient pas non plus. Les cultures étaient moins souvent positives sous ceftriaxone (40,1 % contre 52,7 %), et les événements indésirables liés à l'injection, surtout des douleurs locales, plus fréquents (6,2 % contre 1,5 %).

## Méthodologie statistique

L'analyse principale, en mITT, conservait les 57 patients dont un critère d'exclusion a été découvert après la randomisation ; les patients sans critère principal ont été analysés en cas complets, sans imputation décrite. Avec 1020 patients par bras, la puissance était de 80 % pour une réduction absolue de 5 points. Les analyses de sensibilité concordaient.

## Limites & risques de biais

L'hypothèse de 5 points était ambitieuse et un effet de quelques points reste possible. Le contraste se limitait à environ 3 heures, chez des patients peu graves (18,9 % contre 17,2 % admis en réanimation) et sélectionnés (610 anticoagulés exclus, 376 éligibles non inclus sans motif), avec des données hospitalières pour 78,0 % seulement. Surtout, la ceftriaxone était donnée en dose unique de 1 g IM par des paramédicaux non médicalisés ; en France, la prise en charge préhospitalière est médicalisée (SMUR) avec antibiothérapie IV, d'où une transposabilité limitée. L'interaction avec PITSTOP-Fluids, testée, n'est pas significative (p = 0,82).

## Financement & liens d'intérêts

Financé par le CIHR et ICES, sans rôle des financeurs, l'essai compte 2 auteurs liés à l'industrie.

## Solidité

- **Risque de biais : faible** (placebo identique, double aveugle, critère objectif).
- **Validité externe :** 1 g IM en dose unique par des paramédicaux non médicalisés, contre SMUR et antibiothérapie IV en France : transposabilité limitée.
