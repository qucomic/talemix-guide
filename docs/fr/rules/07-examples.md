# Exemples complets

Ce qui suit est un exemple d'un modèle entièrement structuré et importable JSON. `example.com` est un nom de domaine, et un sélecteur est également une structure de présentation qui doit être modifiée pour capturer le contenu réel du site cible.

## Exemple I: Règle originale minimale

```json
{
  "id": "guide-basic-novel",
  "name": "手册示例小说",
  "author": "Ikan",
  "host": "https://www.example.com",
  "contentType": 1,
  "enabled": true,
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword&page=$page",
  "searchNextUrl": "a.next@href",
  "searchList": ".book-list .book-item",
  "searchName": ".title>a@text",
  "searchCover": ".cover@src",
  "searchAuthor": ".author@text",
  "searchDescription": ".description@text",
  "searchResult": ".title>a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/list/$page\n分类::玄幻::/sort/1/$page\n排行::热门::/top/hot/$page",
  "discoverNextUrl": "a.next@href",
  "discoverList": ".book-list .book-item",
  "discoverName": ".title>a@text",
  "discoverCover": ".cover@src",
  "discoverAuthor": ".author@text",
  "discoverDescription": ".description@text",
  "discoverResult": ".title>a@href",
  "enableMultiRoads": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": "#content@text"
}
```

Remarque:

- `chapterUrl` Laisser en blanc, répertoire demande les détails de la page disponible à l'adresse `searchResult` / `discoverResult` .
- `contentUrl` laissé en blanc, `chapterResult` demandé directement dans le texte.
- `searchNextUrl` / `discoverNextUrl` prend le véritable lien de page suivante de la réponse actuelle.

## Exemple II: POST + GBK + JavaScript Nouveau

```json
{
  "id": "guide-gbk-js-novel",
  "name": "手册示例 GBK 小说",
  "host": "https://www.example.com",
  "contentType": "novel",
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "useCryptoJS": true,
  "loadJs": "function cleanTitle(value) { return String(value).replace(/\\s+/g, ' ').trim(); }\nfunction requestSign(value) { return CryptoJS.MD5(value).toString(); }",
  "enableSearch": true,
  "searchUrl": "@js:\n(() => {\n  const ts = String(Date.now());\n  return {\n    url: '/modules/article/search.php',\n    method: 'post',\n    headers: {\n      'Referer': host,\n      'X-Sign': requestSign(keyword + ts)\n    },\n    body: {searchkey: keyword, page: page, ts: ts},\n    requestEncoding: 'gbk',\n    responseEncoding: 'gbk'\n  };\n})()",
  "searchList": ".searchresult>p",
  "searchName": "a@text@js:cleanTitle(result)",
  "searchAuthor": ".author>a@text",
  "searchResult": ">a:nth-child(1)@href",
  "enableDiscover": false,
  "chapterList": "#chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentNextUrl": "@js:\n(() => {\n  const links = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return links ? links[1] : null;\n})()",
  "contentItems": "#content@html"
}
```

Points clés:

- Les objets d'adresse JS distinguent `requestEncoding` de `responseEncoding` en même temps.
- La fonction `loadJs` est injectée lorsque la session est lancée. D'autres JSs peuvent être appelés directement.
- `a@text@js:cleanTitle(result)` est une chaîne JS, qui nettoie chaque titre séparément.
- La `result` de `contentNextUrl` est la rupture de texte actuelle de HTML .

## Exemple trois : BD générale et en-têtes de photos

```json
{
  "id": "guide-basic-manga",
  "name": "手册示例漫画",
  "host": "https://www.example.com",
  "contentType": 0,
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "enableSearch": true,
  "searchUrl": "/search?keyword=$keyword&page=$page",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "searchAuthor": ".author@text",
  "searchResult": "a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/manga/$page",
  "discoverList": ".manga-card",
  "discoverName": ".name@text",
  "discoverCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "discoverAuthor": ".author@text",
  "discoverResult": "a@href",
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterCover": "img.chapter-cover@src@js:({url: result, headers: {Referer: host}})",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1'\n  }\n})"
}
```

