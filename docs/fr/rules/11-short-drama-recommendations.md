# Recommandations de séries courtes

Les recommandations de lecture courte s'appliquent aux règles de la vidéo mobile. Réglez `contentType: "video"` et conservez `enableDiscover: true` (valeur par défaut). Si seules les recommandations de lecture courte sont fournies par la source, `discoverUrl` peuvent être omises et `enableSearch` fermées.

## Entrée et interprétation

- `recommendUrl` est la première recommandation. Supporte la norme URL , les modèles de saut de page, l'objet de requête et la règle d'adresse `@js:` . L'objet peut être désigné `method` , `headers` et `body` .
- Seulement `recommendUrl` continue d'utiliser `discover*` pour extraire des œuvres, `discoverNextUrl` pour charger le prochain lot, et `chapter*` , `content*` pour acquérir des répertoires et des sources de lecture. Le portail de catalogage par défaut n'est pas configuré `recommendUrl` .
- Dans le même temps, `recommendFeed` , le court jeu recommande l'utilisation d'une carte indépendante.

| `recommendFeed` Champs | Rôle |
| --- | --- |
| `list` | Il est nécessaire de remplir la liste des extraits par rapport à l'ensemble de la réponse recommandée. |
| `title` | Le nom du champ d'interface est déterminé par le sélecteur. |
| `id` | `url` . Les deux sont configurés au moins un. |
| `url` | Détails de l'œuvre ou du catalogue API . La collection complète peut être consultée au besoin en conjonction avec `chapter*` . |
| `poster` | Sélectionnez la couverture pour prendre en charge l'adresse, le tableau d'adresses ou l'objet ressource image. |
| `media` | Vidéo courte ou prévisualisation qui peut être lue directement. Plusieurs valeurs sont candidates pour la même vidéo [Ressources vidéo](01-fields.md#video-resources)。 |
| `episodes` | Un catalogue complet de pièces de théâtre sélectionnées contenant `list` , `title` , `id` , `url` , `media` cartes. |
| `mediaRole` | La couche externe `media` peut être réglée à `full` lorsqu'elle est déjà une vidéo complète. Même si des règles détaillées d'adresse et de répertoire sont fournies, les ressources de la couche externe sont lues directement. |
| `nextRequest` | Règles d'extension optionnelles pour recevoir la réponse actuelle et générer la prochaine demande. |

Les trois adresses correspondent à différentes étapes. L'ouvrage `url` est disponible au catalogue `chapter*` , une seule collection `url` pour les informations de lecture `content*` , et `media` est disponible directement auprès du lecteur. L'adresse relative est basée sur l'adresse actuelle répondant à la demande correspondante.

## Vidéo et curseur uniques

Ce qui suit est la règle d'illustration complète. L'adresse de l'interface et le sélecteur doivent être remplacés par la source réelle.

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

Seules les vidéos courtes qui stabilisent IDs et les adresses de lecture peuvent être omises `url` . Vous pouvez ajouter la vidéo complète à la page de détails. `url` Carte et Set `"mediaRole": "full"` , la page continue de jouer seulement la vidéo complète .

## Ensemble complet d'interfaces

`episodes.list` La liste complète des jeux est prise par rapport à l'œuvre en cours. D'autres champs `episodes` sont extraits par rapport à un seul jeu. Au moins `media` ou `url` par jeu est joué directement à `media`. Seulement dans un seul jeu `url` , le dernier étage `contentItems` est configuré et configuré `contentUrl` est nécessaire pour convertir la requête. Il est recommandé que le monoset stable `id` soit mapdé pour permettre la restauration du même jeu après les changements d'adresse de jeu.

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## Page de détails Corps de retour ou ensemble complet

Si la réponse recommandée ne contient que des prévisualisations ou une partie de la pièce, des catalogues complets sont obtenus avec l'œuvre `url` plus les champs `chapter*` existants. L'hypothèse suivante est que les détails API retournent l'entrée active avec `videos` , chacun des points à un seul ensemble de messages API .

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` Lorsque vous quittez un espace pour demander le travail `url` . Le répertoire API doit être converti en utilisant `chapterUrl` . Lorsque vous n'avez pas de prévisualisation, le client prend le répertoire et joue le premier jeu. Lorsque vous configurez l'aperçu, le répertoire peut être chargé et retrié indépendamment, l'aperçu et la progression réelle de la pièce enregistrée séparément. Le répertoire affiche seulement la "montre copie complète" lorsque vous avez une pièce active, et la "montre lecture complète" est montrée en deux ou plusieurs épisodes. Une seule source de lecture directe complète est fournie sans les deux points d'entrée.

<a name="recommendation-pagination"></a>
## Réexamen et validation

- `recommendFeed.nextRequest` Seul le premier lot est demandé lorsque vous quittez l'espace. Il peut extraire le prochain ensemble complet d'adresses et il peut également être utilisé `@js:` Lire la réponse actuelle `result` _Autres Organisateurs URLor demandé par `null` . La même source renouvelle la première requête et la configuration d'extension peut être couverte. HTTP La méthode et le corps de la requête sont spécifiés par la règle de renouvellement.
- Lorsqu'un lot vide ou un lot entier est dupliqué, vous pouvez continuer le curseur aussi longtemps que vous avez de nouvelles requêtes. Un maximum de trois lots seront chargés à la fois et des requêtes répétées seront renouvelées. Chaque fois que l'interface retourne du contenu aléatoire, il sera également nécessaire de distinguer entre les requêtes, par exemple, du curseur ou des paramètres de rupture de page supportés par l'interface.
- Vérifier la stabilité de l'ID du travail, de l'ID du playbook et des liens dans la réponse réelle. Cochez les premiers lots vides, répétez le curseur, la pièce complète de l'entrée et le répertoire à la demande. La vérification hors ligne ne valide que la structure des règles.
