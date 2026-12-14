# Manuel des règles

[Accueil](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

La règle est un objet JSON. Elle ne sauvegarde pas le contenu, mais enregistre plutôt la méthode d'obtention du contenu: adresse, mode requête, nœuds de liste, sélection de champs, liens de rupture de page et nécessaire JavaScript .

## Quatre phases de la page au contenu

| Phase | Champs d'adresse | Liste des champs | Produit principal |
| --- | --- | --- | --- |
| Rechercher | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Trouvé | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Une courte recommandation de jeu. | `recommendUrl` | `recommendFeed.list` ou `discoverList` | Productions, dramatiques et sources de distribution |
| Sommaire | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Texte | `contentUrl` | Pas de champ de liste séparé | `contentItems` |

Les résultats de la phase précédente seront intégrés à la phase ultérieure :

- Recherche/découverte `*Result` Habituellement, les détails de l'œuvre sont les adresses. `itemOpenMode: "directContent"` , ou une adresse de chapitre ou un lien médiatique direct.
- La phase répertoire peut être utilisée pour cette adresse en `chapterUrl` ; laissez-le vide `chapterUrl` le demande directement.
- `chapterResult` est le résultat d'un chapitre qui est disséqué par chaque noeud du chapitre et peut être une adresse, un ID ou une chaîne structurée pour utilisation au `contentUrl` .
- `chapterPayload` Les données textuelles originales qui sont retournées avec la réponse du répertoire peuvent être extraites du nœud actuel du chapitre.
- Si `chapterPayload` est valide, TaleMix ignore la requête de contenu et analyse le résultat avec `contentItems`. Sinon, la requête utilise `contentUrl` ou, si ce champ est vide, directement `chapterResult`.

## Trois types d'expression des règles

### 1. Règles d ' adresse

renvoie URL , ou saute ou saute les requêtes dans les mots `searchUrl` , `chapterUrl` , `contentUrl` .

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

Pour plus de détails. [Règles d'adresse et de demande](02-address-and-request.md)。

### Règles d'extraction des éléments

Retourne des éléments ou une liste de JSON noeuds dans des champs de liste tels que `searchList` , `discoverList` , `chapterList` .

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Règles de prise de valeur

Retourne texte, attributs, HTML , URL , liste ou objet structuré dans les mots `searchName` , `chapterResult` , `contentItems` .

```text
.title@text
a@href
#content@html
$.data.name
```

Pour plus de détails. [Sélecteur & Valeurs](03-selectors-and-values.md)。

## Le Chocker est relatif à celui qui l'exécute.

- `searchList` / `discoverList` / `chapterList` ont répondu à l'ensemble de la mise en oeuvre.
- `searchName` , `searchAuthor` , `searchResult` , etc., exécutent actuellement `searchList` éléments.
- `discover*` champs sont exécutés par rapport à l'élément actuel `discoverList`.
- `chapterName` , `chapterResult` , `chapterPayload` , `chapterLock` , par opposition à l'exécution d'éléments `chapterList` en cours; `chapterResult` et `chapterPayload` , au moins un achevé.
- `contentItems` Répondre à l'exécution par rapport au texte; où il y a `chapterPayload` , par rapport aux résultats.
- Sélectionnez la valeur de `@js:` dans la chaîne arrière du sélecteur à exécuter séparément pour chaque valeur retournée à l'étape précédente.

## Itinéraire d'apprentissage

- Il suffit de commencer à écrire les règles:[Dictionnaire de champ](01-fields.md) → [Sélecteur](03-selectors-and-values.md) → [Exemple complet](07-examples.md)。
- La chanson, le podcast ou le livre audio:[Ressource de lecture audio](01-fields.md#audio-playback)。
- Vidéo courte, prévisualisation ou lecture complète:[La recommandation de jeu court.](11-short-drama-recommendations.md)。
- POST , en-tête ou GBK requis:[Adresses et demandes](02-address-and-request.md)。
- Calculer, déchiffrer ou assembler API est nécessaire:[JavaScript Règle](04-javascript.md)。
- Le texte de recherche/catalogue/corps a la page suivante:[Séance de pause-page](05-pagination-and-session.md)。
- Les images comiques doivent être référencées ou déchiffrées par AES :[Photos et transformations](06-images-and-transforms.md)。
- Il y a beaucoup de lits de dessin ou de dessins différents sur la même page:[Lignes et dessins de comic-photo](06-images-and-transforms.md#manga-image-lines)。
- _Autres organisateurs[Erreurs fréquentes et quête](08-troubleshooting.md)。

## Recommandé et compatible

Le document utilise deux étiquettes :

- ** Recommandé**: Clarté du moteur actuel des règles de typologie, p.ex. objet structuré, objet structuré.
- ** L'ancienne version est compatible **: L'écriture conservée pour l'importation de l'ancienne règle ESO /Ikan, p.ex. `@headers{...}` suffixe d'image, `searchKey` , `searchPage` . La nouvelle règle peut être utilisée, mais il n'est pas recommandé de continuer à étendre ces protocoles de chaîne.


## Demandes de connexion et d'accès

Source pour se connecter : Lire [Harmoniser la configuration d'authentification](09-authentication.md). La nouvelle règle utilise `auth` ; le site web du code d'authentification peut utiliser `webview` + `cookieMode: "all"` pour déclarer quelles opérations nécessitent une connexion avant `requiredFor` . La preuve réelle est de le garder indépendamment du côté client, le chapitre `chapterLock` maintient la syntaxe originale.


Configuration du domaine de sauvegarde Voir [backupHosts : restrictions de co-implantation et d'authentification](10-backup-hosts.md)。
