# URL とリクエスト

アドレスルールは、`searchUrl`、`searchNextUrl`、`recommendUrl`、`discoverNextUrl`、`chapterUrl`、`contentUrl`、およびページブレイクの一部で使用されます。 そのタスクは、単にURLに戻すだけでなく、方法、ヘッダー、ボディおよびコードを記述するだけです。

## ノーマル URL テンプレート

一番シンプルなアドレスは文字列です。

```text
/search?q=$keyword&page=$page
```

サポートされているテンプレート変数:

| おすすめ商品 | 互換性 | 意味する |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | 単語検索 |
| `$page` | `${page}`、`{{page}}`、`searchPage` | 現在のページ番号 1 から始まる |
| `$pageSize` | `${pageSize}` | ページのサイズのコンテキスト、現在のルールストリームは通常20です |
| `$result` | `${result}` | 上流結果、例えば、詳細またはチャプターアドレス |
| `$lastResult` | `${lastResult}` | アドレステンプレートは、上流結果に対応する |
| `$host` | `${host}`、`{{host}}` | ルール `host` |
| `$baseUrl` | `${baseUrl}` | 現在のページアドレス |

テンプレートは一度だけ置換されます。`keyword` が文字列 `$page` の場合、ページ番号変数として置換されません。

### 相対的な URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` 現在のドメイン名をパースします。
- `../page/2.html` 現在のページディレクトリに相対的にパースされます。
- `//cdn...` はプロトコルの相対アドレスであり、HTTPS によると、写真のリソースは統一されます。ページアドレスは `https://` の完全なテキストを示唆しています。

## 構造化された要求された目的

**Recommended **POST、ヘッダーまたはコードが要求されるとき、オブジェクトに戻るために推奨される:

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

| プロパティ | タイプ: | アノテーション |
| --- | --- | --- |
| `url` | ストリング | それは満たされます。それは相対的なURLである場合もあります。 |
| `method` | ストリング | デフォルト`GET`は、大文字に変換されます。 |
| `headers` | 演題: | キー値が文字列に変換され、ヘッダ名はケースバイケースで処理されます。 |
| `body` | スプリング/オブジェクト/リスト/ JSON | リクエストボディ。文字列はテキストによって送信され、他の値はJSONデータ保存として使用されます。 |
| `requestEncoding` | ストリング | URL/要求の符号化、サポートUTFAnd ... GBKシリーズ。 |
| `encoding` | ストリング | ** 古いバージョンの互換性 **: `requestEncoding` エイリアス, 応答デコードに量はありません. |
| `responseEncoding` | ストリング | テキストデコードへの強制応答、例えば`gbk` 。 |
| `skip` | ボロール | `true` は現在の要求が著しくバイパスされていることを示します。 |

JavaScript は、URL またはオブジェクトを `$page`/`${keyword}` テンプレートに置き換えることはありません。テンプレート文字列は、JS で直接使用して計算する必要があります。

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## 静的 JSON 要求された目的

アドレスフィールドにJavaScriptまたはJSONの文字列を必要としません。

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

静的JSONの文字列は、執行のレガシーテンプレートの置換に戻ります。JSはオブジェクトを返します。

## リクエストをスキップ

次の戻り値は「ジャンプリクエスト」を作成します。

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

空のルール `""` 戻りと同じ正確には意味しません `null`: 空白のフィールドは通常、プロセスを使用してデフォルトアドレスを意味します。 可視ルール `null` リクエストが送信されないことを意味します。

## GBK リクエストと応答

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

- 中国語URL変数および要求の符号化のための`requestEncoding: "gbk"`。
- GBK の下の目的ボディは `application/x-www-form-urlencoded; charset=gbk` によって送られます。
- `responseEncoding: "gbk"` はデコードに対応するために使用されます。 記入されていないアプリケーションは、HTTP charset、HTML/XML charset 宣言、UTF - 8 妥当性、最後の試み GBK を参照してください。
- ** 古いバージョン`encoding: "gbk"`はリクエストコードのみをマップします**。 応答がGBKである必要がある場合は、`responseEncoding`を明確に書きます。

<a name="webview-mode"></a>
## WebView モード

ルールトップレベル:

```json
"fetchMode": "webview"
```

このモードは、ページをロードし、私が必要とするものをレンダリングするHTMLThat 'に戻るために視覚ブラウザセッションを使用します。 JavaScriptレンダリング、ログインクッキーまたはサイト検証 GET ページ。

結合:

- GET ナビゲーションのみがサポートされています。
- 一時的なフォルダを閉じない: %s
- WebView が有効なブラウザセッションを失うため、POST を表現できないとき、HTTP に戻りません。
- `@webview:` を記述しないで下さい。 現在の住所の査定器は `@webview:`、`@web:`、`@http:` および `@hetu:` の接頭辞を明示的に拒絶します。

## Cookieとログインセッション

- HTTP 応答 `Set-Cookie` ルールセッションを入力します。
- クッキーは、ルール、ドメイン名、パス、セキュアで分離され、関連のないドメイン名を送信しません。
- WebView セッションは、ブラウザのクッキーと認証ステータスを保持します。
- JS の `http.*` はまた同じ制御された要求レベルを通過し、独立した非活動的なネットワークではないです。

<a name="javascript-requests"></a>
## JS 中央リクエスト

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

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` 応答テキストを返します。
- `http.request(options)` は `{status, url, headers, body, bytes}` を返します。
- `httpByte(url, headers)` はバイト配列を返します。 標準ルールは、画像を処理するために使用しません。 画像の復号化を使用する必要があります。 [構造化されたイメージの変形](06-images-and-transforms.md)。

## 一般的なエラー

- `url` 引用されていない: `var url = https://...` は法的JS ではなく、`var url = "https://..."` を記述する必要があります。
- マークダウンリンクをURL : `[https://a.com](https://a.com)` 有効な `host` ; のみ `https://a.com` を保持する必要があります。.
- JS `$keyword` : JS 変数 `keyword` では、`$keyword` は通常のアドレステンプレートのみです。
- アドレスコード。 `@js:` ソース URL : これは通常、フィールドがアドレス評価プロセスを入力するか、ページセレクターがアドレスフィールドに誤って書かれていることを示しています。
