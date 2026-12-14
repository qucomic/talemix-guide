# Pagination et sessions

Les règles ont quatre pages différentes: une pause de recherche, une pause découverte, une table de chapitre de la page de contenu et une pause page pour la partie principale du même chapitre. Ce ne sont pas exactement le même type d'entrée, de déclenchement et d'arrêt des conditions.

## Pages de recherche

### Mode I: `searchUrl` Prenez votre propre `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` Si `searchUrl` contient `$page` ou `searchPage` , le moteur réévaluera `searchUrl` lorsque l'utilisateur demandera la page suivante.

### Mode 2: Prendre la page suivante de la réponse actuelle

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Répondre à la page actuelle quand il ressemble à la règle CSS / XPath / JSONPath / JS. Le lien relatif est `baseUrl` comme page de recherche actuelle:

```html
<a class="next" href="page-2.html">下一页</a>
```

La page actuelle est `https://example.com/search/index.html` et la page suivante est `https://example.com/search/page-2.html` .

Si le sélecteur retourne plusieurs valeurs, le moteur n'utilisera que le premier URL non vide. Le sélecteur devrait précisément frapper la page suivante et ne pas frapper des liens comme la page précédente en même temps.

Le `@js:` de `searchNextUrl` appartient à la règle d'extraction de page. La page suivante URL chaîne doit être retournée et l'objet demandé ne doit pas être retourné.

### Mode trois: `searchNextUrl` est le modèle

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

Lorsqu'il ne ressemble pas à un sélecteur, faites-le par un modèle d'adresse.

## Discovery page break

On a trouvé que la pause de page était semblable à la page de recherche :

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` Catégorie vide et actuelle URL Ham `$page` / `searchPage` / `{{page}}` , réévaluer la classification à la page suivante URL -
- `discoverNextUrl` est extrait de la réponse trouvée lors de la sélection.
- La demande structurée de première page peut être POST , et la page suivante peut encore être convertie en GET avec des liens de la page.
- Le `@js:` de `discoverNextUrl` devrait renvoyer la chaîne URL et non pas renvoyer l'objet demandé.

## `@js:` Classes trouvées

`discoverUrl` Lorsque vous démarrez avec `@js:` , vous exécutez d'abord JS, puis convertissez la valeur de retour en une liste de catégories, puis résolvez-la par lgacy `::` :

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

Autoriser le retour & #160;:

- Une seule chaîne;
- a) Une liste imbriquée de cordes/objets;
- a) Objet structuré de la requête (la valeur demandée sera enregistrée en tant que catégorie);
- `null` indique qu'il n'y a pas de classification.

Le mauvais vieux acte est de diviser le code source par `::` avant d'exécuter JS. Le classificateur courant vérifie d'abord `@@DiscoverRule:` , puis commence par `@js:` , et enfin quitte la chaîne de caractères.

## La nouvelle édition a trouvé des cascades, `@@DiscoverRule:` .

Générer des adresses combinées avec des filtres multi-lignes:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

L'expression d'adresse cascade peut être utilisée :

- `host` : Nom de domaine réglementé;
- `rules` : `{name,key,option,value}` actuellement sélectionnés pour chaque ligne;
- `values.筛选键` : Appuyez sur `key` pour lire la valeur actuellement sélectionnée de la ligne, par exemple.
  `values.area`、`values.year`；
- `params` : Liste de paramètres comme `key=value` .

Vous pouvez aussi retourner une chaîne de URL ou une personne avec une demande de `url` / `headers` . La configuration de cascade de JSON est `rules` , également compatible avec les alias `list` .

L'expression courante de la chute d'eau peut utiliser un numéro de page dynamique directement. L'application gardera l'expression de rupture de page lors de l'envoi réel d'une demande
Sur la base de la page actuelle, les pages de GET URL et POST corps peuvent être automatiquement retournées:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

Les pauses de page suivantes sont prises en charge:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Les algorithmes limités prennent également en charge les nombres entiers, entre crochets et `+ - * / %` et n'imposent pas l'arbitraire JavaScript .

Par exemple, l'interface POST JSON à partir de 0 et en utilisant des offsets :

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` lorsque laissé en blanc, l'application actuelle sera utilisée aussi longtemps que la requête combo contient une expression de rupture de page
Grouper et filtrer les groupes génère une demande complète pour la page suivante. Si le site Web retourne le lien suivant en répondant, ou la page suivante
Les algorithmes ne peuvent pas être décrits dans l'expression du numéro de page et sont ensuite remplis en `discoverNextUrl` ; ils ont toujours une priorité plus élevée lorsqu'ils ne sont pas vides.

### Filtre de groupe

Lorsque les chaînes de premier niveau, comme les films, les émissions de télévision, les animations, etc., doivent être projetées indépendamment, elles seront au dernier étage.
Au lieu de `rules` lire `groups` . Chaque sous-groupe a ses propres `rules` :

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

Les expressions de regroupement peuvent être utilisées en plus de `host` , `rules` , `params` :

- `group.id` : Stabilisation du canal actuel de niveau I;
- `group.name` : Le canal courant de niveau I affiche le nom;
- `group.path` : Chemin du canal dans l'exemple;
- `group.自定义字段` : Chaînes ou champs numériques en grappes d'objets autres que `rules` / `list` .