`searchCover` , `discoverCover` , `chapterCover` et `contentItems` utilisent le même format `{url, headers}`. Couverture prend la première ressource active; `contentItems` prend d'abord toutes les `data-src` et retourne ensuite chaque URL à un objet d'image indépendant.

## Exemple quatre : Autochtone AES - CBC Caricature

```json
{
  "id": "guide-aes-manga",
  "name": "手册示例 AES 漫画",
  "host": "https://www.example.com",
  "contentType": "manga",
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": ".cover@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})",
  "searchResult": "a@href",
  "enableDiscover": false,
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-r-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 ...'\n  },\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    keyEncoding: 'utf8',\n    ivEncoding: 'utf8',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})"
}
```

De cette façon:

- Appliquez vos propres téléchargements de photos;
- répondre au traitement binaire obligatoire;
- Application de l'exécution originale AES - CBC / PKCS7 ;
- Les auteurs de la communication conjointe ne transmettent pas de grandes quantités de texte secret, ni `CryptoJS` .
- Le même objet AES peut être utilisé à la fois sur la couverture et dans le corps du dessin animé.

## Exemple 5 : Nommer les octets JS

```json
{
  "id": "guide-custom-image-manga",
  "name": "手册示例自定义图片处理",
  "host": "https://www.example.com",
  "contentType": 0,
  "loadJs": "function decodeImage(context) {\n  const bytes = new Uint8Array(context.bytes);\n  const key = context.args.xorKey;\n  for (let i = 0; i < bytes.length; i++) {\n    bytes[i] = bytes[i] ^ key;\n  }\n  return {bytes: Array.from(bytes), mimeType: 'image/webp'};\n}",
  "enableSearch": false,
  "enableDiscover": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'js',\n    handler: 'decodeImage',\n    args: {xorKey: 23}\n  }\n})"
}
```

Les vraies règles devraient... `decodeImage` Remplace le site par la transformation de l'octet.

Le nom JS couvre également directement le même gestionnaire, par exemple:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: {Referer: host},
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {xorKey: 23}
  }
})
```

`decodeImage` doit être défini en `loadJs` . Lorsque la collection est restaurée, `loadJs` sera réexécuté, mais la variable globale créée sur une base temporaire pendant la phase de recherche ne sera pas restaurée, de sorte que le paramètre nécessaire doit être placé en `args` .

## Exemple VI: Découverte des écoulements de cascades

`discoverUrl` Contenu du champ:

```javascript
@js:
({
  url: `${host}/booklist?${params.join("&")}`,
  headers: {Referer: host}
})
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
        {"option": "玄幻", "value": "1"},
        {"option": "都市", "value": "2"}
      ]
    },
    {
      "name": "状态",
      "key": "status",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "连载", "value": "1"},
        {"option": "完结", "value": "2"}
      ]
    }
  ]
}
```

Lorsqu'il est utilisé en JSON , les ruptures de ligne et les doubles guillemets doivent être correctement transposés ; ce qui précède peut être collé directement dans l'éditeur de règles multilignes applicable.

## Simplicité à l'ordre d'écriture complexe

1. N'écrivez que `host + searchUrl + searchList + searchName + searchResult` , confirmez que la liste est réussie.
2. Ajouter la couverture, l'auteur, le statut et le profil.
3. Écrire 3 jeux de `chapterList + chapterName + chapterResult` .
4. Écrivez `contentItems` pour garantir le succès du corps d'une page.
5. Ajouter la dernière page, POST , GBK , JS, WebView ou changement d'image.

Il est ainsi plus facile de juger si la requête, la liste ou la règle du champ est une question d'erreur chaque fois qu'une nouvelle variable est introduite.
