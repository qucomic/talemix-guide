# JavaScript 規則

JavaScript 用於選擇器無法表達的計算、動態地址、簽名、資料整形和自定義位元組變換。當前移動端使用 QuickJS 執行規則指令碼。

## 基本寫法

```javascript
@js:
(() => {
  return result.trim();
})()
```

非同步程式碼：

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

JS 規則可返回：

- `string` / `number` / `boolean`
- `null`
- JSON 物件
- 陣列（包含上述值）
- Promise，包括 `async` IIFE 的結果

地址欄位（包括 `recommendUrl` 和 `recommendFeed.nextRequest` 的地址 JS）只接受 URL 字串、請求物件或 `null`。發現 `discoverUrl` 的 JS 可以返回字串、列表或請求物件。漫畫 `contentItems` 按頁返回圖片 URL 或結構化圖片物件。同一頁的備用圖床放在該頁物件的 `lines` 陣列中，完整寫法見[漫畫圖片線路與畫質](06-images-and-transforms.md#manga-image-lines)。影片 `contentItems` 可以返回 URL 或[影片資源物件及其陣列](01-fields.md#video-resources)。

## 保留全域性變數

每次執行前，應用會更新以下變數：

| 變數 | 含義 |
| --- | --- |
| `result` | 當前輸入。地址規則中通常是上游結果；取值規則中是當前響應或當前鏈式值。 |
| `lastResult` | 上游階段的結果。例如正文解析時可用於保留章節入口。 |
| `baseUrl` | 當前頁完整地址。 |
| `host` | 規則的 `host`。 |
| `page` | 當前頁碼，從 1 開始。 |
| `pageSize` | 當前頁大小上下文。 |
| `cookie` | 規則 Cookie 上下文。 |
| `keyword` | 搜尋詞；非搜尋階段通常是空字串。 |

注意：

- JS 中寫 `keyword`、`page`、`result`，不寫 `$keyword`、`$page`、`$result`。
- 不要自行覆蓋這些保留名稱作為持久全域性狀態，它們會在下次執行前重新整理。
- `result` 的型別取決於執行位置，可能是字串、JSON、陣列或位元組陣列。需要時先用 `Array.isArray(result)` 或 `typeof result` 判斷。

## 鏈式 JS 與獨立 JS

### 鏈式 JS：逐值執行

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS 先得到圖片 URL 列表，JS 對每個 URL 執行一次，每次 `result` 是單個字串。

### 獨立 JS：自行獲取列表

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

此時 JS 只執行一次，`result` 是當前整個頁面響應。

### JS 後繼續解析

舊版規則允許在 JS 後繼續追加 JSONPath、CSS 或 XPath，新版同樣保留這種多階段執行：

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

這裡不是把 `@json:` 當作 JavaScript。引擎會先執行前面的 JS，再把其返回值作為
下一階段的 `result`。因此 JS 必須返回後續分析器能夠讀取的字串、物件或列表。

## 選擇器 API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | 返回 |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

這些 API 是非同步的，必須 `await`。錯誤寫法：

```javascript
const title = css(result, ".title@text").join("");
```

正確寫法：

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

API 詳細返回值見 [地址與請求](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` 在一個規則執行會話初始化時執行一次，適合放公共函式：

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

其他欄位直接呼叫：

```javascript
@js:normalizeTitle(result)
```

約定：

- `loadJs` 中只定義函式和必要常量，不要在初始化階段傳送與當前頁相關的請求。
- 共享全域性變數只在同一顯式規則流/會話內可見，不同規則不共享 JS 全域性物件。
- 搜尋、發現和作品詳情流各自擁有受管理的會話；作品的目錄與正文會顯式共享同一作品流會話。
- 會話離開對應流程後會釋放，不能當作永久資料庫。

## CryptoJS

兩種方式可啟用：

```json
"useCryptoJS": true
```

或在規則中直接使用 `CryptoJS`。常見用法：

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

對漫畫圖片的標準 AES-CBC/ECB 解密，不建議在 JS 裡手動跨橋傳遞大量位元組，請使用 [原生 AES 圖片變換](06-images-and-transforms.md#aes-images)。

## 命名 JS 圖片處理器

這是專門的圖片位元組變換約定，不是普通選擇器 JS。在 `loadJs` 中定義具名函式：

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

`contentItems` 只返回函式名和引數：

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

完整約定見 [命名 JavaScript 圖片變換](06-images-and-transforms.md#named-javascript-image-transforms)。

## 安全和資源限制

- 預設 JS 執行超時約 5 秒。超時後該執行時會被終止，不繼續在後臺執行。
- 記憶體、棧、橋呼叫次數和未完成 Promise 數量都有上限。
- 不提供檔案系統讀取能力。
- 禁止相對路徑、絕對路徑、`file:`、HTTP/HTTPS 和動態外部模組匯入。
- 不要依賴計時器或脫離當前 Promise 的後臺任務。

## 常見 JS 錯誤

### `ReferenceError: content is not defined`

變數只在宣告它的塊內有效：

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

通常是：

- 沒有 `await css(...)`；
- 呼叫了未在 `loadJs` 定義的函式；
- 把 `httpByte` 返回的位元組陣列當成 `{bytes: ...}` 物件。

### `Unexpected token '<'`

通常不是 JS 原始碼有 `<`，而是把 HTML 響應傳給了 `JSON.parse`。先檢查 HTTP 狀態、響應內容和是否被驗證/登入頁重定向。
