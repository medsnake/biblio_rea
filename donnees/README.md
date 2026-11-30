# Données

`articles.csv` : tableau de tous les articles relus et publiés, une ligne par article.

- **Fichier généré, ne pas le modifier à la main** : il est recalculé et réenregistré ici
  automatiquement à chaque publication du site, à partir des fiches de `contenu/articles/`.
  Une modification manuelle serait écrasée.
- Pour changer les colonnes (ajouter, retirer, renommer, réordonner) : `config/tableau.yml`.
- Pour changer une étiquette (libellé d'un type d'étude, d'un domaine…) : `config/vocabulaire.yml` ;
  le tableau suit tout seul.
- Format : séparateur virgule, UTF-8, nombres avec un point. GitHub l'affiche comme un tableau
  consultable ; en Python : `pd.read_csv("donnees/articles.csv")`. Dans Excel en français, passer
  par *Données → À partir d'un fichier texte/CSV* et choisir le séparateur virgule.
- Également téléchargeable depuis la page Bibliothèque du site.
