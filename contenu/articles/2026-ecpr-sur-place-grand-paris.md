---
# ── Identification ──────────────────────────────────────────────
id: 2026-ecpr-sur-place-grand-paris
titre_fr: "Stratégies de RCP extracorporelle pour l'arrêt cardiaque extrahospitalier réfractaire : ECPR sur place ou à l'hôpital"
revue: Critical Care
annee: 2026
doi: 10.1186/s13054-026-06421-y

# ── Fiche structurée (listes fermées : voir config/vocabulaire.yml) ──
type_etude: cohorte-prospective
domaines: [cardio, prehospitalier]
financement_industriel: non
insu: sans-objet
zone_geographique: france
nature_critere: composite-mortalite
multicentrique: true
n_inclus: 1031
population: "Adultes en arrêt cardiaque extrahospitalier réfractaire (≥ 20 min de réanimation spécialisée) avec ECMO VA tentée, registre populationnel du Grand Paris, 2011-2024"
intervention: "ECPR sur place par une équipe mobile unique (canulation chirurgicale)"
comparateur: "Transport sous RCP continue puis ECPR hospitalière (canulation percutanée échoguidée)"
critere_principal: "Survie avec CPC 1–2 à la sortie de l'hôpital"
effet:
  mesure: OR
  libelle: "OR ajusté de survie avec CPC 1–2 à la sortie"
  valeur: 2.3
  ic_bas: 1.4
  ic_haut: 3.9
resultat: positif
risque_biais: eleve
acces: texte-integral

# ── Lecture en entonnoir ─────────────────────────────────────────
verdict: "Survie avec CPC 1–2 13 % contre 6 % (OR ajusté 2,3 ; IC95 % 1,4–3,9)."
take_home: >-
  L'ECPR sur place est associée à une canulation plus précoce de 23 min et à une survie
  avec CPC 1–2 doublée (13 % contre 6 %), sans pouvoir la dissocier d'une équipe et
  d'un centre uniques.

# ── Relecture ────────────────────────────────────────────────────
statut: publie
relecteur: Loïc Ragot-Cosnefroy
date_relecture: 2026-12-01
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Sur un arrêt cardiaque extra-hospitalier réfractaire (ACEH), l'ECPR (extracorporal cardiopulmonary resuscitation, par ECMO VA) sur place est-elle associée, par rapport à l'ECPR hospitalière, à une meilleure survie avec Cerebral Performance Category (CPC) 1–2 à la sortie de l'hôpital ?

## Design & population

Ce registre populationnel couvre 6,8 millions d'habitants, de mai 2011 à août 2024. Étaient inclus les adultes en arrêt réfractaire à ≥ 20 min de réanimation spécialisée avec VA-ECMO tentée. Sur 52 505 ACEH, 1 251 ont eu une ECMO tentée ; après exclusion de 203 chocs cardiogéniques, 15 SDRA et 2 indications manquantes, 1 031 ECPR ont été analysées, 256 sur place (25 %) et 775 hospitalières (75 %). L'âge médian était de 50 ans, avec 16 % de femmes et 67 % de rythmes choquables. Le groupe sur place comptait plus de rythmes choquables (75 % contre 64 %) et moins de RACS transitoires (19 % contre 31 %).

## Intervention vs comparateur

Une équipe mobile unique canulait sur place par abord chirurgical, contre un transport sous RCP continue puis une canulation percutanée échoguidée ; la première ligne dépendait du département. Le délai RCP–ECPR était de 70 min [60–84] contre 93 min [75–113].

## Critère de jugement principal

Il s'agit de la survie avec CPC 1–2 à la sortie, cotée sur dossier par des investigateurs du registre. Secondaires :

- survie à la sortie de réanimation, de l'hôpital et à un an ;
- don d'organe après mort encéphalique ;
- complications de l'ECMO VA.

## Résultats clés chiffrés

La survie avec CPC 1–2 était de 34/256 (13 %) contre 43/775 (6 %) (p < 0,01). L'OR était de 2,3 (IC95 % 1,4–3,9) en régression multivariée et de 2,1 (1,1–4,1 ; p = 0,03) après appariement 1:1 sur 256 paires. La survie à la sortie de l'hôpital était de 16 % contre 8 %, la survie à un an différait (log-rank p < 0,01). Les complications globales étaient comparables (23 % contre 22 %, p = 0,86), mais l'échec de canulation était moins fréquent sur place (6 % contre 12 %) et le choc hémorragique au point de canulation plus fréquent (11 % contre 5 %), comme le don d'organe (11 % contre 2 %).

## Méthodologie statistique

L'analyse porte sur les ECPR tentées, selon la stratégie reçue, ajustée sur neuf covariables dont le délai RCP–ECPR, avec appariements.

## Limites & risques de biais

La confusion par indication est majeure : la sélection se fait sur le terrain ou à l'hôpital, et les patients récusés sont absents. La stratégie sur place est quasi colinéaire à une équipe et à un centre uniques. Ajuster sur le délai, médiateur probable, ne permet pas d'attribuer l'effet résiduel à l'« effet halo » invoqué par les auteurs. Le CPC est coté sans insu rapporté.

## Financement & liens d'intérêts

Bourse Ramsay Santé, rôle du financeur non précisé ; deux auteurs liés à Getinge ou Baxter.

## Solidité

- **Risque de biais : élevé** (confusion par indication, sélection asymétrique, colinéarité stratégie–centre).
- **Validité externe :** une seule équipe préhospitalière, zone urbaine dense (762 km²).
