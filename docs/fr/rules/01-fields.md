# Référence des champs

Cette page énumère les champs du modèle `Rule` actuel par phase d'implémentation. Une chaîne vide indique habituellement que la capacité n'est pas activée ou que la valeur par défaut en amont n'est pas utilisée.

## Champs de base

| Champs | Type | Rôle |
| --- | --- | --- |
| `id` | Chaîne | Le seul identificateur de règle doit être rempli. La règle existante peut être dépassée par la même importation ID. |
| `name` | Chaîne | Les règles indiquent le nom, qui doit être rempli. |
| `author` | Chaîne | Auteur du règlement. |
| `host` | Chaîne | L'adresse racine du site est également l'une des bases pour le relatif URL . Il est recommandé de compléter par `https://...` . |
| `backupHosts` | Les mêmes tableaux de sources miroirs, avec un maximum de 8. Prise en charge co-détection, cache, revérification d'échec et fixation manuelle; pas de partage automatique du mode de connexion. [Nom de domaine de sauvegarde](10-backup-hosts.md)。 |
| `icon` | Chaîne | icone de règle URL , qui peut être une adresse relative. |
| `group` | Chaîne | Groupement de règles. |
| `contentType` | Int/chaîne | Le type de contenu est indiqué dans le tableau ci-dessous. |
| `enabled` | Bouillon | Indique si la règle est activée, par défaut `true` . |
| `createTime` | Int. | Crée des métadonnées temporelles. |
| `modifiedTime` | Int. | Modifie les métadonnées temporelles. |
| `sort` | Int. | L'ordre par défaut de la première importation suit l'ancien sémantique : plus la valeur est grande, plus elle est élevée. L'ordre suivant est ajusté par l'utilisateur en haut de la page de gestion des règles ou par glisser. Répéter la mise à jour de l'importation et de l'abonnement ne remplace pas l'ordre local. |
| `viewStyle` | Int. | Le style d'affichage par défaut pour la première importation. Après que l'utilisateur ajuste l'application, les mises à jour d'importation et d'abonnement répétées n'écrasent pas la sélection locale. |
| `postScript` | Chaîne | Remarques/métadonnées compatibles; ne sont pas actuellement exécutées en tant que back-script pour le processus maître de résolution. |
| `subscriptionId` | Chaîne | La valeur de corrélation interne de l'abonnement auquel appartient la règle. |
| `editProtection` | Sujet | La règle modifie l'information protégée, qui est générée par application et n'est pas recommandée pour l'écriture manuscrite. |
| `itemOpenMode` | Chaîne | `detail` (par défaut) entre les détails; `directContent` ouvre le lecteur ou le lecteur directement à partir de la recherche ou de la découverte et saute le répertoire. |

### `contentType`

| Nombres | Chaîne | Sommaire |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Photos de comiques |
| `1` | `novel` / `文字` | Nouveau. |
| `2` | `video` / `视频` | Vidéo |
| `3` | `audio` / `音频` | Audio |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | Contenu mixte |

## Demande globale versus JavaScript

| Champs | Rôle |
| --- | --- |
| `userAgent` | Cette règle HTTP demande User-Agent. Vous pouvez remplir la chaîne UA normale; vous pouvez également remplir la chaîne d'objets JSON lorsque vous êtes compatible avec l'ancienne règle en tant qu'en-tête de requête globale pour toutes les requêtes pour la règle, qui est couverte par le même nom que l'objet demandé `headers`. |
| `cookies` | Seulement compatible avec les anciennes règles; cookie réel enregistre dans la gestion de connexion client et les pages d'édition normales et les règles de partage ne sont plus utilisés. |
| `auth` | Configuration d'authentification harmonisée; les adresses de connexion Web sont configurées sur le portail `webview` à `entries`. [Configuration d'authentification](09-authentication.md)。 |
| `loginUrl` | Ancien champ, uniquement compatible avec l'importation; automatiquement attribué à `auth.entries` et la nouvelle règle n'est plus générée. |
| `fetchMode` | `http` ou `webview` . `webview` utilise une session de navigateur pour obtenir le rendu de HTML , qui conserve l'authentification/Cookie. |
| `useCryptoJS` | Oui. `true` Préchargement du temps contenu CryptoJS . Champ exécutable commun apparaît `CryptoJS` C'est toujours automatique, mais les nouvelles règles en dépendent. CryptoJS Il devrait être clairement défini comme `true` - |
| `loadJs` | Un JS qui est exécuté une fois lorsqu'une session de règle est initiée pour définir une fonction publique et constante. |

