# Relais Zotero — « Ajouter à Zotero » en un clic

Ce dossier contient le petit programme (`worker.js`) qui permet au lecteur de relier son compte
Zotero **sans copier de clé** : au premier clic, Zotero lui demande d'autoriser Réathèque, puis
l'article est ajouté à sa bibliothèque **avec le résumé en note**. Ensuite, un seul clic suffit
sur cet appareil.

Pourquoi un relais ? Zotero distribue ses autorisations par OAuth 1.0a, et ses adresses OAuth
refusent les appels venant directement d'une page web. Le relais fait cet échange à la place du
navigateur. Il **ne stocke rien** : la clé du lecteur passe une fois par le relais puis reste
dans son navigateur, comme avant.

Hébergement : Cloudflare Workers, offre gratuite (100 000 requêtes par jour, largement assez).

## Mise en service (une fois, ~10 minutes)

### 1. Enregistrer Réathèque comme application Zotero

1. Se connecter sur zotero.org, puis ouvrir https://www.zotero.org/oauth/apps
2. *Register a new application* :
   - **Application Name** : `Réathèque` (c'est ce que verra le lecteur sur la page d'autorisation)
   - **Application Type** : *Browser*
   - **Application Website** : `https://medsnake.github.io/biblio_rea`
   - **Callback URL** : l'adresse du relais suivie de `/retour` (à compléter après l'étape 2 ;
     on peut mettre provisoirement l'adresse du site)
3. Noter la **Client Key** et le **Client Secret** affichés.

### 2. Créer le relais sur Cloudflare

1. Créer un compte gratuit sur https://dash.cloudflare.com
2. *Workers & Pages* → *Create* → *Create Worker* → nom : `reatheque-zotero` → *Deploy*.
3. *Edit code* : remplacer tout le contenu par celui de `relais-zotero/worker.js`, puis *Deploy*.
4. *Settings* → *Variables and Secrets* → ajouter :
   | Nom | Type | Valeur |
   |---|---|---|
   | `ZOTERO_CLE_CLIENT` | Text | la Client Key |
   | `ZOTERO_SECRET_CLIENT` | **Secret** | le Client Secret |
   | `SITE_URL` | Text | `https://medsnake.github.io/biblio_rea` |
5. Noter l'adresse du relais, du type `https://reatheque-zotero.<sous-domaine>.workers.dev`.
   En l'ouvrant, on doit lire « Relais Zotero de Réathèque : en service. »
6. Revenir sur zotero.org/oauth/apps et mettre la Callback URL :
   `https://reatheque-zotero.<sous-domaine>.workers.dev/retour`

### 3. Activer le relais sur le site

Dans `config/site.yml`, renseigner `zotero_relais:` avec l'adresse du relais (sans `/retour`).
Le site se republie tout seul. Tant que ce champ est vide, l'ancien fonctionnement (clé collée à
la main) reste en place.

## Ce que voit le lecteur

1. Clic sur « Ajouter à Zotero ».
2. Première fois sur cet appareil : page zotero.org « Réathèque souhaite accéder à votre
   bibliothèque » (connexion à Zotero si besoin) → *Accept*.
3. Retour automatique sur la fiche : « ✓ Ajouté à votre bibliothèque Zotero, avec le résumé en
   note. » Zotero synchronise ensuite sur l'ordinateur, l'iPhone et l'iPad.

Droits demandés : lecture et écriture de la bibliothèque personnelle (nécessaires pour créer
l'article et sa note), aucun accès aux groupes. Le lecteur peut retirer l'autorisation à tout
moment sur https://www.zotero.org/settings/keys ; le site lui proposera alors de se reconnecter.

## Mettre à jour le relais

Après une modification de `worker.js`, recopier le fichier dans l'éditeur Cloudflare et
*Deploy*. Les tests se lancent avec `node relais-zotero/test.mjs` (aussi exécutés à chaque
publication sur GitHub).
