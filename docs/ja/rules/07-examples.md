# ルールの完全な例

以下は、完全に構造化されたインポート可能なJSONテンプレートの例です。 `example.com`はドメイン名であり、セレクターはターゲットサイトから実際のコンテンツをキャプチャするために変更する必要があるプレゼンテーション構造です。

## 例I: 最小新規ルール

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

注意:

- `chapterUrl` 空白のまま, ディレクトリは、利用可能なページの詳細を要求します `searchResult` / `discoverResult` .
- `contentUrl` は空白のままで、`chapterResult` は直接テキストで要求しました。
- `searchNextUrl` / `discoverNextUrl` は、現在の応答から実際の次のページリンクを取ります。

## 例II:POST + GBK + JavaScript ノベル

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

重要なポイント:

- JS アドレスオブジェクトは、同時に `responseEncoding` から `requestEncoding` を区別します。
- セッションが開始されると、`loadJs` 関数が注入されます。他の JSs は直接呼び出すことができます。
- `a@text@js:cleanTitle(result)` は、各タイトルを別々に清掃するチェーン JS です。
- `contentNextUrl` の `result` は HTML の現在のテキストの壊れ目です。

## 例3:一般的なコミックとフォトヘッダ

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

`searchCover`、`discoverCover`、`chapterCover` および `contentItems` は同じ `{url, headers}` フォーマットを使用します。 カバーは最初の活動的な資源を取ります; `contentItems` は最初に `data-src` をすべて取り、それから独立した映像の目的にそれぞれ URL を戻します。

## 例4: ネイティブAES - CBC 漫画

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

この方法で:

- あなた自身の写真のダウンロードを適用します。
- 必須のバイナリ処理に対応する。
- 元の実行の適用 AES - CBC/PKCS7;
- JS は大量の秘密のテキストを送信せず、`CryptoJS` を実行しません。
- 同じAESオブジェクトは、カバーと漫画本体の両方で使用できます。

## 例5:JSバイトのネーミング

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

これはメタファーです。 実際のルールは... `decodeImage` 実際のバイト変換でサイトを置換します。

名前 JS カバーはまた同じハンドラに直接参照します、例えば:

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

`decodeImage` は `loadJs` で定義する必要があります。コレクションが復元されると、 `loadJs` は再実行されますが、検索フェーズ中に一時的に作成されるグローバル変数は復元されませんので、必要なパラメータは `args` に配置する必要があります。

## 例VI:滝の流れの発見

`discoverUrl` フィールドコンテンツ:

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

JSON で使用される場合、ラインブレイクと二重引用符は正しく割り当てられる必要があります; 上記は、該当するマルチラインルールエディタで直接貼り付けることができます。

## 複雑な書き込み注文へのシンプルさ

1. `host + searchUrl + searchList + searchName + searchResult` だけ書いて下さい、リストが巧妙であることを確認して下さい。
2. カバー、著者、ステータス、プロフィールを追加します。
3. `chapterList + chapterName + chapterResult` の 3 組を書きます。
4. 単一ページの体の成功を保証するために`contentItems`を書きなさい。
5. 最後のページ、POST、GBK、JS、WebView、または画像の変更を追加します。

これは、リクエスト、リスト、フィールドルールが、新しい変数が導入されるたびにエラーの質問かどうかを判断するのは簡単です。
