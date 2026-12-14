# Adresses et requêtes

Les règles d'adresse sont utilisées dans `searchUrl` , `searchNextUrl` , `recommendUrl` , `discoverNextUrl` , `chapterUrl` , `contentUrl` et une partie de la pause page. Sa tâche n'est pas seulement de revenir à une URL , mais aussi de décrire la méthode, les en-têtes, le corps et le code.

## Modèles normaux URL

L'adresse la plus simple est une chaîne :

```text
/search?q=$keyword&page=$page
```

Variables de modèle supportées :

| Recommandation | Compatibilité | Signification |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Mots de recherche |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Numéro de page actuel, en commençant par 1 |
| `$pageSize` | `${pageSize}` | Contexte de la taille de la page, le flux de règles actuel est habituellement 20 |
| `$result` | `${result}` | résultats en amont, p. ex., détails ou adresses des chapitres |
| `$lastResult` | `${lastResult}` | Le modèle d'adresse correspond aux résultats en amont |
| `$host` | `${host}`、`{{host}}` | Règle `host` |
| `$baseUrl` | `${baseUrl}` | Adresse actuelle de la page |

Le modèle n'est remplacé qu'une seule fois. Si `keyword` est une chaîne de caractères `$page` , il ne sera pas remplacé par une variable de numéro de page.

### Montant relatif URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` analyse le nom de domaine actuel.
- `../page/2.html` Parsed relatif au répertoire de page actuel.
- `//cdn...` est l'adresse relative du protocole, et les ressources photographiques seront unifiées selon HTTPS ; l'adresse de la page suggère un texte complet de `https://` .

## Objet demandé structuré

**Recommandé **Recommandé de retourner à l'objet lorsque POST , en-tête ou code est requis:

```javascript
@js:
(() => {
  return {
    url: "/api/search",
    method: "post",
    headers: {
      "Referer": host,
      "X-Requested-With": "XMLHttpRequest"
    },
    body: {
      keyword: keyword,
      page: page
    },
    requestEncoding: "utf-8",
    responseEncoding: "utf-8"
  };
})()
```

| Propriétés | Type | Annotations |
| --- | --- | --- |
| `url` | Chaîne | Il sera rempli. Il peut être relatif URL . |
| `method` | Chaîne | Par défaut `GET` , qui est converti en majuscules. |
| `headers` | Sujet | La valeur de la clé sera convertie en une chaîne, et le nom de l'en-tête sera traité au cas par cas. |
| `body` | Printemps/Objet/ Liste/ JSON | Request body. Les chaînes sont envoyées par texte, d'autres valeurs sont utilisées comme JSON Conservation des données. |
| `requestEncoding` | Chaîne | URL / Encodage de demande, soutien UTFAnd ... GBK Série. |
| `encoding` | Chaîne | ** Ancienne version compatible **: `requestEncoding` alias, qui ne constituent pas un décodage de réponse. |
| `responseEncoding` | Chaîne | Réponse forcée au décodage de texte, p.ex. `gbk` . |
| `skip` | Bouillon | `true` indique que la demande actuelle a été considérablement contournée. |

JavaScript chaîne retournée URL ou objet n'est plus à remplacer par un gabarit `$page` / `${keyword}`. La chaîne de template doit être utilisée directement dans JS pour calculer :

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Static JSON Objet demandé

N'avez pas besoin de JavaScript ou écrivez une chaîne de JSON dans le champ d'adresses :

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

La chaîne de caractères dans Static JSON sera retournée au remplacement de l'ancien modèle ; JS retourne l'objet.

## Sauter la demande

Les valeurs de retour suivantes créent une "demande de saut" :

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

La règle `""` vide ne signifie pas exactement la même chose qu'un renvoi `null` : un champ vide signifie généralement une adresse par défaut en utilisant le processus; une règle `null` visible signifie qu'une requête n'est pas envoyée.

## GBK Demandes et réponses

```javascript
@js:
({
  url: `/search.php?key=${keyword}`,
  method: "post",
  body: { searchkey: keyword },
  requestEncoding: "gbk",
  responseEncoding: "gbk"
})
```

- `requestEncoding: "gbk"` Pour le paramètre chinois URL et l'encodage de requête.
- Le corps de l'objet inférieur à GBK sera envoyé au plus tard à `application/x-www-form-urlencoded; charset=gbk` .
- `responseEncoding: "gbk"` est utilisé pour répondre au décodage. Les demandes qui ne sont pas remplies se réfèrent à HTTP charset, HTML / XML charset déclaration, UTF - 8 validité, dernière tentative GBK .
- ** L'ancienne version `encoding: "gbk"` ne maquille que le code de requête**. Si la réponse doit également être GBK , écrivez clairement `responseEncoding`.

<a name="webview-mode"></a>
## WebView Mode

Niveau supérieur de la règle :

```json
"fetchMode": "webview"
```

Ce mode utilise une session de navigateur visuel pour charger la page et revenir au rendu HTMLThat 's ce dont j'ai besoin. JavaScript Rendu, Connexion Cookie ou Validation du site GET page.

Reliure :

- Seule la navigation GET est prise en charge.
- Impossible de fermer le dossier temporaire : %s
- Ne revenez pas à HTTP lorsque WebView ne peut pas exprimer POST parce qu'il va perdre la session de navigateur validée.
- N'écrivez pas `@webview:` . L'évaluateur d' adresse actuel rejette expressément les préfixes de `@webview:` , `@web:` , `@http:` et `@hetu:` .

## Cookie & session de connexion

- HTTP répondants `Set-Cookie` entreront dans la séance d'application du règlement.
- Cookie est séparé par des règles, noms de domaine, chemins et Secure et n'envoie pas de noms de domaine non liés.
- WebView Sessions gardent le navigateur Cookie et le statut d'authentification.
- Le `http.*` de JS passe également par le même niveau de demande contrôlé et n'est pas un réseau inactif indépendant.

<a name="javascript-requests"></a>
## Demande centrale JS

```javascript
const text = await http.get("/api/list");
const posted = await http.post("/api/search", { q: keyword }, {
  "X-Requested-With": "XMLHttpRequest"
});
const response = await http.request({
  url: "/api/detail",
  method: "GET",
  headers: { "Referer": host },
  encoding: "gbk"
});
```

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` renvoie le texte de la réponse.
- `http.request(options)` déclarations `{status, url, headers, body, bytes}` .
- `httpByte(url, headers)` retourne les tableaux octets. Les règles standard ne l'utilisent pas pour traiter les images. [Transformation de l'image structurée](06-images-and-transforms.md)。

## Erreurs courantes

- `url` Non cité: `var url = https://...` n'est pas légal JS et devrait être écrit `var url = "https://..."` .
- Faire le lien Markdown URL : `[https://a.com](https://a.com)` non valide `host` ; seul `https://a.com` doit être conservé.
- Dans JS `$keyword` : JS variable `keyword` , `$keyword` n'est qu'un modèle d'adresse normal.
- Le code d'adresse. `@js:` Source URL : Ceci indique habituellement que le champ n'entre pas le processus d'évaluation de l'adresse ou que le sélecteur de page est écrit par erreur dans le champ d'adresse.
