# JavaScript

JavaScript は、セレクターによって表現できない計算、動的アドレス、シグネチャ、データ整数およびカスタムバイトに使用されます。現在のモバイルエンドは、QuickJS 実行ルールスクリプトを使用します。

## 基本情報

```javascript
@js:
(() => {
  return result.trim();
})()
```

ステップ コード:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

JS ルールは返すことができます。

- `string` / `number` / `boolean`
- `null`
- JSON オブジェクト
- 配列(上記値を含む)
- 約束、`async` IIFE の結果を含む

アドレスフィールド(`recommendUrl`および`recommendFeed.nextRequest` JSのアドレスを含む)は、URL文字列、要求されたオブジェクト、または `null` のみを受け入れます。 `discoverUrl` JSは文字列、リスト、または要求されたオブジェクトを返すことができることがわかりました。 コミック `contentItems` は、ページごとに画像 URL または構造化されたオブジェクトを返します。 同じページの代替描画ベッドは、同じページ上のオブジェクトの `lines` 配列にあり、全体で表示されます。[コミックフォトラインと図面](06-images-and-transforms.md#manga-image-lines). ビデオ `contentItems` は URL を返すことができますまたは[ビデオリソースオブジェクトとその配列](01-fields.md#video-resources)。

## グローバル変数を保持する

各実装の前に、次の変数が更新されます。

| 変数 | 意味する |
| --- | --- |
| `result` | 現在の入力。 アドレスルールは通常、上流結果です。 テイクアップルールは、現在の応答または現在のチェーン値です。 |
| `lastResult` | 上流相の欠点。例えば、本文は章のエントリを保存するために分析することができます。 |
| `baseUrl` | 現在のページアドレス。 |
| `host` | ルール `host` . |
| `page` | 現在のページ番号は1から始まります。 |
| `pageSize` | コンテキスト内の現在のページサイズ。 |
| `cookie` | ルールクッキーのコンテキスト。 |
| `keyword` | 検索語;非検索ステージは通常、空の文字列です。 |

注意:

- JS `keyword`、`page`、`result`、`$keyword`、`$page`、`$result`。
- これらの予約を恒久的なグローバル状態として自己発見しないでください。次の実装の前に更新されます。
- 型 `result` は、実行の場所に依存します。, 文字列, JSON , 配列またはバイト配列. 使用する必要がある場合 `Array.isArray(result)` または `typeof result` 最初に.

## チェーンJSと独立JS

### 連鎖JS: 値バイ値の実行

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS 最初に写真 URL リストを取得します。, JS は、毎回 URL を実行します。, 各回 `result` 単一の文字列です。.

### 独立JS:自己評価リスト

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

この時点で、JS は 1 回だけ実行され、`result` は現在のページの応答全体です。

### JSは後続的に解析し続けます

古いバージョンのルールは、JS の後の JSONPath、CSS または XPath の追加を可能にします。新しいバージョンでは、このマルチステージの実装も保持します。

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

これは`@json:`としてJavaScriptです。エンジンは、JSをフロントで起動し、戻り値です。
次のステージ `result` . JS は、したがって、文字列、オブジェクト、またはリストを返す必要があります。

## セレクター API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | バックナンバー |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

これらの APIs は Walky であり、 `await` でなければなりません。 エラー:

```javascript
const title = css(result, ".title@text").join("");
```

正しい:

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

詳細な戻り値のAPI [アドレスとリクエスト](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` は、公共機能に適したルールの執行セッションの初期化に 1 回実行されます。

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

他の分野は直接呼ばれます:

```javascript
@js:normalizeTitle(result)
```

同意する:

- `loadJs` は、関数と必要な定数だけを定義し、初期化段階で現在のページに関連するリクエストを送信しません。
- 共有されたグローバル変数は、同一の可視ルールストリーム/セッションでのみ表示され、異なるルールはJSのグローバルオブジェクトを共有しません。
- それぞれの作業の検索、発見、詳細は管理されたセッションを持っています。仕事のカタログと仕事の身体は同じ作業の流れを共有します。
- セッションは、対応するプロセスから出発した後にリリースされ、永続的なデータベースと見なすことはできません。

## CryptoJS

2つのオプションがあります。

```json
"useCryptoJS": true
```

またはルールで`CryptoJS`を直接使用してください。 一般的な使用法:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

標準的なAES - CBC/ECB 漫画の映像の復号のため、JSの橋を渡る多数のバイトの手動伝達を推薦しません、使用して下さい [元のAESイメージの変形](06-images-and-transforms.md#aes-images)。

## 名前付きJSイメージプロセッサ

これは、通常のセレクターJSではなく、写真のための特別なバイトバイトのバイト変更契約です。`loadJs`で名前付き関数を定義します。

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

`contentItems` は関数名とパラメーターのみを返します。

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

取引終了時に確認します。 [名前 JavaScript イメージの変形](06-images-and-transforms.md#named-javascript-image-transforms)。

## セキュリティとリソースの制約

- デフォルトJS は、オーバータイムの約 5 秒を実行します。実行は、経過後に終了し、バックグラウンドで実行を継続しません。
- メモリ、スタック、ブリッジ、未完成の約束コール数に上限があります。
- システム読み込み機能はありません。
- 相対的な、絶対、`file:`、HTTP/HTTPSおよび動的外的なモジュールの輸入は禁止されています。
- 現在のPromiseのバックステージタスクからタイマーや出口に依存しないでください。

## 一般的なJSエラー

### `ReferenceError: content is not defined`

変数は、宣言されるブロックでのみ有効です。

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

通常:

- `await css(...)` 無し;
- コールは`loadJs`で定義されていない機能;
- `httpByte` で返されたバイトを `{bytes: ...}` のオブジェクトとして検討してください。

### `Unexpected token '<'`

JSソースコードは通常`<`ではなく、HTML応答は`JSON.parse`に送信されます。HTTPが状態にあるかどうか、応答が何であるか、検証された/ロードされたページがリダイレクトされているかどうかを確認してください。
