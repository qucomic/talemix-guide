# Guide des règles

[Accueil](README.md) · **Langue** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

Une règle décrit comment TaleMix trouve et lit le contenu d'une source. Ce guide couvre les principaux champs, test du flux de travail, et cas d'échec courants.

## Importation et essai

Ouvrez les paramètres, puis la gestion des règles. Utilisez Importer pour sélectionner un fichier JSON. Vous pouvez aussi coller JSON dans la boîte de dialogue d'importation. Importez le paquet d'exemples, activez la règle que vous voulez, et essayez-la dans le débogage de la règle avant de l'éditer.

Un fichier JSON peut contenir un objet de règle ou un tableau d'objets de règle. Donnez à chaque règle un identifiant unique et un nom lisible. Testez la recherche et la découverte indépendamment, puis vérifiez les chapitres et le contenu dans cet ordre.

## Champs de règles et flux de contenu

Utilisez un identifiant stable, un nom d'affichage, une URL source et un type de contenu. Activez la recherche et la découverte séparément. Les noms de champs ci-dessous sont des touches JSON littérales.

La recherche et la découverte produisent un titre et une adresse de résultat. L'adresse ouvre la page de détail par défaut. Les règles de chapitre transforment cette page en liens de chapitre. Les règles de contenu transforment une réponse de chapitre en texte, images ou médias jouables.

Si le champ de requête de chapitre est vide, le moteur peut utiliser l'adresse de travail sélectionnée. Si le champ de requête de contenu est vide, le moteur peut utiliser l'adresse de chapitre sélectionnée. Pour un seul élément jouable, le mode de contenu direct peut sauter la liste des chapitres.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Adresses et demandes

Une adresse peut être absolue ou relative à la source. Le moteur résout les résultats relatifs dans le contexte de la réponse qui les a produits. Construisez des requêtes avec les variables de mot-clé et de page. Ajoutez une entrée de découverte et confirmez que sa sélection ouvre l'URL attendue.

Utilisez un objet request lorsqu'un endpoint a besoin d'une méthode HTTP, d'en-têtes ou d'un corps au-delà d'une simple URL. Gardez les encodages de requête et de réponse séparés lorsqu'une source plus ancienne en a besoin.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Sélecteurs et valeurs

Utilisez CSS pour correspondre à des listes HTML et extraire du texte ou des attributs. Les sélecteurs de champ s'exécutent contre chaque nœud de résultat, de sorte qu'un sélecteur qui fonctionne contre une page entière peut ne rien produire à l'intérieur d'un élément. XPath et JSONPath sont également pris en charge pour les types de réponse appropriés.

Vérifiez que les sélecteurs de titres et de résultats retournent des valeurs pour le même élément. Le texte, les liens et les images ont des extracteurs différents. Pour les réponses JSON, inspectez la structure réelle avant d'écrire un chemin.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## Traitement JavaScript

Utilisez JavaScript lorsqu'une demande ou une valeur extraite nécessite une transformation que les sélecteurs ne peuvent pas exprimer. Testez le sélecteur d'abord, puis ajoutez la plus petite transformation nécessaire. Retournez une valeur du type attendu par le champ de réception.

Les helpers partagés peuvent être déclarés dans le script de session. Gardez leur entrée explicite et gardez les identifiants hors des scripts et des exemples. Une transformation de champ peut recevoir la valeur actuelle extraite.

```text
loadJs
.title@text@js:String(result).trim()
```

## Pagination et sessions

Les champs de la page suivante doivent renvoyer une adresse suivante réelle de la réponse actuelle. Arrêtez lorsque l'adresse est vide. Testez les deux premières pages et la dernière page pour attraper les résultats dupliqués, un curseur répété ou un lien qui retourne à la première page.

Si un résultat ne fonctionne qu'après la réouverture d'un navigateur, vérifiez si les requêtes ont besoin de la même session de règle et si la source nécessite la connexion.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Romans, manga, vidéo et audio

Une règle nouvelle renvoie du texte lisible. Une règle manga renvoie des URLs d'image ou des objets ressources d'image. Le lecteur garde l'ordre retourné par la règle, donc cochez l'ordre de page avant d'ajouter la pagination ou les transformations d'image.

Les règles vidéo et audio peuvent renvoyer une URL multimédia jouable ou un objet de ressource pris en charge. Une page Web qui intègre un lecteur et un fichier multimédia jouable sont des sorties différentes. Vérifiez la demande multimédia, le format et les en-têtes requis dans le lecteur.

Une ressource d'image peut spécifier une URL et des en-têtes. Ajouter une transformation d'image uniquement lorsque la source l'exige et que le client prend en charge la transformation. Commencez par une règle d'image simple de travail avant de permettre un traitement supplémentaire.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## Authentification du site

Une règle peut décrire une méthode de connexion de site. L'objet d'authentification définit la méthode et où elle s'applique. L'utilisateur final entre des identifiants via le flux de connexion de la règle d'application.

Gardez les mots de passe, les cookies de session et les jetons d'accès en dehors de JSON partagé. Utilisez explicitement les origines HTTPS de confiance pour les requêtes authentifiées et testez le flux de connexion par rapport à un service que vous administrez.

```text
auth.version
auth.entries
auth.inject
```

## Hôtes de sauvegarde

Définir un hôte de sauvegarde uniquement lorsqu'il sert la même structure source. Vérifier séparément ses URLs, les sélecteurs et les réponses des médias. Conserver les restrictions de connexion et d'origine vis-à-vis des paramètres pour lesquels ils ont été conçus.

```text
backupHosts
```

## Recommandations à court terme

Définir l'adresse d'entrée de la recommandation et mapper les éléments de flux. Un flux dédié peut mapper les prévisualisations, les listes d'épisodes et un curseur; une règle plus simple peut réutiliser les champs de découverte lorsque leur sortie correspond au flux.

```text
recommendUrl
recommendFeed
```

## Dépannage

Commencez par la première étape défaillante. Vérifiez l'URL et l'état de la demande, puis vérifiez le sélecteur de liste, les champs d'article et le sélecteur de contenu final. Comparez un élément réussi avec un élément défaillant en utilisant les réponses d'échantillon sauvegardées.

Pour les résultats vides, vérifiez si le serveur a renvoyé une page de connexion, une page d'erreur ou un autre format de réponse. Un statut HTTP réussi ne garantit pas que la réponse contient du contenu.

Lorsque vous partagez un rapport de bogue, incluez la version de l'application, le type de contenu, l'étape échouée et une règle minimale ou une réponse expurgée.

## Télécharger les règles d’exemple

Ces règles d'exemple utilisent des sélecteurs CSS et des luminaires HTML simples. Lisez le JSON pour chaque type de contenu, ou importez le paquet combiné.

[Les quatre exemples](../../rule_example/all.json) · [Romans](../../rule_example/novel.json) · [Mangas](../../rule_example/manga.json) · [Vidéos](../../rule_example/video.json) · [Audio](../../rule_example/audio.json)

Lors de l'hébergement de ce site, définissez l'URL de base publique au moment de la construction pour générer des fichiers d'importation qui pointent vers vos installations hébergées.
