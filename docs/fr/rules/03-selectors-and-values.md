# Sélecteurs et valeurs

Les règles d'extraction supportent CSS , XPath , JSONPath , regular, JavaScript , template, result fusion et sortie alternative. Le moteur compile toute l'expression, et ne fait pas simplement un global `split("||")` pour le code source JS.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` peut être omis. Lorsque les règles ne commencent pas par `//` , `$.` ou d'autres préfixes explicites, le traitement par défaut est CSS .

### Prenez les champs

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| Fixe après | Résultat |
| --- | --- |
| `@text` | Noeud texte, par défaut |
| `@html` | Convertir le nœud HTML en texte lisible supprime les scripts et les interférences pures des tags |
| `@outerHtml` | Node original HTML |
| `@href`、`@src`、`@data-src` | Propriétés correspondantes |
| `@abs:href` | ** syntaxe compatible**: la résolution actuelle est `href` attribut, vrai absolu URL normalisé par le processus d'adresse/ressources subséquent |

### Lecture directe du texte

Pour distinguer le propre texte du noeud de celui des générations futures, utilisez le visible `@css:` :

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` renvoie le texte direct de l'élément lui-même, qui ne contient pas le texte des sous-éléments.
- `@textNodes` retourne le nœud texte direct de l'élément ; les résultats de plusieurs éléments correspondants sont fusionnés selon les règles de la liste normale.

### CSS Opération de l'ensemble des résultats de la requête

L'ensemble des résultats est écrit après le sélecteur complet CSS et avant le lecteur:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Sélectionnez un résultat pour un seul nombre, et les nombres négatifs sont comptés à la fin.
- `start:end` est une plage de deux extrémités qui peut être ajoutée à `step` .
- `!` Exclut les indices ou les gammes spécifiés.
- `[-1:0]` Réorganiser les résultats.
- L'opération a été exécutée pour le résultat complet de la requête et ne peut donc pas être écrite comme `@css:.group@[1]>a` .

CSS peut être utilisé pour les sous-sélectionneurs relatifs:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

Lorsque les champs sont exécutés par rapport au nœud de liste actuel, la sélection commence par `>` ce qui signifie que seuls les sous-éléments directs du nœud courant sont appariés, ce qui signifie l'équivalent de `:scope > ...` dans le domaine de nœud actuel :

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` demande toute progéniture future à n'importe quelle profondeur dans le nœud actuel `a` .
- `>a@text` Interroger seulement les sous-éléments directs du nœud actuel `a`  .
- Avant-propos `>` Extensions relatives à Ikan CSS; entre sélecteurs `>` Toujours normal. CSS Sous-ensemble direct.

### Le nœud de la liste actuelle prend de la valeur

Les phrases `searchName` , `discoverName` , `chapterName` sont exécutées par rapport aux nœuds de liste actuels.
L'écriture dépend du choix de l'élément cible par le sélecteur de liste.

Lorsque les nœuds de la liste sont des emballages extérieurs, les éléments internes doivent être maintenus:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

List Node est déjà la cible `<a>` , lire directement le noeud actuel:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Compatibilité actuelle du moteur `@text` -`@html` -`@outerHtml` -`@href` Attendre la tête. `@` C'est écrit en anglais.
Mais les nouvelles règles sont utilisées uniformément sans plomb. `@` C'est... `text` `html` `outerHtml` `href`
Le plomb `@` est utilisé principalement pour le suffixe de valeur dans le dispositif de sélection complet, p. ex. `a@text` .

### Hypothèses structurelles

Le moteur de règle supporte les hypothèses structurelles les plus courantes dans le navigateur:

- Emplacement des enfants: `:first-child` , `:last-child` , `:only-child` , `:nth-child(...)` , `:nth-last-child(...)`
- Même type : `:first-of-type` , `:last-of-type` , `:only-of-type` , `:nth-of-type(...)` , `:nth-last-of-type(...)`
- Exclusion simple: `:not(...)`

`nth-*` Supports entiers, `odd` , `even` et formules standard `An+B`:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Position par noeud d'élément, sauts de ligne et texte pur en HTML ne prendra pas de numéros de série; `*-of-type`
Compte seulement entre les mêmes éléments d'étiquette au même point parent.

Le navigateur actuel CSS4 n'est pas complet. `:has(...)` , `:is(...)` , `:where(...)` ,
Les éléments hypocristiques tels que `:hover` , `:active` , `:checked` et `::before` ne peuvent être utilisés dans les sélecteurs de règles.
Ces cas doivent être remplacés par un sélecteur de nom de classe/attribut stable, en utilisant JavaScript s'il n'est pas possible de les exprimer.

### Ancienne version CSS Mémoire

Enregistrer pour l'importation des anciennes règles:

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

La nouvelle règle donne la préférence au sélecteur standard CSS.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` peut être omis et automatiquement identifié au début de `//` .

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

Le moteur actuel produit un sous-ensemble de XPath requis pour la résolution des règles, qui n'est pas un moteur W3C XPath complet.

