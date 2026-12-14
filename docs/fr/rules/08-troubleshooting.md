# Dépannage

L'erreur de la règle doit être vérifiée à l'étape de la mise en œuvre, plutôt que d'être re-choisi à plusieurs reprises lorsque l'on observe un défaut de charge.

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## Cinq tests en premier.

1. `host` est pure URL , pas le lien Markdown.
2. La requête d'adresse atteint finalement la page attendue et est réorientée vers la connexion, authentifier ou 404 pages.
3. `*List` Pour trouver ou non des nœuds.
4. Dans un seul nœud, `*Name` et `*Result` ne sont pas vides. Les moteurs rejettent les noms ou les éléments de URL qui sont vides.
5. Indique si un relatif URL doit être relatif à la page actuelle, plutôt qu'une simple chaîne orthographiée `host` .

## Classement trouvé affichant le code source JS ou `${theme.name}`

La raison est généralement `discoverUrl` de ne pas entrer l'exécution JS d'abord, ou les règles ne commencent pas vraiment avec `@js:` .

Inspection :

- S'il n'y a qu'un écart avant `@js:` ;
- Indique s'il est mal écrit comme `@js` / `@JS ` / empreinte plein angle;
- JS retourne en fin de compte `频道::分类::URL` chaîne ou liste;
- Indique si `theme` est mal utilisé dans une chaîne.

L'ordre actuel de classement est: `@@DiscoverRule:` → au début `@js:` → legacy `::` .

## `FormatException: Unexpected character ... (async() => {`

Cela signifie que le code source JavaScript est envoyé à JSON solveur au lieu de JS temps d'exécution.

Causes fréquentes:

- Les champs ne prennent pas en charge JS, mais se contentent de publier le code source JS;
- Il doit être écrit en `@js:` sans préfixe.
- L'appelant rechaîne/resout l'objet auquel JS est retourné.

## `Converting object to an encodable object failed: Instance of 'Element'`

Cela signifie que HTML , `Element` objets sont envoyés directement à la limite JSON. Traverser la limite JS devrait passer des chaînes, des tableaux ou JSON objets sans les objets Dart/ HTML DOM.

Utilisation prioritaire:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

ou avant JS `@text` / `@html` / `@outerHtml` / `@href` Transforme un noeud en une corde.

## `ReferenceError: 'xxx' is not defined`

Vérifiez d'abord le domaine JS :

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Déplace la déclaration variable à l'extérieur de `if` . Si une fonction n'existe pas, vérifiez que `loadJs` est initialisé avec succès et que le nom de la fonction est cohérent.

## `TypeError: not a function`

Causes fréquentes:

- Oubliez `await css(...)` , appelez Promesse `.join()` / `.map()` ;
- Appelez la fonction `loadJs` non définie;
- Considérez les tableaux retournés par `httpByte` comme des objets de `{bytes}` ;
- `result` de la chaîne JS est une chaîne unique, pour laquelle seules les fonctions d'affaires basées sur le tableau sont appelées.

## `SyntaxError: unexpected token '<'`

Fréquent:

```javascript
JSON.parse(result)
```

Cependant, `result` est en fait la mauvaise page d'entrée/page au début de `<!DOCTYPE html>` . Vérification des demandes URL , HTTP , Cookie, Referer, User-Agent et `fetchMode` .

## HTTP 404. C'est dans l'adresse. `%40js%3A...` .

Cela signifie qu'un paragraphe `@js:` entier est utilisé comme une chaîne URL et est codé URL .

Inspection :

- JS est écrit dans le champ d'adresse (par exemple) `contentNextUrl` au lieu du champ d'attribut normal;
- Que cela commence vraiment par `@js:` ;
- Indique s'il faut ou non utiliser la nouvelle version du moteur de règle qui prend déjà en charge l'adresse JS.

## La liste ne correspond pas, mais l'ancienne version ne correspond pas.

Par exemple:

```text
.newbook_list&&.articlegeneral
```

Soutien actuel pour `&&` combiné. S'il n'y a pas de résultat:

1. Vérifie si la réponse actuelle contient vraiment ces deux nœuds.
2. Vérifie si vous obtenez une page de bureau et les règles sont un sélecteur de version mobile, ou vice versa.
3. Vérifiez Utilisateur-Agent, Cookie et le final URL .
4. Essais distincts `.newbook_list` et `.articlegeneral` .

## Il y a des nœuds de liste, mais la page ne dit toujours aucun contenu

La liste des travaux exige que les articles `name` et `result` entrent en vigueur en même temps; le chapitre exige que les articles `chapterName` et `chapterResult` ou `chapterPayload` aient au moins une validité.

Essai unique:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

La liste est la même.

## `chapterUrl` Il ne reste plus de chapitre.

