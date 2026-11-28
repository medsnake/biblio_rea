---
id: 2026-seuil-pf-ventilation-assistee
titre_fr: "Passage de la ventilation contrôlée à la ventilation assistée selon des seuils de PaO2/FiO2 et la PEP : une émulation d'essai cible"
revue: Critical Care
annee: 2026
date_publication: 2026-08-20
reference: "30:594"
doi: 10.1186/s13054-026-06275-4

type_etude: essai-emule
niveau_preuve: 3
domaines: [respiratoire]
multicentrique: false
n_inclus: 1635
population: "Adultes sous ventilation contrôlée depuis ≥ 48 h avec PaO2/FiO2 < 300 mmHg (MIMIC-IV, Beth Israel Deaconess, Boston)"
intervention: "Passage en ventilation assistée dès PaO2/FiO2 > 250 mmHg (régime 9)"
comparateur: "Passage dès PaO2/FiO2 > 150 mmHg (régime 1) ou > 200 mmHg (régime 5)"
critere_principal: "Délai jusqu'à l'extubation réussie (RMTL à J28, décès en risque concurrent)"
effet:
  mesure: diff-jours
  libelle: "Retard d'extubation réussie, seuil > 250 vs > 150 mmHg"
  valeur: 2.3
  ic_bas: 0.8
  ic_haut: 4.2
resultat: positif
risque_biais: non-evalue
acces: texte-integral

verdict: "Un seuil > 250 mmHg retarde l'extubation réussie de 2,3 jours vs > 150 mmHg ; pas de différence de mortalité."
take_home: >-
  Dans cette émulation d'essai sur 1635 patients, attendre une PaO2/FiO2 > 250 mmHg
  pour passer en ventilation assistée est associé à une extubation réussie plus
  tardive d'environ 2,3 jours qu'un seuil à 150 mmHg, sans différence de mortalité.
  La modulation du seuil par la PEP reste exploratoire.

statut: brouillon
relecteur:
date_relecture:
avis_relecteur:
genere_par: "Claude, consignes du projet V0"
---

## Question (PICO)

Chez l'adulte ventilé en mode contrôlé depuis au moins 48 h, quel seuil de PaO2/FiO2 (150, 200 ou 250 mmHg), éventuellement modulé par le niveau de PEP, minimise le délai jusqu'à l'extubation réussie ? Le seuil sert à décider le passage en ventilation assistée, la mortalité étant le critère secondaire.

## Design & population

Les auteurs émulent un essai randomisé hypothétique à partir de MIMIC-IV v3.1 (2008–2022). Cette base provient d'un seul centre, le Beth Israel Deaconess de Boston. Étaient éligibles les patients de plus de 16 ans sous ventilation contrôlée depuis au moins 48 h, avec au moins une PaO2/FiO2 < 300 mmHg. Étaient exclus :

- les patients hors réanimation ;
- les patients avec une décision de non-réanimation ;
- les ventilations pour traumatisme crânien, autre cause neurologique aiguë ou protection des voies aériennes.

Au total, 1635 patients ont été inclus : âge médian 61 ans (48–72), PaO2/FiO2 médiane 215 mmHg (162–257), PEP médiane 8 cmH2O (5–12), sepsis ou choc septique chez 41,4 %. L'analyse de sensibilité à 24 h de ventilation contrôlée, hors patients chirurgicaux, porte sur 2866 patients.

## Stratégies comparées

Neuf régimes dynamiques sont comparés : on passe en ventilation assistée dès que la PaO2/FiO2 dépasse un seuil de 150, 200 ou 250 mmHg. Le seuil peut différer selon que la PEP est < 8 ou ≥ 8 cmH2O, en l'absence de curarisation. Les régimes 1, 5 et 9 correspondent aux seuils uniques de 150, 200 et 250 mmHg. Le passage en mode assisté est défini par un mode assisté pur, ou par une fréquence spontanée > 10/min ou supérieure à la fréquence réglée. Il est jugé conforme s'il survient dans les 6 h suivant le franchissement du seuil. L'échec est défini par un retour en ventilation contrôlée dans les 72 h. Les PaO2/FiO2 manquantes sont imputées à partir de la SpO2/FiO2 ; c'était le cas pour 45 % des valeurs initiales.

## Critère de jugement principal

Le critère principal est le délai jusqu'à l'extubation réussie, exprimé en RMTL à J28 (restricted mean time lost). Une valeur plus élevée signifie une extubation plus précoce. L'extubation réussie est une extubation sans réintubation ni décès à 7 jours, ou une sortie de réanimation sans ventilation invasive dans les 7 jours. Le décès est traité en événement concurrent. Le critère secondaire est la mortalité cumulée à J28.

