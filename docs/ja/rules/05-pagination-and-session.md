# ページ分割とセッション

ルールには、検索ブレイク、ディスカバリーブレイク、コンテンツページのチャプターテーブル、同じチャプターのメイン部分のページのブレイクの4つの異なるページがあります。それらはまさに同じタイプの入力、トリガー、ストップ条件ではありません。

## ページ検索

### モードI: `searchUrl` あなた自身の`$page`を取ります

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` `searchUrl` が `$page` か `searchPage` を含んでいる場合、ユーザーは次のページを要求するときエンジンは `searchUrl` を再評価します。

### モード2: 現在の応答から次のページを取る

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` 現行のページには、CSS / XPath / JSONPath / JS のルールのように見えます。 相対リンクは、現在の検索ページとして `baseUrl` です。

```html
<a class="next" href="page-2.html">下一页</a>
```

現在のページは `https://example.com/search/index.html` で、次のページは `https://example.com/search/page-2.html` です。

セレクターが複数の値を返すと、エンジンは最初の非空のURLのみを使用します。セレクターは、次のページを正確にヒットし、以前のページなどのリンクを同時にヒットしないでください。

`searchNextUrl` の `@js:` はページの抽出規則に属します。 次のページ URL 文字列が返され、要求されたオブジェクトが返されるべきではありません。

### モード3:`searchNextUrl`はテンプレートです

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

セレクターのように見えないときは、アドレステンプレートで行います。

## ディスカバリーページブレイク

