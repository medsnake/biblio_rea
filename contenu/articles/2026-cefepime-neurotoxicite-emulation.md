---
# ── Identification ──────────────────────────────────────────────
id: 2026-cefepime-neurotoxicite-emulation
titre_fr: "Céfépime contre pipéracilline-tazobactam ou méropénem et risque de delirium ou de neurotoxicité chez l'adulte hospitalisé pour infection aiguë : deux émulations d'essai cible"
revue: Critical Care
annee: 2026
doi: 10.1186/s13054-026-06438-3

# ── Fiche structurée (listes fermées : voir config/vocabulaire.yml) ──
type_etude: essai-emule
domaines: [infectiologie, sedation]
financement_industriel: non
insu: sans-objet
zone_geographique: amerique-nord
nature_critere: morbidite
multicentrique: true
population: "Adultes infectés admis par les urgences dans 14 hôpitaux américains (2023-2024), traités d'emblée par céfépime, pipéracilline-tazobactam ou méropénem ; 4 447 et 1 262 paires appariées"
intervention: "Céfépime (2 g/8 h, adapté à la fonction rénale)"
comparateur: "Pipéracilline-tazobactam (essai principal) ou méropénem"
critere_principal: "Delirium ou neurotoxicité codés en CIM-10, non présents à l'admission"
effet:
  mesure: RR
  libelle: "RR de delirium ou de neurotoxicité, céfépime contre pipéracilline-tazobactam"
  valeur: 0.99
  ic_bas: 0.80
  ic_haut: 1.22
resultat: negatif
risque_biais: eleve
acces: texte-integral

# ── Lecture en entonnoir ─────────────────────────────────────────
verdict: "Delirium ou neurotoxicité codés : RR 0,99 (IC95 % 0,80–1,22) contre pipéracilline-tazobactam."
take_home: >-
  Le céfépime n'est probablement pas associé à plus de delirium ou de neurotoxicité
  codés que la pipéracilline-tazobactam (RR 0,99 ; 0,80–1,22) et que le méropénème.

# ── Relecture ────────────────────────────────────────────────────
statut: publie
relecteur: Loïc Ragot-Cosnefroy
date_relecture: 2026-12-01
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Chez l'adulte infecté traité d'emblée (urgences ou 12 premières heures de réanimation), le céfépime augmente-t-il le delirium ou la neurotoxicité acquis à l'hôpital par rapport à la pipéracilline-tazobactam (essai principal) ou au méropénem ?

## Design & population

Les auteurs réalisent deux essais émulés sur données observationnelles : céfépime vs tazocilline et céfépime vs méropénème. Cette émulation d'essai exploite les dossiers de 14 hôpitaux américains, dont un universitaire, sur 2023-2024. Sur 104 943 admissions avec antibiotique, 27 745 ont reçu une des trois molécules dans la fenêtre et 17 446 restaient éligibles : 11 737 sous céfépime, 4 447 sous pipéracilline-tazobactam et 1 262 sous méropénem, d'où 4 447 et 1 262 paires. Étaient exclus :

- les entrées hors urgences et les transferts ;
- les séjours d'un jour ou moins ;
- les delirium ou neurotoxicités présents à l'admission (27 745 → 17 464) ;
- les hospitalisations dans les 7 jours précédents.

L'âge moyen était de 62,0 ans ; après appariement, on comptait 14 % contre 13 % de réanimation à J1 et 3 % contre 2 % de ventilation mécanique.

## Intervention vs comparateur

Le céfépime (2 g/8 h) était comparé à la pipéracilline-tazobactam (4,5 g/6 h) ou au méropénem (1 g/8 h ou 500 mg/6 h), adaptés à la fonction rénale, sans dosage plasmatique, pour une exposition médiane de 3 jours.

## Critère de jugement principal

Le critère combinait delirium et neurotoxicités (myoclonies, agitation, convulsions) codés en CIM-10 « non présents à l'admission » ; les secondaires étaient le delirium seul, la neurotoxicité seule, le décès à J30 et la durée de séjour.

## Résultats clés chiffrés

Contre pipéracilline-tazobactam : 177 contre 179 événements, 0,64 pour 100 patients-jours dans chaque bras (RR 0,99 ; IC95 % 0,80–1,22) ; contre méropénem, 60 contre 55 (RR 1,09 ; 0,75–1,59). Le delirium seul (RR 1,02 ; 0,79–1,30) et le décès à J30, 5,8 % contre 5,4 % (RR 1,06 ; 0,89–1,26), ne différaient pas. En per-protocole, le RR du delirium atteignait 1,25 (0,94–1,67).

## Méthodologie statistique

L'appariement 1:1 au plus proche voisin, sans remise, sur score de propension logistique visait une SMD < 0,1 ; l'analyse, en intention de traiter, portait sur toute la population appariée.

## Limites & risques de biais

Le critère repose sur un codage administratif, non validé pour la neurotoxicité et peu sensible. L'équilibre reste imparfait pour l'origine abdominale, 11 % contre 21 % (SMD 0,23), et le score ignore gravité, créatininémie et sédatifs : confusion par indication probable. Les crossovers atteignent 11,2 % et 13,6 % des bras comparateurs.

## Financement & liens d'intérêts

Aucun financement externe, un auteur soutenu par la Foundation for Barnes-Jewish Hospital, aucun lien d'intérêts déclaré.

## Solidité

- **Risque de biais : élevé** (confusion par indication non maîtrisée, critère codé peu sensible).
- **Validité externe :** patients américains admis par les urgences, peu graves (2-3 % ventilés), traités 3 jours : transposabilité limitée à une réanimation française.