- `/` sous-axe, `//` axes descendants et `/html/body/...` chemin absolu;
- `[2]` et derrière le groupe `(//div)[2]` ;
- Attributs tels que `[@id="content"]` , `[@data-type="book"]` ;
- Les propriétés comprennent `contains(@class, "item")` ;
- Le texte contient `contains(normalize-space(.), "下一章")` ;
- `and` , `or` combinaisons dans le terme;
- `/text()` prend du texte, `/@href` prend des propriétés, `/html()` converti en texte lisible, `/only()` utilise la lecture de nœuds intérieurs compatibles.

Ne devinez pas qu'un mot d'axe, de fonction ou complexe XPath peut aussi fonctionner. Si vous allez au-delà de la plage ci-dessus, utilisez plutôt CSS ou `@js:` et vérifiez-le avec une réponse réelle.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` peut être omis, le préfixage n'est pas sensible.

Valeurs de récupération pour chaque objet JSON de la liste:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Valeur régulière

** L'ancienne version est compatible** : une correspondance régulière peut être obtenue à partir du texte actuel commençant par `:` :

```text
:第\d+章
```

Les positifs complexes recommandent des règles de remplacement ou JSs , qui sont plus lisibles.

## Résultats combinés `&&`

`&&` mettra en œuvre toutes les directions générales et consolidera les résultats:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

Il y a deux types différents de structures de cartes qui s'appliquent à la même page. Ce n'est pas une "intersection" de CSS , mais une combinaison des résultats des règles.

## Fusion par aggloméré `%%`

`%%` prendra un résultat dans l'ordre des branches jusqu'à ce que toutes les branches soient épuisées:

```text
.primary%%.secondary
```

Si les deux renvoient respectivement `[A1, A2]` et `[B1, B2, B3]`, le résultat est :
`[A1, B1, A2, B2, B3]` . Il est utilisé pour préserver la syntaxe de l'expression décalée de Legado, qui n'est pas équivalente à `&&` .

## Alternative arrière `||`

`||` exécutera de gauche à droite et retournera le premier résultat non vide:

```text
.primary-title@text||h1@text||title@text
```

Pas en conflit avec les JS `||` :

```javascript
@js:result.name || "未知名称"
```

Le compilateur identifiera le séparateur dans les guillemets, les crochets, les objets, les tableaux et les intérieurs réguliers et ne divisera pas aveuglément.

## Chaîne JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Ordre de mise en œuvre:

1. `.bookname>a@href` retourne la liste de URL en premier.
2. `@js:` exécute séparément pour chaque URL de la liste.
3. Chaque JS `result` est la seule chaîne actuelle URL.
4. La valeur de retour de chaque JS est fusionnée dans la liste finale.

Si vous voulez que JS traite l'ensemble de la liste à la fois, commencez par `@js:` , appelez la sélection dans JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

Vous pouvez également continuer à donner la valeur de retour JS à un analyste de suivi.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

L'ordre d'exécution est : JS exécute d'abord et retourne la chaîne ou objet JSON, puis `@json:$..url`
Prenez toutes les adresses de photos de cette valeur de retour. L'étiquette à l'étape suivante doit être située à JavaScript couche supérieure;écrit en chaînes,
`@json:` à l'intérieur du régulier, objet ou fonction ne sera pas utilisé comme séparateur d'étape.

## Modèle de chaîne `{{...}}`

```text
作者：{{.author@text}}
```

Les valeurs de listes multiples sont regroupées par index :

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

Si la longueur des deux listes est différente, le résultat est une liste plus courte.

## Remplacer `##`

Format:

```text
规则##正则##替换文本##是否只替换第一个
```

Exemple :

```text
.title@text##\s+## ##false
text##book##novel##true
```

- N'écrivez pas de texte de remplacement pour supprimer la correspondance.
- Le dernier paragraphe `true` indique le remplacement du premier; `false` ou l'omission de tous les remplacements.
- Remplacer le texte à l'appui des groupes de capture `$1` et `${1}`.
- `##` sera analysé comme un grammatical supérieur, et il est recommandé d'être remplacé par JS à un moment très complexe.

Lors de l'écriture de JSON , la barre oblique négative dans la règle régulière passe par une autre conversion de JSON.
`.txtnav@html` sur `dingdianzww.org` :

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON décodé, le positif réel est `dingdianzww\.org` . `@` est le séparateur de la règle Ikan, écrit directement
`@` suffit; n'écrivez pas `\@` , qui n'est pas une conversion légale JSON .

## Différence entre la liste et la chaîne

- champ de liste.
- Le champ de valeur renvoie plusieurs chaînes.
- Lorsqu'un appel interne nécessite une seule chaîne, la valeur multiple est connectée en deux espaces.
- Ne comptez pas sur JS pour faire tourner automatiquement l'objet de l'élément à JSON . Le noeud HTML qui franchit la frontière JS est exprimé en une chaîne de HTML .
