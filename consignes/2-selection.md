# 2. Sélection : recrutement et liste courte du lundi

Exécuté par la tâche programmée « Biblio hebdo réa », chaque lundi à 7h15 (heure de Paris).
Le dépôt est cloné en lecture seule à cette étape.

## 2.1 Recrutement

**Fenêtre** : articles entrés dans PubMed au cours des 7 derniers jours, plus les articles cités
dans les newsletters reçues depuis 8 jours.

**Sources**, dans cet ordre :

1. **Newsletters de biblio.reatheque@gmail.com** : messages des 8 derniers jours (requête
   `newer_than:8d`), lus en entier. Expéditeurs connus :
   - BiBL[Réa] (beaucoteam@bibl.fr) : les articles marqués 🥇 sont recommandés par le relecteur ;
   - SFAR Jeunes (sfarjeunes@substack.com), rubrique « Point biblio ».

   Traiter de la même façon toute autre newsletter scientifique ; ignorer les mails non
   scientifiques. Identifier chaque article cité dans PubMed par son titre (DOI, PMID). Une
   sélection humaine est un signal de curation fort, même pour un article entré dans PubMed avant la
   fenêtre ; un 🥇 BiBL encore davantage.
2. **PubMed** via les E-utilities : WebFetch sur
   `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi` avec `db=pubmed`, `datetype=edat`,
   `reldate=7`, `retmax=200`, `retmode=json`, puis esummary ou efetch. Requête :

   ```
   (randomized controlled trial[pt] OR randomi*[tiab] OR meta-analysis[pt] OR systematic review[pt]
   OR meta-analy*[tiab]) AND (critical care[mh] OR critical illness[mh] OR intensive care units[mh]
   OR "intensive care"[tiab] OR ICU[tiab] OR "critically ill"[tiab] OR sepsis[tiab]
   OR "septic shock"[tiab] OR "cardiogenic shock"[tiab] OR ARDS[tiab]
   OR "mechanical ventilation"[tiab] OR "cardiac arrest"[tiab])
   ```
3. **Sommaires récents** de NEJM, Lancet, JAMA, BMJ, JAMA Internal Medicine, Lancet Respiratory
   Medicine, AJRCCM, Intensive Care Medicine, Critical Care Medicine, Critical Care, Annals of
   Intensive Care, Chest, Resuscitation ; Anesthesiology et BJA seulement pour des études de
   réanimation.
4. **Bibliographie mensuelle du Comité Réanimation de la SFAR**
   (https://sfar.org/comites/reanimation/bibliographie/, sélection la plus récente). SFAR Jeunes sur
   le web (https://sfarjeunes.substack.com/) seulement si aucun numéro n'est arrivé par mail.

Dédoublonner par DOI ou PMID. Écarter les articles déjà présents dans `contenu/articles/`.

## 2.2 Sélection

- **Périmètre** : réanimation adulte, médicale et chirurgicale, sans pondération thématique.
- **Exclure** : pédiatrie et néonatologie ; anesthésie et périopératoire hors réanimation ;
  protocoles d'essais ; analyses secondaires mineures ; lettres ; éditoriaux.
- **Priorité** : RCT, puis méta-analyses et revues systématiques ; ensuite taille et qualité,
  importance clinique, revue, présence dans une sélection humaine. Une revue narrative ou une étude
  observationnelle importante repérée par une newsletter peut entrer, après les RCT et
  méta-analyses.

## 2.3 Liste courte

Envoyer avec SendUserMessage une liste d'environ 12 candidats classés, dans ce format strict et
sans aucun autre texte.

- **Première ligne**, « **Sources lues** » : newsletters (expéditeur, date du numéro, nombre
  d'articles cités), nombre de résultats PubMed, autres sélections consultées. Si Gmail n'était pas
  disponible, le dire ici.
- **Puis deux lignes par candidat** :

  ```
  N. Titre original — Revue · type d'étude · N = … · source(s) de repérage · accès
  Pourquoi : raison du choix en une demi-ligne. Résultat : résultat principal d'après l'abstract en une ligne, avec le chiffre clé s'il est disponible.
  ```

  Mettre le lien DOI ou PubMed sur le titre. L'accès vaut « PDF libre » avec le lien (PMC,
  Europe PMC ou éditeur), ou « PDF à fournir ». Vérifier l'accès libre via PMC ou Europe PMC
  (https://www.ebi.ac.uk/europepmc/webservices/rest/search) ; ne jamais inventer un lien.
- **Dernière ligne** : « Réponds avec les numéros choisis et joins les PDF marqués « à fournir ». »

Puis terminer le tour. Aucun résumé avant la réponse de Loïc. Conserver la liste courte (titres et
liens) : elle servira aux `non_retenus` du numéro (`4-publication.md`).
