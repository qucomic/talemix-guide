# 完整規則示例

下面示例是結構完整、可匯入的 JSON 模板。`example.com` 是佔位域名，選擇器也是演示結構，必須根據目標站點修改才能獲取真實內容。

## 示例一：最小小說規則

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

說明：

- `chapterUrl` 留空，目錄直接請求 `searchResult` / `discoverResult` 得到的詳情頁。
- `contentUrl` 留空，正文直接請求 `chapterResult`。
- `searchNextUrl` / `discoverNextUrl` 從當前響應提取真實下一頁連結。

## 示例二：POST + GBK + JavaScript 小說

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

關鍵點：

- JS 地址物件同時區分 `requestEncoding` 和 `responseEncoding`。
- `loadJs` 函式在會話初始化時注入，其他 JS 可直接呼叫。
- `a@text@js:cleanTitle(result)` 是鏈式 JS，對每個標題分別清理。
- `contentNextUrl` 的 `result` 是當前正文分頁 HTML。

## 示例三：普通漫畫與圖片請求頭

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

`searchCover`、`discoverCover`、`chapterCover` 和 `contentItems` 使用同一個 `{url, headers}` 格式。封面取第一個有效資源；`contentItems` 先取所有 `data-src`，然後對每個 URL 返回獨立圖片物件。

## 示例四：原生 AES-CBC 漫畫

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

這種寫法中：

- 應用自己下載圖片密文；
- 響應強制按二進位制處理；
- 應用原生執行 AES-CBC/PKCS7；
- JS 不傳輸大量密文，也不需要 `CryptoJS`。
- 同一 AES 物件既可用於封面，也可用於漫畫正文圖片。

## 示例五：命名 JS 位元組變換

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

這是示意演算法。真實規則應將 `decodeImage` 替換為站點實際的純位元組變換。

命名 JS 封面也直接引用同一 handler，例如：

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

`decodeImage` 必須定義在 `loadJs` 中。收藏恢復時會重新執行 `loadJs`，但不會恢復搜尋階段臨時建立的全域性變數，所以必要引數必須放在 `args`。

## 示例六：發現瀑布流

`discoverUrl` 欄位的內容：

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

在 JSON 中使用時，需要將換行和雙引號正確轉義；在應用的多行規則編輯器中可直接貼上上述內容。

## 從簡單到複雜的編寫順序

1. 先只寫 `host + searchUrl + searchList + searchName + searchResult`，確認列表成功。
2. 加上封面、作者、狀態和簡介。
3. 寫目錄三件套 `chapterList + chapterName + chapterResult`。
4. 寫 `contentItems`，先保證單頁正文成功。
5. 最後加分頁、POST、GBK、JS、WebView 或圖片變換。

這樣每次只引入一個新變數，出錯時更容易判斷是請求、列表還是欄位規則的問題。