`fetchMode: webview` Actuellement, seulement GET navigation est supportée, et POST / PUT avec corps n'est pas supporté. [WebView Mode](02-address-and-request.md#webview-mode)。

## Champs de recherche

| Champs | Rôle |
| --- | --- |
| `enableSearch` | Indique s'il faut activer la recherche, par défaut `true` . |
| `searchUrl` | Recherche des règles d'adresse sur la première page, commun `keyword` et `page` . |
| `searchNextUrl` | Recherche de la page suivante. Il peut être soit un sélecteur de lien dans la page ou un modèle d'adresse. |
| `searchList` | Prenez une liste des nœuds de travail de la réponse à la recherche. |
| `searchName` | Nom du travail, nécessaire. |
| `searchResult` | L'adresse de la page de l'œuvre, qui peut également être une adresse chapitre ou un lien média en mode direct, est nécessaire. |
| `searchTags` | liste des onglets. |
| `searchCover` | Vous pouvez retourner des objets normaux URL , `URL + headers` , d'origine AES , ou une ressource d'image JS. |
| `searchAuthor` | Auteur. |
| `searchStatus` | État de la sérialisation/termination, etc. |
| `searchChapter` | Le plus récent nom de chapitre. |
| `searchDescription` | Présentation. |

## Champs trouvés

Les règles pour la prise de valeurs pour `discover*` sont compatibles avec le même nom `search*` champs.

| Champs | Rôle |
| --- | --- |
| `enableDiscover` | Indique s'il faut activer found, par défaut `true` . |
| `discoverUrl` | Les règles de classification et d' adresse ont été trouvées pour soutenir la sélection de groupe de `::` , `@js:` , `@@DiscoverRule:` et la sélection de groupe de `@@DiscoverRule:` + `groups` . |
| `recommendUrl` | Sélectionnez le jeu court pour recommander la première requête et accepter URL , l'objet de la requête ou le JS. La priorité est donnée à l'entrée par défaut de la classe. |
| `recommendFeed` | En option, vous pouvez recommander indépendamment la résolution, la carte fonctionne, l'aperçu, le jeu complet et le curseur. Seules les entrées de configuration seront utilisées pour `discover*`. Voir plus. [La recommandation de jeu court.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Trouver la page suivante du sélecteur de liens ou du modèle d'adresse. |
| `discoverList` | Liste des nœuds de travail. |
| `discoverName` | Nom du travail, nécessaire. |
| `discoverResult` | L'adresse de la page de l'œuvre, qui peut également être une adresse chapitre ou un lien média en mode direct, est nécessaire. |
| `discoverTags` | liste des onglets. |
| `discoverCover` | J'ai trouvé la couverture. Utilisez le même protocole de ressource photo que `searchCover` . |
| `discoverAuthor` | Auteur. |
| `discoverStatus` | État. |
| `discoverChapter` | Le plus récent nom de chapitre. |
| `discoverDescription` | Présentation. |

### Format Héritage pour `discoverUrl`

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

Le format de deux paragraphes `频道::URL` est également disponible, où le nom de classe est par défaut < < Tous > > . Plusieurs lignes sont brisées ou séparées par l ' ancien `&&`.

## Champs d'annuaire

| Champs | Rôle |
| --- | --- |
| `enableMultiRoads` | Indique s'il faut activer ou non un répertoire multiligne. |
| `chapterUrl` | L'adresse de la page du répertoire. |
| `chapterNextUrl` | La page suivante du sélecteur de répertoire ou du modèle d'adresse. |
| `chapterList` | liste des nœuds du chapitre. |
| `chapterSourceOrder` | L'ordre original du répertoire du site complet: `asc` (par défaut, ancien à nouveau) ou `desc` (nouveau à ancien). Appliquer pour convertir à la syntaxe de lecture correcte lorsque le répertoire est chargé. |
| `chapterName` | Nom du chapitre, nécessaire. |
| `chapterResult` | Vous pouvez retourner l'adresse, l'ID ou la chaîne structurée pour `contentUrl` ; au moins une avec `chapterPayload` . |
| `chapterPayload` | Chapitre données intégrées. Utilisez la réponse du répertoire à une situation qui contient déjà le corps, la liste de photos ou les informations de lecture; et `chapterResult` Au moins une. |
| `chapterLock` | chapitre verrouille la chaîne d'état. |
| `chapterRoads` | Liste de nœuds multilignes. |
| `chapterRoadName` | Nom actuel de la ligne. |
| `chapterCover` | Couverture du chapitre. Le même protocole de ressources photo est utilisé pour rechercher/découvrir la couverture, et pour trouver le corps de la bande dessinée. |
| `chapterTime` | Conserve/compatible des champs; la carte de répertoire principale actuelle ne consomme pas cette valeur. |

