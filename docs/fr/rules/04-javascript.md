# JavaScript

JavaScript est utilisé pour les calculs, les adresses dynamiques, les signatures, les entiers de données et les octets personnalisés qui ne peuvent pas être exprimés par le sélecteur. QuickJS en exécutant le script de règles.

## Niveau de base

```javascript
@js:
(() => {
  return result.trim();
})()
```

Code de l'étape :

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

Les règles JS peuvent être retournées :

- `string` / `number` / `boolean`
- `null`
- JSON Objet
- Array (comprend les valeurs ci-dessus)
- Promesse, y compris les résultats de `async` IIFE

Les champs d'adresses (y compris les adresses de `recommendUrl` et `recommendFeed.nextRequest` JS) n'acceptent que URL chaînes, objets demandés ou `null` . Il a été constaté que `discoverUrl` JS peut renvoyer des chaînes, listes ou objets demandés. Comic `contentItems` retourne les images URL ou objets structurés par page. Le lit de dessin alternatif sur la même page se trouve dans le tableau `lines` d'objets sur la même page et est présenté en entier.[Lignes et dessins de comic-photo](06-images-and-transforms.md#manga-image-lines). Vidéo `contentItems` peut retourner URL ou[Objets de ressources vidéo et leurs tableaux](01-fields.md#video-resources)。

## Conserver les variables mondiales

Les variables suivantes sont mises à jour avant chaque mise en œuvre :

| Variables | Signification |
| --- | --- |
| `result` | Entrée actuelle. La règle d'adresse est généralement un résultat en amont; la règle d'adoption est la réponse actuelle ou la valeur de chaîne courante. |
| `lastResult` | Résultats de la phase en amont. Par exemple, le texte du corps peut être analysé pour préserver l'entrée du chapitre. |
| `baseUrl` | Adresse complète de la page actuelle. |
| `host` | Règle `host` . |
| `page` | Numéro de page actuel, commençant par 1. |
| `pageSize` | Taille actuelle de la page dans le contexte. |
| `cookie` | Règle Contexte des cookies. |
| `keyword` | Mots de recherche; l'étape de non-recherche est habituellement une chaîne vide. |

Remarque:

- JS `keyword` , `page` , `result` , non `$keyword` , `$page` , `$result` .
- Ne vous auto-couvrez pas ces réserves en tant qu'état mondial permanent, et elles seront mises à jour avant la prochaine mise en œuvre.
- Le type `result` dépend de l'emplacement de l'exécution, qui peut être une chaîne, JSON , tableau ou octet tableau. Si vous avez besoin d'utiliser `Array.isArray(result)` ou `typeof result` en premier.

## Chaîne JS et Indépendance JS

### JS enchaîné: Exécution valeur par valeur

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS D'abord obtenir une photo URL liste, JS exécute chaque URL une fois, chaque fois `result` est une seule chaîne.

### JS indépendant: Liste d'auto-acquisition

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

À ce stade, JS n'exécute qu'une seule fois, `result` est la réponse de toute la page actuelle.

### JS continue à analyser après

L'ancienne version des règles permet l'ajout de JSONPath , CSS ou XPath après JS. La nouvelle version conserve également cette implémentation multi-étapes :

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Ce n'est pas un `@json:` comme JavaScript . Le moteur démarre avec le JS à l'avant, puis la valeur de retour.
Prochaine étape `result` . JS doit donc retourner la chaîne, l'objet ou la liste que le successeur peut lire.

## Sélecteur API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Précédent |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Ces APIs sont marchants et doivent être `await` . Erreur :

```javascript
const title = css(result, ".title@text").join("");
```

Correctement :

```javascript
const title = (await css(result, ".title@text")).join("");
```

## HTTP API

```javascript
const text = await http.get("/api/data");
const text2 = await http.post("/api/search", {q: keyword}, {Referer: host});
const response = await http.request({
  url: "/api/data",
  method: "GET",
  headers: {Referer: host},
  encoding: "gbk"
});
const bytes = await httpByte("/binary/file", {Referer: host});
```

API pour les valeurs de retour détaillées [Adresses et demandes](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` est effectué une fois lors de l'initialisation d'une séance d'application des règles, adaptée aux fonctions publiques:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

D'autres champs sont appelés directement :

```javascript
@js:normalizeTitle(result)
```

Sont convenus :

- `loadJs` définit uniquement les fonctions et les constantes nécessaires et n'envoie pas de requêtes relatives à la page actuelle à l'étape de l'initialisation.
- Les variables globales partagées ne sont visibles que dans le même flux/session de règles visibles, et différentes règles ne partagent pas d'objets globaux JS.
- Les recherches, les découvertes et les détails de l'œuvre ont chacune une session gérée; le catalogue de l'œuvre et le corps de l'œuvre partagent le même flux de travail.
- La session est publiée après le départ du processus correspondant et ne peut être considérée comme une base de données permanente.

## CryptoJS

Deux options sont disponibles :

```json
"useCryptoJS": true
```

ou utiliser `CryptoJS` directement dans les règles.

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Standard AES - CBC / ECB pour les images comiques de décryptage, ne recommande pas la transmission manuelle d'un grand nombre d'octets à travers le pont en JS, s'il vous plaît utiliser [Transformation originale de l'image AES](06-images-and-transforms.md#aes-images)。

## Processeur d'images JS nommé

Il s'agit d'un accord de changement d'octets spécial pour les images, pas d'un sélectionneur ordinaire JS. Définit une fonction nommée en `loadJs` :

```javascript
function decodeImage(context) {
  const bytes = new Uint8Array(context.bytes);
  // 按站点算法修改 bytes
  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

`contentItems` renvoie uniquement les noms et paramètres de la fonction :

```javascript
img@data-src@js:({
  url: result,
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {version: 1}
  }
})
```

On se voit à la fin du marché. [Nom JavaScript Transformation d'image](06-images-and-transforms.md#named-javascript-image-transforms)。

## Contraintes en matière de sécurité et de ressources

- La JS par défaut exécute environ 5 secondes d'heures supplémentaires. La course sera terminée après le temps écoulé et ne continuera pas à courir en arrière-plan.
- Il y a une limite supérieure sur le nombre de mémoire, les piles, les ponts et les appels Promise non complétés.
- Aucune capacité de lecture du système n'est fournie.
- Les importations de modules externes relatifs, absolus, `file:` , HTTP / HTTPS et dynamiques sont interdites.
- Ne vous fiez pas à un minuteur ou à une sortie de la tâche actuelle de Promise en coulisses.

## Erreurs communes de JS

### `ReferenceError: content is not defined`

Les variables ne sont valables que dans les blocs où elles sont déclarées:

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

```javascript
// 正确
let content;
if (title) {
  content = await css(result, "a@href");
} else {
  content = await css(result, "html");
}
return content;
```

### `TypeError: not a function`

Habituellement:

- N° `await css(...)` ;
- Fonctions d'appel non définies en `loadJs` ;
- Considérez les octets retournés par `httpByte` comme des objets de `{bytes: ...}` .

### `Unexpected token '<'`

Le code source JS n'est généralement pas `<` , mais la réponse HTML est transmise à `JSON.parse` . Vérifiez d'abord si HTTP est dans un état, quelle est la réponse et si la page validée/logged-in est redirigée.
