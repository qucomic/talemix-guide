# 画像リクエストと変換

`discoverCover`、`searchCover`、`chapterCover` およびコミック `contentItems` は、写真リソースプロトコルの同じセットを使用します。 それらは通常の画像 URL に戻り、画像リソースを構造化することができます。 構造化されたリソースは、「写真のアドレス」、「画像の独立ヘッダー」および「ダウンロード後のバイト」によって個別に表示されます。

## フィールドと結果の件数

| フィールド | 結果の使用法 |
| --- | --- |
| `discoverCover` | 今回の仕事を発見する最初の効果的な写真リソース |
| `searchCover` | 作品の現在の検索の最初の有効な写真リソース |
| `chapterCover` | 現在の章の最初の有効な画像リソース |
| コミック `contentItems` | すべての写真リソースは、規則に従って注文で戻ります |

4つのフィールドは、次の5つのフォームをサポートしました。

1. ノーマル URL 文字列;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

チェーンルール(例、`img@src@js:...` )は、選択した結果JavaScriptごとに個別に実行されます。そのため、それらの1つは`result`です。それはシングルです。 URL 。 カバーフィールドは、最終的に最初の有効なオブジェクトを取り、コミックブックテキストはすべてのオブジェクトを保持します。

## 左/右カバー

追加クライアントのサポートを追加すると、`discoverCover`、`searchCover`、`chapterCover` で 1 つを返すことができます。
`{"compose": [左图, 右图]}` オブジェクト。配列は 2 つの位置に固定され、それぞれ映像 URL を受け取る、
独立を含む `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`相対的な。 URL シェアする
現在の応答アドレスでパースします。通常の配列は、値の元のカバーのセマンティックを使用し、コミックのリストは変更されません。

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

クライアントのローカル合成は透明なPNGで、左右の平等とフルおよびスペースで示される等しいです。 単一の側面のローディングが失敗したときに集中される
元のビットチャートで失敗する別のものを表示する。コレクションと歴史は両方の完全なリソースの説明を保存します。
イメージは、既存のキャッシュに別々に使用されます。オフラインカバーをサポートするプロセスのダウンロードは、PNGを合成するために保存されます。プロトコルには、
グループカバーによる新規クライアントは、旧バージョンでは対応しておりません。

## プロセス

1. フィールドは、現在のワークノード、チャプターノード、またはテキストレスポンスURLから画像を抽出します。
2. 対応するURLの応答ページを現在のフィールドにアライメントします。
3. 絵のオブジェクトを使用して元のバイトをダウンロードするための`headers`を適用します。
4. ダウンロードは、**binary**によって明示的に処理され、UTF -8/ GBKのテキストではコード化されていません。
5. 施行`transform`:未処理、ネイティブベース64、ネイティブAES、または名前付きJS。
6. ハンドラのバイトを画像としてデコードして表示します。

この順序は重要です。 暗号化されたバイトはランダムなバイナリです。 GBK または AES 前に UTF -8 でデコードした場合、`Bad GBK encoding 0x...` またはデータ損傷があります。

## プロセス結果キャッシュ

元の応答は、最初に `transform` で画像が示されているとき、Base64、AES または名前を付けた JS 処理をダウンロードする必要があります。成功した画像の最後のバイトは、共有メモリキャッシュと写真ディスクキャッシュに行きます。そのため、ページ、検索ページ、詳細ページ、チャプターカバー、コミックブックの読み込みページは、再び、コードを切り替える結果として再び使用することができます。

キャッシュキーには、ルールID、ルール変更時間、`loadJs`コンテンツ、および完全な写真リソース(URL、ヘッダ、変換およびargs)が含まれています。ルールやプロセスの変更は、自動的に新しいキャッシュキーを使用します。失敗した処理の結果はキャッシュされず、再試行のクリックは再要求されます。アプリケーション内の「クリーン・ピクチャー・キャッシュ」と「クリーン・オール・キャッシュ」は、この最終画像キャッシュを同時にクリアします。

