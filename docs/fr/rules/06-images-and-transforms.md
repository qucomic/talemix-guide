# Images et transformations

`discoverCover` , `searchCover` , `chapterCover` et BD `contentItems` utilisent le même ensemble de protocoles de ressources photo. Ils peuvent revenir à des images normales URL ou à des ressources d'images structurées. Les ressources structurées seront montrées séparément par « Adresse photo », « En-tête indépendant de l'image » et « Bytes après téléchargement ».

## Nombre de champs et de résultats appliqués

| Champs | Utilisation des résultats |
| --- | --- |
| `discoverCover` | La première ressource photo efficace pour découvrir un travail à ce moment-ci |
| `searchCover` | La première ressource photo valide de la recherche actuelle d'oeuvres |
| `chapterCover` | Première ressource d'image valide pour le chapitre actuel |
| BD `contentItems` | Toutes les ressources photos, retour dans l'ordre selon la règle |

Les quatre champs ont appuyé les cinq formulaires suivants :

1. Chaîne normale URL;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Les règles de chaîne (p. ex. `img@src@js:...` ) seront exécutées séparément pour chaque résultat sélectionné JavaScript ♪ Donc l'un d'eux `result` C'est simple. URL . Le champ de couverture prend finalement le premier objet valide, et le texte de la bande dessinée garde tous les objets.

## Couverture gauche/ droite

L'ajout d'un soutien supplémentaire à la clientèle permettra à un client de revenir avec `discoverCover` , `searchCover` , `chapterCover`
`{"compose": [左图, 右图]}` objets. Le tableau est fixé à deux positions, chacune recevant une image URL ,
Y compris l'indépendance `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`relative. URL Séparés
Parsage avec l'adresse de réponse actuelle. Le tableau normal utilise toujours la sémantique de couverture originale de la valeur, et la liste des bandes dessinées est inchangée.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

La synthèse locale du client est transparente PNG , avec des égaux de gauche à droite et des égaux montrés en plein et espace.
Afficher un autre, qui échouent tous les deux avec le graphique de morsure original. La collection et l'historique sauvegardent la description complète de la ressource des deux.
Les images sont utilisées séparément pour les caches existants; le téléchargement des processus supportant les couvertures hors ligne est enregistré pour synthétiser PNG . Le protocole doit inclure
Un nouveau client atteint par la couverture de groupe n'est pas supporté par l'ancienne version.

## Processus

1. Les champs de l'image extrait des images du noeud de travail actuel, du noeud de chapitre ou de la réponse texte URL .
2. Aligne la page de réponse URL correspondante au champ courant.
3. Appliquer `headers` pour télécharger des octets originaux à l'aide d'un objet image.
4. Les téléchargements sont traités explicitement par **binary** et ne sont pas codés pour le texte UTF -8/ GBK.
5. Application de la loi `transform` : Non traité, base autochtone64, autochtone AES ou nommé JS.
6. Décorer et afficher les octets du gestionnaire comme une image.

Cet ordre est important. Les octets chiffrés sont binaires aléatoires. Si vous avez décodé par GBK ou UTF -8 avant AES , il y aura `Bad GBK encoding 0x...` ou des dommages de données.

## Résultat du processus Cache

La réponse originale doit être téléchargée et le traitement Base64, AES ou JS nommé est effectué lorsqu'une image avec `transform` est montrée pour la première fois. L'octet final d'une image réussie entre dans le cache mémoire partagé et le cache disque photo, de sorte que les pages, les pages de recherche, les pages détaillées, la couverture de chapitre et les pages de lecture de bande dessinée peuvent être utilisés à nouveau, sans télécharger le code à la suite du changement de pages.

Les touches Cache contiennent les règles ID, le temps de changement des règles, le contenu `loadJs` et les ressources photographiques complètes (URL , en-têtes, transformation et args). Les modifications aux règles ou aux processus utiliseront automatiquement les nouvelles touches cache. Le résultat de l'échec du traitement ne sera pas mis en cache, et le clic sur la réessayer sera demandé de nouveau. Le "Cache photo propre" et "Clean All Caches" dans l'application effaceront simultanément ce cache photo final.

## Normal

```json
"contentItems": ".content-img@src"
```

CSS Le résultat final de `contentItems` est une liste d'images lorsque vous retournez plus de `src` .

La couverture est de la même manière:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## En-tête de la demande d'indépendance de la photo

** Recommandé : objet structuré**

```javascript
.manga-img@src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  }
})
```

Chaîne JS exécutée séparément pour chaque `src` , à l' époque `result` était une seule URL .

Format de l'objet :

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** Ancienne compatibilité avec la version: `@headers` string suffix**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