Lorsque vous ouvrez plusieurs lignes, vous obtenez chaque ligne d'abord avec `chapterRoads` , puis vous implémentez `chapterRoadName` et les règles de chapitre dans la ligne actuelle.

`chapterSourceOrder` Décrit l'ordre des sources de l'ensemble du répertoire (y compris toutes les pages).
`@css:...@[-1:0]` Le remplace : Cette opération ne fait qu ' inverser les nœuds obtenus par le premier sélectionneur actuel et dans le répertoire de cassure devient " par page en sens inverse et entre pages dans le même ordre " .

## Segment de texte positif

| Champs | Rôle |
| --- | --- |
| `contentUrl` | Le texte demande l'adresse. Seulement si `chapterPayload` n'a pas de résultat valide; le blanc est utilisé directement par `chapterResult` . Retours `null` ou `{skip:true}` peuvent sauter la requête. |
| `contentNextUrl` | L'adresse suivante dans le corps est pour le cas où le même chapitre est divisé en plusieurs pages. |
| `contentItems` | Novel retourne la liste de texte, BD retourne des images par page URL /objets photo, voir[Lignes et dessins de comic-photo](06-images-and-transforms.md#manga-image-lines), la vidéo retourne l'adresse de lecture, l'objet de la ressource vidéo ou le tableau de ressources, voir[Ressources vidéo et clarté](#video-resources);Audiences[Ressource de lecture audio](#audio-playback)。 |
| `mangaQualityLines` | Les bandes dessinées optionnelles peuvent être cartographiées. La première priorité est donnée par l'utilisation de `smooth` et `clear` , respectivement, pour citer des images ordonnées `line` ID. |

L'entrée du texte est déterminée dans l'ordre suivant :

1. `chapterPayload` Résultat effectif: Passez à la demande de texte en tant que `result` de `contentItems` ;
2. Dans le cas contraire, `contentUrl` non vide: exécution de la requête de texte;
3. Autrement, `chapterResult` , garder les anciennes règles compatibles.

<a name="audio-playback"></a>
## Ressource de lecture audio

Sur le côté mobile, vous pouvez jouer des chansons, podcasts et livres sonores avec `contentType: "audio"` . Ensembles audio uniques `itemOpenMode: "directContent"` . Lorsque `contentUrl` et `contentItems` sont laissés vides, l'adresse de résultat de la liste ou `chapterResult` est directement utilisée comme adresse de support. Les multisets utilisent le mode par défaut `detail` et génèrent la liste avec les champs de chapitre existants.

`contentItems` retourne URL string ou `{url, headers}` objet, p.ex. `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}` , si vous avez besoin de déchiffrer l'audio d'une page ou d'une interface. L'adresse relative est basée sur l'adresse demandée pour déchiffrer la ressource, et la première adresse valide HTTP (S) par ensemble est affichée par défaut. Lorsque vous retournez plusieurs adresses, vous pouvez remplir `line` , p.ex. `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]` , l'extrémité mobile fournit un commutateur sonore. L'objet ressource peut également retourner `cover` (couverture URL ) et `lyrics` ( LRC ou texte simple).

- `line` est le nom du son, rempli par l'audio effectivement retourné du site. La vidéo 's `qualityHeight` est utilisé pour la résolution de pixel et ne participe pas à la sélection sonore.
- `headers` est le chef de la demande des médias. `cover` peut être utilisé pour traiter le texte des paroles `lyrics` .
- Les caches de lecture et les téléchargements hors ligne sont gérés par une fin mobile, et la règle ne nécessite pas la déclaration du champ correspondant. La fin du bureau ne fournit actuellement que des conseils d'entrée audio.

## Champs abandonnés

des anciennes règles `enableUpload` , `searchItems` , `discoverItems` et
`chapterItems` sera silencieusement ignorée lors de l'importation, et ces clés ne seront pas incluses lors de l'exportation des nouvelles règles.
Veuillez utiliser la liste des nœuds descriptifs pour `searchList` , `discoverList` et `chapterList` , respectivement.

Exemples de texte en ligne:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

La variable pour la phase de texte est acceptée: `result` est le résultat de `chapterPayload` , `lastResult` est
`chapterResult` , `baseUrl` est l'adresse de la table des matières qui a donné lieu au chapitre. `chapterPayload` ne fournit que l'entrée de déchiffrement.
Aucune règle `contentItems` ne sera couverte ou réécrite.

Lorsque `chapterResult` est vide et que `chapterPayload` a une valeur, appliquer la chaîne de stabilité de la charge utile comme
Compatibilité des résultats du chapitre, d'où la phase de texte `lastResult` Vous pouvez également lire la chaîne. Il est suggéré que la charge utile est toujours supplémentaire quand elle est grande
Fournit un court, stable et seulement `chapterResult` pour faciliter la lecture des enregistrements et de l'index de cache.

<a name="video-resources"></a>
### Ressources vidéo et clarté

`contentItems` de règles vidéo ( `contentType: 2` ) peut retourner URL , `URL@headers{...}` , des objets de ressource vidéo avec `url` , ou des tableaux de ces valeurs. L'adresse relative est analysée par le moteur selon la source du corps actuel. Les règles pour renvoyer une seule adresse peuvent être suivies.

Quand il y a plusieurs adresses de lecture dans le même ensemble sur la même ligne, laissez `contentItems` . Exemple : JavaScript Expression, règles complètes JSON Medium `contentItems` La valeur est une chaîne.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight` est l'entier positif de chaque ressource vidéo en pixels. Le client affiche `720` , `1080` comme `720P` , `1080P` . Utilisez la résolution réellement fournie par le site.
- Le premier des tableaux est l'adresse de lecture par défaut. L'ancien client qui prend déjà en charge le tableau de ressources vidéo lira le premier, selon lequel vous pouvez organiser une meilleure adresse par défaut compatible.
- Chaque adresse porte sa propre. `headers` `format` `variant` ou `transform` . Si disponible `variant` , la même version média du même ensemble doit être signée avec un signe stable URL Le marquage continuera également à être utilisé lors de la mise à jour.
- Plusieurs lignes peuvent être utilisées pour passer à un répertoire de lecture autonome. Différentes résolutions du même ensemble sont retournées à partir de `contentItems` , et les sections, les lignes et les champs de niveau supérieur de la règle peuvent suivre la configuration.
- Une seule adresse de HLS Master peut être retournée et la piste interne peut être lue par le lecteur. Si plusieurs fentes ont des adresses séparées, utilisez le tableau de ressources. Vous pouvez sélectionner la fente d'adresse d'abord, et l'adresse sélectionnée est HLS Master avant de choisir la piste interne.

### Ressources photographiques

`searchCover` , `discoverCover` , `chapterCover` et BD `contentItems` formats d'objets d'image communs de base, tous supports:

- Généralités URL ;
- `{url, headers}` Chef de la demande indépendante;
- `{url, headers, transform: {type: "aes", ...}}` Autochtone AES ;
- `{url, headers, transform: {type: "js", handler, args}}` Nommé JS.

Le champ Cover ne prend que la première ressource d'image valide dans le résultat de la règle; la bande dessinée `contentItems` conserve toutes les ressources et séquences d'image. [Demande de photo, AES Déchiffrer et nommer JS](06-images-and-transforms.md)。

## Points de succession des champs

- `chapterUrl == ""` n'est pas une erreur: le répertoire par défaut les détails de l'œuvre.
- `contentUrl == ""` n'est pas une erreur : le texte hérite implicitement de l'adresse du chapitre.
- `result` des règles d'adresse se réfère à l'adresse en amont du processus actuel; `result` des règles de décollage se réfère à la réponse actuelle ou à la valeur actuellement sélectionnée.