このページのブレイクは、検索ページと似ていることが判明しました。

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` 空と現在のカテゴリ URL ハム `$page` / `searchPage` / `{{page}}` , 次のページで分類を再評価 URL .
- `discoverNextUrl` は選択がなされたとき現在の見つけられた応答から抽出されます。
- 構造化された最初のページ要求はPOSTであり、次のページは、ページからリンクしてGETに変換できます。
- `discoverNextUrl` の `@js:` は URL 文字列を返し、要求されたオブジェクトを返すべきではありません。

## `@js:` 見つかったクラス

`discoverUrl` `@js:` から始まると、JS を最初に実行し、戻り値をカテゴリのリストに変換し、次に lgacy `::` で解決します。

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

戻りを許可する:

- 単一の文字列;
- (a) 文字列/オブジェクトのネストリスト。
- (a) リクエストの構成オブジェクト(要求された値がカテゴリとして保存されます)。
- `null` は分類がないことを示します。

間違った古い行為は、JSを実行する前に`::`によってソースコードを分割することです。現在の分類器は、最初に`@@DiscoverRule:`をチェックし、`@js:`で始まり、最後にレガシーの文字列を残します。

## 新しいエディションは、滝を発見しました, `@@DiscoverRule:` .

組み合わせアドレスを複数行フィルタで生成します。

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

滝のアドレス式を使うことができます:

- `host` : ドメイン名をルード。
- `rules` : `{name,key,option,value}` は、各行に現在選択されています。
- `values.筛选键` : `key` を押して、現在選択されている行の値を読み込みます。例えば、
  `values.area`、`values.year`；
- `params`: `key=value` のような変数のリスト。

URL または `url`/`headers` の要求を持つ人の文字列を返すこともできます。 JSON の滝構成は `rules` で、別名 `list` と互換性があります。

ウォーターフォールの現在の式は動的ページ番号を直接使うことができます。実際にリクエストを送信すると、アプリケーションはページのブレイク式を保持します。
現在のページに基づいて、GET URL と POST 体のページは自動的にオンにすることができます:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

次のページはサポートされます。

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- 限られたアルゴリズムはまた整数者、ブラケットおよび`+ - * / %`を支え、任意JavaScriptを強制しません。

例えば、POST JSON インターフェイスは 0 から始まり、オフセットを使用する。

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

空白のままの`discoverNextUrl`は、コンボリクエストがページブレイク式を含んでいる限り、現在のアプリケーションが使用されます。
グループのグループ化とフィルタリンググループは、次のページの完全リクエストを生成します。 Webサイトが応答して次のリンクを返す場合、または次のページ
Algorithms はページ番号式で記述できず、`discoverNextUrl` で埋められます。 それらはまだ空でないときより高い優先順位を持っています。

### グループグループ フィルター

映画、テレビ番組、アニメーションなど、第一レベルのチャンネルが独立して上映される必要がある場合、それらは最上階にあります。
`rules` は `groups` を読みました。 各サブグループに独自の `rules` があります:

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

グループ化式は`host`、`rules`、`params`に加えて使用することができます:

- `group.id` : 現在のレベルIチャンネルの安定化
- `group.name`: 現在のレベルIチャネルは名前を表示します;
- `group.path` : 例のチャンネルパス;
- `group.自定义字段` : `rules`/`list` 以外のオブジェクトのクラスターの文字列または数値フィールド。

クエリパラメータの代わりに固定位置パラメータを使用すると、選択した値は`values.筛选键`で選択できます。
_その他の組織

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

チャンネルを1行目で表示し、現在のチャンネルのフィルタラインのみ、それぞれを別々に保つために適用して下さい
チャネルは、選択した組み合わせを持続します。. 元のシングルグループ化 `rules` 最上位レベルの継続互換性があります。.

## ショートプレイは更新をおすすめします。

`recommendUrl` のみが `discoverNextUrl` を継続するように構成されており、空のときにエントリのブレイクテンプレートを使うことができます。 設定された `recommendFeed` の場合、次のリクエストは独立した `nextRequest` で生成され、最初のリクエストのみが空のときに作成されます。 [ショートプレイは更新をおすすめします。](11-short-drama-recommendations.md#recommendation-pagination)。

## チャプターカタログページブレイク

```json
"chapterNextUrl": ".right>a@href"
```

ディレクトリのローディング プロセス:

1. ページ1
2. 現在のページチャプターをすぐにパースして追加します。
3. 読み込まれたページと現在のセクションのリストのUIを通知します。
4. 現在のページから次のページを検索するには、`chapterNextUrl` を使用します。
5. 次のページが空ではなく、訪問されていない限り、続行します。

** チャプターのリストには20ページの固定限度はありません**。URLコレクションにアクセスしてサイクルを停止し、URL章で重くなります。

サイトの各ページとページ間が "最後の章" で返されると、次のように設定します。

```json
"chapterSourceOrder": "desc"
```

アプリケーションはローディングの起源の順序を保ち、ローディングの後で新しい標準の読書順序に全ディレクトリを転換します。
`@css:...@[-1:0]` 1ページで1つの選択だけを反転し、ディレクトリの完全なページ並べ替えを表現しません。

`chapterNextUrl` はアドレステンプレートでも構いません。

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

しかし、サイトが最後のページで異なるURLに任意のページ番号の重複を返すと、純粋な`$page`テンプレートは、それが終了したときに自動的に知らされません。 優先順位は、実際の "次のページ"リンクに与えられています。

`chapterNextUrl` が CSS 、 XPath 、 JSONPath または `@js:` であるとき、それは内容ページの現在の表に応答します; 相対リンクは `baseUrl` の現在のディレクトリページ アドレスとパースされます。 複数の値が返されるとき、最初の非空 URL だけが使用されます。

## テキストの一部

1_2.html、1_3.html に分けられたチャプターのためのウェブサイト:

通常のページでは、次のページを直接 CSS から読むことができます。

```json
"contentNextUrl": "a.next@href"
```

JavaScript はリンクテキストやページ構造に応じて判断する必要があります。

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS、XPath、JSONPath および `@js:` はすべて現在のテキスト・ブレイクに応答しています。相対リンクは現在のページ・ブレイク・アドレス `baseUrl` と解読されます; 複数の値が返された場合、最初の非空 URL が使用されます。 JS `result` は HTML 、 `baseUrl` は現在のページ・ブレイクであり、 `page` は要求されるページの数です。

保護の現在の状態:

- `contentNextUrl` `null`/空の文字列を返すと停止します。
- 次のページ URL 現在のページと同じ時間で停止します URL ;
- 新しいページ `contentItems` 空にすると停止します。
- ** 同じチャプターのメイン部分で最大20ページの読み込み。** これは、チャプターのメイン部分の最大の保護限界であり、チャプターディレクトリのページの制限はありません。

## ページブレイクループ

検索とディスカバリーストリームは、要求されたシグネチャを記録します。メソッド、URL、ボディを含みます。次のページが同じリクエストを生成した場合、無制限のリトライの代わりに`paginationCycle`が報告されます。

ディレクトリページは、URL へのアクセスでサイクルを停止します。ページブレイクは、次のページアドレスを実際に作成する必要があります。

## `result` および `lastResult`

理解の原則:

- **住所の規則**:`result`は通常前のフェーズURLの結果です。
- ** パーシングルール**:`result`は、現在の応答、現在のリストノード、またはチェーンの上部の単一の値です。
- `lastResult` `result` 変更しても現在の規則が HTML/Subnode に、上流アドレスがまだ利用できるように上流プロセスの結果を達成して下さい。

たとえば、チャプターページには「すぐに読む」コンテンツとリンクの次のレベルの両方が含まれている場合があります。また、`contentItems`は、ページから現在の`result`または`lastResult`を選択することができます。

## JSセッション範囲

- 初期セッションで`loadJs`を1回実行します。
- 各ルールが実装される前に、グローバル変数が更新されます。
- ワークのディレクトリが読み込まれるようになり、ボディが見えるワークフローセッションを共有するために読み込まれるので、JSが設定したグローバル変数は、その後のJSで使用できます。
- 異なるルールと同時プロセスは、グローバルオブジェクトを共有しません。
- セッションは、対応するプロセスを離れるときに破棄されます。JSグローバル変数で永続的なログイン情報を保存しないでください。ログインセッションは、Cookieセッションで管理する必要があります。