La nouvelle règle ne recommande pas à nouveau l'accord de chaîne de caractères, car l'objet est plus facile à valider et à étendre.

Le même objet peut être utilisé directement sur la couverture. Par exemple, la recherche de la couverture nécessite un référent indépendant:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Décodage Native Base64 (Recommandé)

Si le répondeur est revenu de l'adresse de la photo n'était pas photo binaire mais pas
`data:image/...;base64,` préfixe Texte de base64, utiliser le texte original `base64`
Convertir. Il décode directement sur le niveau Dart, ne démarre pas QJS et ne passe pas l'image entière sur le pont JS:

```javascript
$.id@js:
({
  url: `https://c2.2thewash.com/comic/${result}/cover.jpg`,
  headers: {
    "Referer": host
  },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

Le texte de la caricature est écrit de la même manière :

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: { "Referer": host },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

`base64` ignorera les caractères vides dans le texte de réponse et acceptera les données complètes de Base64
URL . `outputMime` peut être omis, auquel cas la demande donnera la priorité à MIME des données URL , suivie d'un format de reconnaissance d'octets de photo décodé.

N'écrivez pas à nouveau `decodeBase64Image` noms pour cette ressource. Le nom JS convient à un algorithme d'octet personnalisé, qui simplement Base64 décode avec elle produira des coûts évidents de sérialisation et de mémoire.

<a name="aes-images"></a>
## FRANÇAIS Original AES Décryptage (recommandé)

La norme AES - CBC / ECB ne nécessite pas de CryptoJS et `httpByte` . Retour :

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  },
  transform: {
    type: "aes",
    mode: "cbc",
    key: "mysecret789",
    iv: "mysecret789",
    keyEncoding: "utf8",
    ivEncoding: "utf8",
    padding: "pkcs7",
    outputMime: "image/webp"
  }
})
```

### AES Paramètres

| Paramètres | Autoriser les valeurs | Annotations |
| --- | --- | --- |
| `type` | `aes` | doit remplir |
| `mode` | `cbc` / `ecb` | Par défaut `cbc` |
| `key` | Chaîne | Pour être rempli, décodé doit être 16, 24 ou 32 octets |
| `iv` | Chaîne | CBC doit être rempli et décodé à 16 octets; ECB peut être omis |
| `keyEncoding` | `utf8` / `hex` / `base64` | Par défaut `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Par défaut Suivre `keyEncoding` |
| `padding` | `pkcs7` / `none` | Par défaut `pkcs7` |
| `outputMime` | MIME Chaîne | Recommandé pour l'écriture explicite `image/webp` , `image/jpeg` ou `image/png` |

Remarque:

- La longueur du texte doit être un multiple de la taille des blocs de AES (16 octets).
- `pkcs7` valide et supprime la fin du pedding; les erreurs de garde/iv sont souvent affichées car le pedding est invalide ou déclassifié et n'est pas une image.
- Ne tournez pas la chaîne secrète d'abord, et ne laissez pas JS reculer le texte.

### Toute la liste des objets de la génération JS

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-r-src");
  return urls.map(url => ({
    url,
    headers: { Referer: host },
    transform: {
      type: "aes",
      mode: "cbc",
      key: "mysecret789",
      iv: "mysecret789",
      padding: "pkcs7",
      outputMime: "image/webp"
    }
  }));
})()
```

<a name="named-javascript-image-transforms"></a>
## Nom JavaScript Transformation d'image

Utilisez uniquement lorsque natif AES ne peut pas être utilisé pour exprimer des algorithmes de site, tels que octets, tranches de version, XOR ou plusieurs étapes.

### 1. Définir une fonction de nom en `loadJs`

```javascript
function decodeMangaImage(context) {
  const bytes = new Uint8Array(context.bytes);
  const key = context.args.xorKey;

  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = bytes[i] ^ key;
  }

  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

### 2. Nom de la fonction de référence du champ d'image

```javascript
.content-img@data-src@js:
({
  url: result,
  headers: { Referer: host },
  transform: {
    type: "js",
    handler: "decodeMangaImage",
    args: { xorKey: 23 }
  }
})
```

`handler` doit être un identifiant valide JavaScript et une fonction doit être trouvée sur `globalThis` . Un code source JS entier ne peut pas être écrit à `handler` .

Le même objet `transform` peut être retourné par `discoverCover` , `searchCover` ou `chapterCover` , sans avoir besoin d'une autre syntaxe de couverture.

### `context` Paramètres

