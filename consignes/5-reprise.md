# 5. Reprise : « reprends la biblio de la semaine »

À appliquer quand Loïc ouvre une nouvelle discussion dans le projet « Bibliographie hebdomadaire »
avec cette phrase (ou une phrase équivalente). L'ancienne discussion ne sert pas : l'état de la
semaine est dans le doc (articles non publiés) et dans le dépôt (articles publiés), voir
`1-cadre.md`.

1. **Rattacher le dépôt** (add_repo : owner medsnake, repo biblio_rea, access push), le cloner, lire
   `README.md`, puis `contenu/numeros/` et le statut des articles de la semaine dans
   `contenu/articles/`. Si l'accès en écriture est refusé, le dire en une ligne : les corrections
   dans le doc restent possibles, la publication attendra.
2. **Retrouver le doc de la semaine** : lister les artifacts et prendre celui dont le titre est
   exactement « Biblio réa — semaine du JJ/MM/AAAA » avec la date la plus récente. Ignorer les titres
   qui ont un suffixe (par exemple « (nouvelles consignes) »). Si plusieurs docs ont exactement ce
   titre, prendre le plus récemment modifié et signaler les doublons à Loïc. Le lire avec le
   connecteur Claude Docs : une section porte la ligne « Publié sur le site le … » quand l'article
   est déjà publié.
3. **Envoyer un état en quelques lignes**, sans rien d'autre : le lien du doc, puis pour chaque
   article son numéro, son titre court et son statut (publié / à relire dans le doc). Ne pas renvoyer
   les résumés.
4. **Demander à Loïc ce qu'il veut faire**, puis appliquer `4-publication.md` : correction dans le
   doc, « ok N », ou modification d'un article publié.

Si un PDF est nécessaire pour vérifier un chiffre ou remplir la fiche, le demander à Loïc et le
lire en texte (`pdftotext`), pas page par page en image.
