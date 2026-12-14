# セレクターと値の取得

抽出規則はCSS、XPath、JSONPath、規則的な、JavaScript、テンプレート、結果は統合し、代替出口をサポートしています。エンジンは、全式をコンパイルし、単にJSソースコードのグローバル`split("||")`を行うことはありません。

## CSS

```text
@css:.book-item
.book-item
```

`@css:` は省略されるかもしれません。 規則が `//`、`$.` または他の明示的な接頭辞から始めることができないとき、デフォルトの処置は CSS です。

### フィールドを取る

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| ポストフィックス | 結果発表 |
| --- | --- |
| `@text` | ノードテキスト、デフォルト |
| `@html` | ノードHTMLを変換して読みやすいテキストはスクリプトと純粋なタグの干渉を取り除きます |
| `@outerHtml` | 元のノード HTML |
| `@href`、`@src`、`@data-src` | 対応するプロパティ |
| `@abs:href` | **互換性のある構文**:現在の解像度は`href`属性で、その後のアドレス/リソースプロセスによって標準化された真の絶対URL |

### 直接テキストの読み込み

ノードの将来の世代から独自のテキストを区別する場合、可視性`@css:`を使用します。

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` は要素自体の直接テキストを返し、サブエレメントのテキストは含まない。
- `@textNodes` は要素の直接テキスト ノードを返します。通常のリスト ルールに従って複数のマッチング エレメントの結果がマージされます。

### CSS クエリ結果セット操作

結果セットは、完全なCSSセレクターと読者の前に書かれています。

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- 結果は1つの数字で選択し、最後に負の数字がカウントされます。
- `start:end` は `step` に加えることができる 2 つの端の範囲です。
- `!` 指定されたインデックスや範囲を除外します。
- `[-1:0]` 結果の注文.
- 完全なクエリ結果の動作が実行され、したがって`@css:.group@[1]>a`として記述することはできません。

CSS は相対サブセレクターに使用できます。

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

フィールドが現在のリストノードに対して相対的に実行されると、選択は`>`から始まります。これは、現在のノードの直接サブエレメントのみが一致していることを意味します。つまり、現在のノードドメインの`:scope > ...`と同じです。

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` は、現在のノード `a` 内の任意の深さで将来の子孫を要求します。
- `>a@text` 現在のノードの直接サブエレメントのみをクエリー `a` 。
- Foreword `>` Ikan の相対的な CSS 拡張子; selectors `>` 間のまだ正常。 CSS 直接サブセット。

### 現在のリストノード自体は値を取ります

phrases `searchName`、`discoverName`、`chapterName` は、現在のリストノードに対して実行されます。
書き込みは、リストセレクターがターゲット要素を選択しているかどうかによって異なります。

リストノードが外部パッケージである場合、内部要素は継続します。

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

リストノードは既にターゲット`<a>`で、直接現在のノードを読み込みます。

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

現在のエンジンの互換性 `@text`、`@html`、`@outerHtml`、`@href` リード待ち。 `@` 英語で書かれています。
しかし、新しいルールはリードなしで均一に使用されます。 `@` それは... `text` 、 `html` 、 `outerHtml` 、 `href` です。
鉛`@`は完全な選択装置、例えば`a@text`の価値のサフィックスのために主に使用されます。

### 構造の催眠術

ルールエンジンは、ブラウザの最も一般的な構造仮説をサポートしています。

- 子供の場所: `:first-child`、`:last-child`、`:only-child`、`:nth-child(...)`、`:nth-last-child(...)`
- 同じタイプ: `:first-of-type`、`:last-of-type`、`:only-of-type`、`:nth-of-type(...)`、`:nth-last-of-type(...)`
- 簡単な除外: `:not(...)`

`nth-*`は整数者、`odd`、`even`および標準的な`An+B`の方式を支えます:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

HTML の要素 Node、ライン ブレイクおよび純粋なテキストによる位置はシリアル番号を取りません; `*-of-type`
同じ親ポイントで同じラベル要素間でのみカウントします。

現在のブラウザ CSS4 は完了しません。 `:has(...)`、`:is(...)`、`:where(...)`、
`:hover`、`:active`、`:checked`および`::before`のようなhypocrisy要素は規則セレクターの使用のために利用できません。
これらのケースは、それらを表現できない場合は、JavaScript を使用して、安定したクラス名/属性セレクターに置き換えるべきです。

### 古いバージョン CSS 短い

古いルールのインポートを保存します。

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

新しいルールは、標準的なCSSセレクターに優先されます。

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` は omitted であり、`//` の先頭で自動的に識別されます。

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