| Champs | Sommaire |
| --- | --- |
| `context.url` | Image actuelle est absolue URL |
| `context.bytes` | Appliquer les octets originaux téléchargés |
| `context.response.status` | HTTP Code de l'état |
| `context.response.url` | Réponse finale URL |
| `context.response.headers` | En-tête de réponse Objet |
| `context.response.mimeType` | Réponse MIME , probablement `null` ou non exacte |
| `context.args` | JSON Arguments dans `transform.args` |

fonction retourne & #160;:

- `Array<number>` , chaque numéro doit être de 0,255;
- `Uint8Array`；
- Données URL , p.ex. `data:image/webp;base64,...` ;
- `{bytes, mimeType}` ou `{data, mimeType}` .

** Recommande le retour `{bytes: Array.from(bytes), mimeType: "image/webp"}`**

Nom processeur d'image n'a pas besoin d'appeler `httpByte` . Les requêtes réseau, les en-têtes de requête, les transferts binaires, la réessayer échouée et les caches sont traités par application.

### Sessions et accords de durabilité

- `handler` doit être défini dans la règle `loadJs` , non seulement dans une recherche ou une découverte temporaire JS.
- La configuration dynamique requise pour le traitement doit être écrite à `transform.args` , plutôt que de s'appuyer sur des variables globales qui sont écrites temporairement au stade de la recherche/découverte.
- Nom de l'image JS utilise une session exclusive de photo, qui ne répète pas la découverte, la recherche, les détails ou la session de résolution de texte; le commutateur de page ne libère pas une session de photo de travail à l'avance.
- La collection enregistre complet URL , têtes et transformations ; l'ancienne collection n'est encore lisible que lorsque URL .
- Recrée la session pour s'assurer que seul le gestionnaire de `loadJs` et de `transform.args` durables sont disponibles, et que l'état global temporaire du processus précédent n'est pas garanti.

## Mot croisé d'erreur

### Épeler la chaîne "Deuxième JS" en `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

lire `{url, transform}` objets.

### Mauvaise compréhension `httpByte` Valeur de retour

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

Cela signifie que le binaire chiffré est mal décodé en texte. Images structurées `transform` La réponse binaire est obligatoire, donc veuillez confirmer:

- `contentType` est `0` / `manga` ;
- `contentItems` retourne effectivement `{url, transform}` au lieu du résultat de la chaîne de caractères de l'objet;
- Appliquer recompilé/redémarré en utilisant de nouveaux codes contenant des requêtes binaires.

## Déboguez l'ordre des recommandations pour AES

1. Enregistre d'abord un fichier secret original retourné par le serveur.
2. Déchiffrer avec la même clé/ iv/mode/padding dans l'outil de bureau pour confirmer qu'il peut être valide PNG / JPEG /WebP.
3. `utf8` , `hex` ou `base64` selon la clé/iv expression réelle.
4. Vérifiez si les demandes de photo nécessitent un référent/utilisateur-agent/cookie.
5. Enfin, vérifiez `outputMime` . MIME erreurs ne changent généralement pas les octets de déchiffrement, mais affectent le décodeur et les caches.

<a name="manga-image-lines"></a>
## Lignes et dessins de comic-photo

Chacune des bandes dessinées `contentItems` correspond toujours à une page. La même page peut enregistrer l'image par défaut en haut de la page.
`line` et fournir d'autres lignes dans `lines` . Aucune image par défaut déclarée pour `line` ne sont utilisées
`default` . Les images normales URL et les objets de ressource unique continuent d'être valides.

```json
{
  "url": "https://cdn1.example.org/photos/123/01.jpg",
  "line": "cdn1",
  "headers": {"Referer": "https://example.org/"},
  "lines": [
    {"line": "cdn2", "url": "https://cdn2.example.org/photos/123/01.jpg"},
    {"line": "cdn3", "url": "https://cdn3.example.org/photos/123/01.jpg"},
    {"line": "cdn4", "url": "https://cdn4.example.org/photos/123/01.jpg"}
  ]
}
```

Les ressources de sauvegarde sont analysées séparément par URL . La configuration par défaut `headers` ou `transform` suivra la configuration correspondante de la carte par défaut.
`"headers": {}` Effacer la tête de la demande de succession, `"transform": null` Effacer l'image de l'héritage.
La même page utilise un ID de ligne unique. Le côté mobile fournit "plus" dans le coin supérieur droit de la page de lecture.

Si la ligne correspond à différents dessins, vous pouvez configurer `mangaQualityLines` en haut des règles :

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

Le tableau utilise la valeur de la ressource `line`, par ordre de priorité par page de requêtes. La ressource pour la fente sélectionnée est manquante ou
Lorsque tout échoue, la page retourne à l'image par défaut. Seule la configuration `lines` est requise pour fournir des miroirs pour la même image.
Les téléchargements hors ligne utilisent la ressource par défaut par page.