Lorsque le site utilise des paramètres de position fixes au lieu de paramètres de requête, la valeur sélectionnée peut être sélectionnée par `values.筛选键`
_Autres organisateurs

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Appliquer pour afficher le canal un dans la première rangée, seulement la ligne de filtre du canal courant, et garder chacun séparément
La dernière combinaison de canaux sélectionnée. Le groupement unique original de `rules` au niveau supérieur continue d'être compatible.

## Le court jeu recommande le renouvellement.

Seulement `recommendUrl` est configuré pour continuer avec `discoverNextUrl` , qui peut utiliser le modèle de pause d'entrée quand il est vide. Quand configuré `recommendFeed` , la prochaine requête est générée par une `nextRequest` indépendante et seule la première requête est faite quand elle est vide. [Le court jeu recommande le renouvellement.](11-short-drama-recommendations.md#recommendation-pagination)。

## Chapitre Catalogue Page Break

```json
"chapterNextUrl": ".right>a@href"
```

Processus de chargement du répertoire & #160;:

1. Page 1.
2. Parsage et ajout du chapitre de page actuel immédiatement.
3. Avisez l'interface utilisateur de la liste des pages chargées et des sections actuelles.
4. Utilisez `chapterNextUrl` pour trouver la page suivante de la page actuelle.
5. Tant que la page suivante n'est pas vide et qu'elle n'a pas été visitée, elle continuera.

** La liste des chapitres n'a pas de limite fixe de 20 pages**. Elle arrête le cycle en visitant la collection URL et est lourde par le chapitre URL.

Si chaque page du site et entre les pages revient par " le dernier chapitre avant " , définissez:

```json
"chapterSourceOrder": "desc"
```

L'application conservera l'ordre d'origine dans le chargement et convertira l'ensemble du répertoire en nouvel ordre de lecture standard après le chargement.
`@css:...@[-1:0]` Réouvre une seule sélection en une seule page et n'exprime pas une réorganisation complète de la page transversale du répertoire.

`chapterNextUrl` peut également être un modèle d'adresse:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

Mais si le site renvoie des duplicata d'un numéro de page à un autre URL sur la dernière page, le modèle pure `$page` ne sait pas automatiquement quand il se termine. La priorité est donnée au lien " Page suivante " réel.

Lorsque `chapterNextUrl` est CSS , XPath , JSONPath ou `@js:` , il répond à la page de la table des matières actuelle ; le lien relatif est analysé avec l'adresse courante de la page du répertoire à `baseUrl` . Seul le premier URL non vide est utilisé lorsque plusieurs valeurs sont retournées.

## Partie du texte

Site web pour les chapitres divisés en 1_2.html, 1_3.html:

La page normale vous permet de lire la page suivante directement depuis CSS :

```json
"contentNextUrl": "a.next@href"
```

JavaScript doit être jugé en fonction du lien texte ou de la structure de la page:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS , XPath , JSONPath et `@js:` répondent tous à la pause-texte actuelle. Les liens relatifs sont déchiffrés avec l'adresse de pause-page actuelle `baseUrl` ; si plusieurs valeurs sont retournées, la première URL non vide est utilisée. Ici JS `result` est HTML , `baseUrl` est la pause-page actuelle et `page` est le numéro de la page à demander.

Conditions actuelles de protection :

- `contentNextUrl` Arrête lors du retour `null` / chaîne vide;
- La page suivante URL s'arrête en même temps que la page actuelle URL ;
- Nouvelle page `contentItems` pour s'arrêter lorsqu'elle est vide;
- ** Le maximum actuel de 20 pages lu dans la partie principale du même chapitre.** Il s'agit de la limite maximale de protection pour la partie principale du chapitre, et non de la limite de page pour le répertoire du chapitre.

## Page Break Looping

Search and Discovery Stream enregistre la signature demandée, qui comprend la méthode URL et le corps. Si la page suivante produit des demandes identiques, `paginationCycle` sera signalé au lieu d'une réessayer illimitée.

La page du répertoire arrête le cycle avec l'accès à URL . La pause de page doit vraiment créer l'adresse de la page suivante.

## `result` et `lastResult`

Principe de compréhension :

- **Règle de l'adresse**: `result` est généralement le résultat d'une phase précédente URL .
- ** Règle d'analyse** : `result` est la valeur unique de la réponse actuelle, du noeud de la liste actuelle ou du haut de la chaîne.
- `lastResult` Conserver les résultats du processus en amont pour que les règles actuelles même si `result` Changez-les en HTML / Subnode, adresse en amont encore disponible.

Par exemple, les pages du chapitre peuvent contenir à la fois le contenu « lu immédiatement » et le niveau suivant du lien, et `contentItems` peut sélectionner le `result` ou `lastResult` actuel de la page.

## Gamme de sessions JS

- `loadJs` est effectué une fois à la session initiale.
- Avant la mise en œuvre de chaque règle, la variable globale sera mise à jour.
- Un répertoire d'œuvres peut être chargé et le corps peut être chargé pour partager des sessions de workflow visibles, de sorte que les variables globales définies par la JS peuvent être utilisées par la JS suivante.
- Différentes règles et processus simultanés ne partagent pas d'objets globaux.
- La session sera détruite lorsque vous quitterez le processus correspondant. Ne sauvegardez pas les informations de connexion permanentes avec une variable globale JS. La session de connexion doit être gérée par la session Cookie.