## ノーマル

```json
"contentItems": ".content-img@src"
```

CSS `contentItems` の最終結果は `src` 以上を返すときの画像のリストです。

カバーは同じ方法であります:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## フォト独立リクエストヘッダ

** 推奨: 構造化されたオブジェクト**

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

チェーンJSは、`src`ごとに個別に実行され、その時点で`result`は単一のURLであった。

オブジェクト形式:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** 古いバージョンの互換性: `@headers` 文字列 suffix**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

新しいルールは、オブジェクトが検証と拡張が容易であるので、再び文字列の合意を推薦しません。

同じオブジェクトは、カバーに直接使用できます。例えば、カバーを検索するには、独立したレファラーが必要です。

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## ネイティブベース64デコード(推奨)

回答者が写真のアドレスから返された場合、バイナリは写真ではなく、
`data:image/...;base64,` 接頭辞 Base64 テキスト, 元の `base64` を使用してください。
変換。 Dart レベルで直接デコードし、QJS を起動せず、JS 橋を渡る全体像を渡しません。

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

漫画のテキストは同じ方法で書かれています。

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

`base64` は、応答テキストの空白文字を無視し、完全な Base64 データを受け入れる
URL . `outputMime` は、アプリケーションが URL の MIME に優先して、デコードされた写真バイト認識フォーマットによって続くと、省略することができます。

このリソースの`decodeBase64Image`名を再度記述しないでください。 JSという名前は、Base64のデコードだけでは明らかなシリアライズとメモリコストが生成されるカスタムバイトアルゴリズムに適しています。

<a name="aes-images"></a>
## 元の AES 復号化(推奨)

標準的なAES - CBC/ECB は CryptoJS および `httpByte` を必要としません。 リターン:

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

### AES 変数

