---
# ── Identification ──────────────────────────────────────────────
id: 2026-onscene-ecpr-heliportee
titre_fr: "ECPR préhospitalière dans l'arrêt cardiaque extrahospitalier réfractaire (OnScene)"
acronyme: OnScene
revue: New England Journal of Medicine
annee: 2026
doi: 10.1056/NEJMoa2602919

# ── Fiche structurée (listes fermées : voir config/vocabulaire.yml) ──
type_etude: autre
domaines: [cardio, prehospitalier]
financement_industriel: non
insu: ouvert
zone_geographique: europe
nature_critere: mortalite
multicentrique: true
n_inclus: 231
population: "Adultes de 18 à 50 ans en arrêt cardiaque extrahospitalier réfractaire (rythme choquable ou dissociation électro-mécanique sur suspicion d'embolie pulmonaire, arrêt témoin ou signes de vie), 4 stations HEMS néerlandaises"
intervention: "Capacité d'ECPR (ECMO VA) sur place par l'équipe HEMS, phase ECMO d'une étude non randomisée en stepped-wedge"
comparateur: "Soins conventionnels (ECPR hospitalière possible)"
critere_principal: "Survie à la sortie de l'hôpital"
effet:
  mesure: OR
  libelle: "OR de survie à la sortie de l'hôpital"
  valeur: 2.72
  ic_bas: 1.59
  ic_haut: 4.66
  p: 0.002
resultat: positif
risque_biais: eleve
acces: texte-integral

# ── Lecture en entonnoir ─────────────────────────────────────────
verdict: "Survie à la sortie 40 % contre 20 % (OR 2,72 ; IC95 % 1,59–4,66)."
take_home: >-
  La capacité d'ECPR héliportée est associée à une survie doublée (40 % contre 20 %),
  mais ce schéma non randomisé, en sous-effectif et déséquilibré, n'établit pas de
  lien causal.

# ── Relecture ────────────────────────────────────────────────────
statut: publie
relecteur: Loïc Ragot-Cosnefroy
date_relecture: 2026-12-01
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Chez l'adulte de 18 à 50 ans en arrêt cardiaque extrahospitalier réfractaire, équiper les hélicoptères médicalisés (HEMS) pour une ECPR (extracorporal cardiopulmonary resuscitation, soit une ECMO VA) sur place améliore-t-il la survie à la sortie de l'hôpital par rapport aux soins conventionnels ?

## Design & population

Dans cette étude nationale néerlandaise, les quatre stations HEMS sont passées de la phase conventionnelle à la phase ECMO dans un ordre prédéfini, non tiré au sort. Il fallait un rythme choquable (ou une dissociation électro-mécanique sur suspicion d'embolie pulmonaire), un arrêt témoin ou des signes de vie, et un arrêt dépassant 20 min après l'engagement et chez des patients entre 18 et 50 ans. Étaient exclus un EtCO₂ < 1,2 kPa (9 mmHg) et un centre ECMO à moins de 30 min. Sur 3362 engagements, 1722 (51 %) ont été annulés et 1409 des 1640 patients restants exclus, d'où 231 inclus, 144 en intervention et 87 en groupe conventionnel. L'âge médian était de 44 ans, avec plus d'hommes (77 % contre 64 %) et de FV/TV (89 % contre 75 %) dans le groupe intervention.

## Intervention vs comparateur

L'équipe HEMS tentait la canulation échoguidée après 20 min d'arrêt réfractaire, chez 98 patients (68 %). Dans le groupe conventionnel, 24 patients (28 %) ont eu une ECPR hospitalière. Le délai médian jusqu'au débit ECMO était de 45 contre 77 min.

## Critère de jugement principal

Survie à la sortie de l'hôpital ; seul critère secondaire, le Cerebral Performance Category (CPC) à 6 mois, évalué sans aveugle par un intensiviste.

## Résultats clés chiffrés

La survie était de 57/144 (40 %) contre 17/87 (20 %), OR 2,72 (IC95 % 1,59–4,66 ; p = 0,002), 2,66 (1,56–4,55) après ajustement. Un CPC 1–2 à 6 mois concernait 51/141 (36 %) contre 11/85 (13 %), OR 4,22 (2,82–6,32), sHR en risques concurrents 2,86 (1,55–5,28). Dans les rythmes choquables, la survie était de 54/128 (42 %) contre 16/65 (25 %). La canulation échouait dans 15/98 (15 %) contre 4/24 (17 %) des cas, avec un saignement mortel chez 1/98 contre 2/24.

## Méthodologie statistique

Analyse en intention de traiter. Le critère principal était complet ; le CPC manquait chez 3 et 2 patients (cas complets). Sur 390 patients prévus (puissance de 90 % pour 35 % contre 19 %), 231 ont été inclus.

## Limites & risques de biais

La phase ECMO succédant toujours à la phase conventionnelle, l'effet est confondu avec le temps calendaire. L'inclusion, décidée sans aveugle, expose à une sélection que suggèrent les déséquilibres de rythme et de sexe. L'effectif est inférieur au prévu. Le CPC repose sur un seul évaluateur non aveugle, et la durée d'arrêt sans ECMO n'est connue que chez 52 et 18 patients.

## Financement & liens d'intérêts

Ministère néerlandais de la Santé ; liens d'intérêts non précisés dans l'article.

## Solidité

- **Risque de biais : élevé** (ordre non randomisé, inclusion non aveugle, déséquilibres initiaux).
- **NNT ≈ 5** ; **indice de fragilité = 7** (24/87 survivants au lieu de 17/87 donnent p = 0,067 au test de Fisher).
- **Validité externe :** patients jeunes, arrêts témoins, rythmes surtout choquables, pays couvert en 30 min par hélicoptère.