## Résultats clés

Les régimes 1 (> 150 mmHg ; RMTL 19,6 jours, IC95 % 18,6–20,9) et 5 (> 200 mmHg ; 19,8 jours, 18,5–21,1) ne diffèrent pas. Le régime 9 (> 250 mmHg ; 17,4 jours, 15,9–18,6) retarde l'extubation réussie de 2,3 jours par rapport au régime 1 (IC95 % 0,8–4,2) et de 2,4 jours par rapport au régime 5 (1,1–4,0). Parmi les régimes dépendants de la PEP, exploratoires, le régime 4 (> 150 mmHg si PEP < 8, > 200 mmHg si PEP ≥ 8) a l'estimation la plus favorable (20,1 jours, 18,8–21,3). Dans la cohorte à 24 h, le régime 1 est le plus favorable (22,0 jours, 21,2–22,8). Le régime 5 y retarde l'extubation de 0,9 jour (0,2–1,6) et le régime 9 de 1,8 jour (0,8–2,8). La mortalité à J28 ne diffère entre aucun régime ; les valeurs ne figurent que dans le supplément. En pratique observée, le premier passage survenait à une médiane de 28 h (11–61) après l'éligibilité. Il échouait dans 54 % des cas, avec un délai médian d'échec de 6 h (3–17).

## Méthodologie statistique

Les auteurs utilisent une approche clone–censure–pondération. Chaque patient est cloné dans les 9 régimes, puis censuré dès qu'il dévie du régime assigné. La censure informative est corrigée par des poids IPCW stabilisés, mis à jour toutes les 6 h. Les facteurs d'ajustement sont la PEP, la pression motrice, la fréquence réglée, le volume courant, le pH, la PaCO2, la PaO2/FiO2, le SOFA cardiovasculaire, la durée de ventilation et le niveau de sédation. L'estimateur est celui d'Aalen-Johansen, avec IC par bootstrap en grappes (150 itérations) et imputation des données manquantes à chaque itération. L'effet estimé est de type per protocol. L'équilibre des covariables est jugé sur une différence standardisée ≤ 0,1. Seules les comparaisons entre les régimes 1, 5 et 9 sont inférentielles, les autres étant explicitement exploratoires. Trois analyses de sensibilité ont été menées : passages en mode assisté pur, absence d'imputation SpO2/FiO2, et cohorte à 24 h. Aucun calcul de puissance n'est rapporté et aucun protocole préenregistré n'est mentionné.

## Limites & risques de biais

Il s'agit de données observationnelles d'un centre américain unique. La confusion résiduelle est probable : type et dose de sédatifs, préférence du clinicien et raisons non documentées des retours en mode contrôlé. Le chevauchement entre régimes est massif : 3 % seulement des patients ne sont compatibles qu'avec un régime, et 22 % le sont avec les neuf. Sur les 310 patients ayant changé de mode, seuls 64, 22 et 43 sont propres respectivement aux régimes 1, 5 et 9. Les contrastes reposent donc sur peu d'observations discordantes. La PaO2/FiO2 initiale élevée fait que beaucoup de patients sont déjà au-dessus du seuil à l'éligibilité. L'imputation SpO2→PaO2 est peu fiable pour une SpO2 haute, et les données manquantes sont nombreuses (PaCO2 42 %, compliance 83 %). L'équilibre est insuffisant pour les régimes associant un seuil bas à une PEP haute. Le critère « extubation réussie » inclut la sortie de réanimation, et les seuils < 150 mmHg n'ont pas été testés. Le bénéfice proposé d'un seuil à 200 mmHg sous PEP ≥ 8 repose sur une analyse exploratoire, non confirmée dans la cohorte à 24 h.

## Financement & liens d'intérêts

Il n'y a pas de financement spécifique à l'étude. C. Reep est financée par ZonMw et A. Jonkman par une bourse ZonMw Veni (09150162210061). A. Jonkman déclare aussi des financements de Pulmotech, Health~Holland, Liberate Medical, Finapres et du Netherlands eScience Center. L. Heunks déclare des honoraires de conseil de Liberate Medical, des honoraires d'orateur de Mindray et des financements de l'ERS et de ZonMw. Ces liens figurent dans la rubrique financement alors que la rubrique « Competing interests » déclare l'absence de conflit : c'est une incohérence.