`chapterUrl` Si vous quittez un espace, vous hériterez normalement des détails de votre travail.

- `searchResult` / `discoverResult` ne pointe pas la page de la table des matières;
- `chapterList` est la mauvaise structure de page;
- Chapitre API ou autre URL au moment où `chapterUrl` est requis;
- Page nécessite WebView sessions de rendu ou de connexion.

## La page du répertoire est toujours chargée

Le répertoire continuera aussi longtemps que `chapterNextUrl` retournera le nouveau URL non visité . Si un modèle `$page` pur est utilisé, le serveur retourne une page dupliquée pour des nombres super-large, URL a été différent et le moteur ne peut pas être jugé plus tard en URL .

Propose un véritable lien de la page à la page suivante :

```json
"chapterNextUrl": ".next@href"
```

La dernière page ne s'arrête pas naturellement à `.next` .

## `paginationCycle`

La méthode + URL + corps est exactement la même que la page demandée. Vérifie si `$page` est réellement impliqué dans le calcul URL / corps, ou si le sélecteur de page suivant est incorrect au sujet du lien de page actuel.

## Demande de délai, retour de détails page plus réussie

Timeout est une requête ratée, pas une erreur grammaticale basée sur des règles. Cliquez sur les pages et les détails doivent utiliser la même session de règle et le fournisseur de contenu de chapitre rétreignable.

L'auteur de la règle devrait encore examiner:

- b) Si le site est limité en vitesse;
- si le référent/le témoin/l'utilisateur-agent est conservé dans la demande de chapitre croisé;
- JS n'a pas de cycle d'attente ou illimité pendant plus de cinq secondes.

## Spectre chinois

Des écarts sont apparus pendant la phase de décodeur de la réponse, sans rapport avec CSS / XPath .

Ordre de traitement:

1. Vérifiez HTTP `Content-Type` charset.
2. Vérifiez HTML `<meta charset="gbk">` ou XML Encodage.
3. Écrivez explicitement `responseEncoding: "gbk"` dans la demande structurée.
4. Si le mot de recherche est aussi GBK , écrivez `requestEncoding: "gbk"` .

N'écrivez pas seulement le legs `encoding: "gbk"`, mais supposez que la réponse doit être décodée par GBK ; c'est un alias de code de requête.

## Image Afficher la charge échouée

Trois niveaux d'inspection :

1. URL Extrait : `contentItems` Retourner correctement URL ou `{url,...}` .
2. Demande de photo: Référentiel, Utilisateur-Agent, Cookie, HTTP est nécessaire ou non.
3. Traitement/ Décodage : si les octets normaux sont vraiment des images ; si AES clé/ iv/ Mode/ rembourrage est correct ; si le nom JS renvoie des octets valides et MIME .

### `Bad GBK encoding 0x...`

Ce n'est pas une erreur grammaticale de AES , mais le texte secret entre dans le déchiffrement du texte avant le déchiffrement. Après avoir utilisé structuré `{url, transform}` , le résolveur d'image demande une réponse binaire. [Demande d'image et changement](06-images-and-transforms.md)。

### AES ne peut pas être montré après

- Clé UTF -8 texte ou hex/base64?
- Clé décodée 16/24/32 octets?
- CBC IV est 16 octets?
- Station PKCS7 ou rien ?
- Le texte secret contient-il une tête/préfixe personnalisée qui doit être supprimée? S'il doit être traité avant que la définition ne soit définie, il devrait être nommé JS.

## WebView Non pris en charge POST/corps

Il s'agit d'une contrainte claire, pas d'un problème de réseau. `fetchMode: webview` supporte seulement la navigation GET. Si une recherche doit être POST , il faut :

- Remplacer l'ensemble de la règle par `fetchMode: http` et respecter le site par HTTP Cookie/request en-tête; ou
- Utilisez le site GET pour rechercher l'accès.

N'utilisez pas `@webview:` pour essayer de changer une seule adresse, le préfixe n'est pas pris en charge.

## Comment juger si c'est une règle ou une station ?

- La même URL ne peut être consultée sous l'actuel User-Agent/Cookie : adressez d'abord le site Web/réseau/certification.
- La demande a été acceptée et la réponse a été ciblée, mais `*List` était vide : la sélection est une question.
- `*List` a des éléments, mais tous les éléments ont été rejetés: `*Name` ou `*Result` .
- Toute la section de l'adresse est la JS ou `%40js` : la phase d'évaluation de l'adresse est problématique.
- JS stock track points à `analyzer.js` : Voir le numéro de ligne JS, champ, type Promesse et retour.
- L'image URL est accessible mais l'image décodée a échoué : vérifiez si elle est chiffrée, HTML réponse en chaîne sans échec ou erreur MIME.