現在のエンジンは、完全なW3C XPathエンジンではなく、規則的な解像度で要求されるXPathのサブセットを生成します。 明確なサポート:

- `/` サブ軸、`//` の子孫軸、および `/html/body/...` の絶対パス;
- `[2]` の後ろのグループ化 `(//div)[2]`;
- `[@id="content"]`、`[@data-type="book"]` のような属性;
- プロパティには`contains(@class, "item")`が含まれています。
- テキストは `contains(normalize-space(.), "下一章")` を含んでいます;
- `and`、`or` の組合せは言葉で囲みます;
- `/text()` はテキストを取る、`/@href` は特性、`/html()` は読みやすいテキストに転換します、`/only()` は多用性がある内部のノードの読書を使用します。

任意のXPath軸、関数、複雑な単語も動作する可能性があることを推測しないでください。上記の範囲を超えて行く場合は、代わりにCSSまたは`@js:`を使用して、実際の応答でそれを検証してください。

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` は省略されるかもしれません、接頭辞は敏感ではないです。

リスト内のJSONオブジェクトごとに値を取り戻す:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## 正規値

** 古いバージョンは互換性があります**: `:` から始まる現在のテキストから通常のマッチを得ることができます:

```text
:第\d+章
```

複雑な正当性は、より読みやすくなる交換規則またはJSsをお勧めします。

## 結果の結合された`&&`

`&&` は、すべてのブランチを実装し、結果を統合します。

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

同じページに適用するカード構造の2種類があります。CSSの「断線」ではありませんが、ルールの結果の組み合わせです。

## Stagger マージ `%%`

`%%` は、すべての枝が排出されるまで枝の順序で 1 つの結果を取ります:

```text
.primary%%.secondary
```

両方がそれぞれ`[A1, A2]`と`[B1, B2, B3]`を返す場合、結果は次のとおりです。
`[A1, B1, A2, B2, B3]` . これは、レガドのstaggered式の構文を保存するために使用される, これは、`&&`に等しくありません.

## 代替バック `||`

`||` は左から右に実行し、最初の非空の結果を返します。

```text
.primary-title@text||h1@text||title@text
```

JS`||`と競合しない :

```javascript
@js:result.name || "未知名称"
```

コンパイラは、引用符、ブラケット、オブジェクト、配列、定期的な内部で分離器を識別し、盲目に分割しません。

## チェーン JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

導入の順序:

1. `.bookname>a@href` は、最初に URL のリストを返します。
2. `@js:` は、リスト内の各 URL に対して個別に実行されます。
3. 各JS `result` は、現在のシングル URL 文字列です。
4. 各JSの戻り値が最終リストに統合されます。

JS が一度に全リストを処理する場合は、`@js:` で開始し、JS で選択を呼び出します。

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

また、JS の戻り値をフォローアップアナリストに引き続き付与することもできます。

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

実行の順序は: JS は最初に実行し、JSON 文字列またはオブジェクトを、`@json:$..url` を返します。
この戻り値からすべての写真のアドレスを取ります。 その後の段階でのタグは、JavaScriptのトップレイヤーにある必要があります。 文字列の書き込み、
通常のオブジェクトまたは関数内の`@json:`は、ステージセパレータとして使用されません。

## ストリングテンプレート `{{...}}`

```text
作者：{{.author@text}}
```

複数のリストの値がインデックスによってグループ化されます。

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

2つのリストの長さが異なる場合、結果はより短いリストです。

## レプリカ `##`

フォーマット:

```text
规则##正则##替换文本##是否只替换第一个
```

例:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- マッチを削除するために置換テキストを記述しないでください。
- 最後の段落 `true` は、最初ののみの置換を示します。 `false` またはすべての置換を省略します。
- `$1` と `${1}` のキャプチャグループをサポートするテキストを置換します。
- `##` はトップの文法として分析され、非常に複雑な時間で JS と交換することをお勧めします。

JSON を書くとき、規則的な規則の否定的なスラッシュは別の JSON 転換を通って行きます。例えば、ろ過
`.txtnav@html` から `dingdianzww.org` :

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON は解読しました、実際の正当は `dingdianzww\.org` です。 `@` は Ikan の規則の分離器、直接書かれます
`@` 十分です。`\@` を書いていません。これは法的変換 JSON ではありません。

## リストと文字列の違い

- リストフィールド。
- 値フィールドは複数の文字列を返します。
- 内部呼び出しが単一の文字列を必要とする場合、複数の値が2つのスペースで接続されます。
- JS に依存して、要素オブジェクトを JSON に自動的にオンにしないでください。 JS 境界を交差する HTML ノードは、HTML の文字列で表現されます。