| パラメーター | 値を許可する | アノテーション |
| --- | --- | --- |
| `type` | `aes` | 記入する |
| `mode` | `cbc` / `ecb` | デフォルト `cbc` |
| `key` | ストリング | 満たすためには、解読は16、24、32バイトでなければなりません |
| `iv` | ストリング | CBC は 16 バイトに満たされ、解読しなければなりません; ECB は省略することができます |
| `keyEncoding` | `utf8` / `hex` / `base64` | デフォルト `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | デフォルトのフォロー `keyEncoding` |
| `padding` | `pkcs7` / `none` | デフォルト `pkcs7` |
| `outputMime` | MIME ストリング | `image/webp`、`image/jpeg`または`image/png`を記述するexplicitのために推薦して下さい |

注意:

- テキストの長さは、AESブロックサイズ(16バイト)の複数のものでなければなりません。
- `pkcs7` は pedding の終端を検証し、削除します。 pedding が無効であるか、または非分類され、画像では表示されません。
- 最初に秘密の文字列をオンにしないでください。JSはテキストをバックさせないでください。

### 写真オブジェクトのJS生成リスト全体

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
## 名前 JavaScript イメージの変形

ネイティブAESがバイト、バージョンのスライス、XOR、または複数のステージなど、サイトアルゴリズムを表現するのに使用できない場合にのみ使用します。

### 1. `loadJs` で名関数を定義する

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

### 2. 映像分野参照機能の名前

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

`handler` は有効な JavaScript の識別子であり、`globalThis` に機能が見つからなければなりません。JS のソースコード全体は `handler` に記述できません。

同じ `transform` オブジェクトは、`discoverCover`、`searchCover` または `chapterCover` で返すことができます。別のカバー構文を必要としません。

### `context` 変数

| フィールド | コンテンツ |
| --- | --- |
| `context.url` | 現在の写真は絶対URLです |
| `context.bytes` | ダウンロード元のバイトを適用する |
| `context.response.status` | HTTP ステータスコード |
| `context.response.url` | 最終的な応答 URL |
| `context.response.headers` | 応答ヘッダーオブジェクト |
| `context.response.mimeType` | 応答 MIME、おそらく `null` または正確ではない |
| `context.args` | JSON の引数 `transform.args` |

関数のリターン:

- `Array<number>`、各番号は0.255でなければなりません;
- `Uint8Array`；
- データ URL、例えば `data:image/webp;base64,...`;
- `{bytes, mimeType}` か `{data, mimeType}` 。

** 戻り値 `{bytes: Array.from(bytes), mimeType: "image/webp"}` .**

名前 イメージプロセッサは `httpByte` を呼び出す必要はありません。 ネットワークリクエスト、リクエストヘッダー、バイナリ転送、失敗した再試行とキャッシュはアプリケーションによって処理されます。

### セッションと耐久性の合意

- `handler` は、一時的な JS の検索や発見だけでなく、規則 `loadJs` で定義する必要があります。
- 処理に必要な動的な構成は、検索/ディスカバリステージで一時的に書かれているグローバル変数に依存するのではなく、`transform.args`に記述する必要があります。
- 写真名 JS は、発見、検索、詳細、またはテキストの解像度セッションを繰り返さない写真排他的なセッションを使用しています。ページスイッチは、事前に作業写真セッションを解放しません。
- このコレクションは、URL、ヘッド、トランスを完全に保存します。 古いコレクションは、URL 時にのみ読みやすくなります。
- セッションを再作成し、`loadJs` のハンドラと耐久性のある `transform.args` のみが使用可能であり、以前のプロセスの一時的なグローバル状態が保証されていないことを保証します。

## エラークロスワード

### `contentItems` の "Second JS" 文字列をスペルアップ

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

`{url, transform}` オブジェクトを読み込む必要があります。

### 誤解 `httpByte` 戻り値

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

これは、暗号化されたバイナリがテキストとして誤ってデコードされることを意味します。 構造化された画像 `transform` バイナリの応答は必須です、従って確認して下さい:

- `contentType` は `0`/`manga` です;
- `contentItems` は、オブジェクトの文字列の代わりに `{url, transform}` を実際に返します。
- バイナリリクエストを含む新しいコードを使用して、再コンパイル/再起動を適用します。

## AESの推奨事項の注文をデバッグする

1. サーバが最初に返した元の秘密ファイルを保存します。
2. デスクトップ ツールで同じキー/ iv/mode/padding で復号化して、有効な PNG/JPEG/WebP であることを確認します。
3. `utf8`、キー/iv の実表現に従って `hex` か `base64`。
4. フォトリクエストがReferer/User-Agent/Cookieを必要とするかどうかを確認してください。
5. 最後に `outputMime` を確認してください。 MIME エラーは通常、復号化バイトを変更しませんが、デコーダメントとキャッシュに影響を与えます。

<a name="manga-image-lines"></a>
## コミックフォトラインと図面

各コミックの `contentItems` はまだ 1 ページに対応しています。同じページは、ページの上部にあるデフォルト画像を記録できます。
`line` および `lines` の他のラインを提供して下さい。 `line` のために宣言されるデフォルトの映像は使用しません
`default` . 通常の画像 URL と単一のリソースオブジェクトは有効です。.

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

バックアップリソースは、URL によって個別に分析されます。 デフォルトの `headers` または `transform` は、デフォルトマップの対応する構成に従います。
`"headers": {}` 継承要求の頭をクリアし、`"transform": null` 継承のイメージをクリアします。
同じページでは、シングルラインIDを使用します。モバイル側は、読みページの右上隅にある「more」を提供します。

線が異なる図面に対応している場合は、ルールの一番上に`mangaQualityLines`を設定できます。

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

配列は、要求の1ページあたりの優先順位の順に、リソースの`line`値を使用します。 選択したスロットのリソースが欠落しているか、または
すべての失敗時、ページはデフォルト画像に戻ります。同じ画像のミラーを提供するには、設定`lines`のみが必要です。
オフラインのダウンロードでは、ページごとのデフォルトリソースを使用します。
