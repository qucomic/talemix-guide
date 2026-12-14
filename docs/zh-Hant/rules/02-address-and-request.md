# 地址與請求規則

地址規則用在 `searchUrl`、`searchNextUrl`、`recommendUrl`、`discoverNextUrl`、`chapterUrl`、`contentUrl` 和部分分頁場景。它的任務不只是返回一個 URL，還可以描述 method、headers、body 和編碼。

## 普通 URL 模板

最簡單的地址就是字串：

```text
/search?q=$keyword&page=$page
```

支援的模板變數：

| 推薦寫法 | 相容寫法 | 含義 |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | 搜尋詞 |
| `$page` | `${page}`、`{{page}}`、`searchPage` | 當前頁碼，從 1 開始 |
| `$pageSize` | `${pageSize}` | 頁大小上下文，當前規則流通常為 20 |
| `$result` | `${result}` | 上游結果，例如詳情地址或章節地址 |
| `$lastResult` | `${lastResult}` | 地址模板中與上游結果對應 |
| `$host` | `${host}`、`{{host}}` | 規則 `host` |
| `$baseUrl` | `${baseUrl}` | 當前頁地址 |

模板只替換一次。如果 `keyword` 本身是字串 `$page`，它不會再被當作頁碼變數繼續替換。

### 相對 URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` 相對當前域名解析。
- `../page/2.html` 相對當前頁目錄解析。
- `//cdn...` 是協議相對地址，圖片資源會按 HTTPS 歸一化；頁面地址建議直接寫完整 `https://`。

## 結構化請求物件

**推薦**在需要 POST、請求頭或編碼時返回物件：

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

| 屬性 | 型別 | 說明 |
| --- | --- | --- |
| `url` | String | 必填。可以是相對 URL。 |
| `method` | String | 預設 `GET`，會轉為大寫。 |
| `headers` | Object | 鍵值將轉為字串，header 名按不區分大小寫處理。 |
| `body` | String/Object/List/JSON 標量 | 請求體。字串按文字傳送，其他值作為 JSON 資料儲存。 |
| `requestEncoding` | String | URL/請求體編碼，支援 UTF-8 和 GBK 系列。 |
| `encoding` | String | **舊版相容**：`requestEncoding` 的別名，不等於響應解碼。 |
| `responseEncoding` | String | 強制響應文字解碼，如 `gbk`。 |
| `skip` | bool | `true` 表示顯式跳過當前請求。 |

JavaScript 返回的 URL 字串或物件不會再執行 `$page` / `${keyword}` 模板替換。在 JS 裡應當直接用模板字串計算：

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## 靜態 JSON 請求物件

不用 JavaScript 也可以在地址欄位中寫 JSON 字串：

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

靜態 JSON 中的字串會遞迴執行 legacy 模板替換；JS 返回物件不會。

## 跳過請求

以下返回值會建立“跳過請求”：

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

空規則 `""` 與返回 `null` 的含義不完全相同：欄位留空通常表示使用流程預設地址；顯式 `null` 表示不傳送請求。

## GBK 請求與響應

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

- `requestEncoding: "gbk"` 用於中文 URL 引數和請求體編碼。
- GBK 下的物件 body 會按 `application/x-www-form-urlencoded; charset=gbk` 傳送。
- `responseEncoding: "gbk"` 用於響應解碼。不填時應用會依次參考 HTTP charset、HTML/XML charset 宣告、UTF-8 有效性，最後嘗試 GBK。
- **舊版 `encoding: "gbk"` 只對映為請求編碼**。如果響應也必須 GBK，請明確寫 `responseEncoding`。

<a name="webview-mode"></a>
## WebView 模式

規則頂層寫：

```json
"fetchMode": "webview"
```

此模式使用可視瀏覽器會話載入頁面，返回渲染後 HTML，適合需要 JavaScript 渲染、登入 Cookie 或站點驗證的 GET 頁面。

約束：

- 只支援 GET 導航。
- 不支援帶 body 的請求。
- 不會在 WebView 無法表達 POST 時偷偷回退到 HTTP，因為那會丟失已驗證的瀏覽器會話。
- 不要寫 `@webview:`。當前地址評估器明確拒絕 `@webview:`、`@web:`、`@http:` 和 `@hetu:` 字首。

## Cookie 與登入會話

- HTTP 響應中的 `Set-Cookie` 會進入規則會話。
- Cookie 按規則、域名、路徑和 Secure 約束隔離，不會傳送到無關域名。
- WebView 會話保留瀏覽器 Cookie 和驗證狀態。
- JS 中的 `http.*` 也經過同一受控請求層，不是獨立的無狀態網路庫。

<a name="javascript-requests"></a>
## JS 中發請求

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

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` 返回響應文字。
- `http.request(options)` 返回 `{status, url, headers, body, bytes}`。
- `httpByte(url, headers)` 返回位元組陣列。普通規則儘量不用它自行處理圖片，圖片解密應使用 [結構化圖片變換](06-images-and-transforms.md)。

## 常見錯誤

- `url` 沒加引號：`var url = https://...` 不是合法 JS，應寫 `var url = "https://..."`。
- 把 Markdown 連結當 URL：`[https://a.com](https://a.com)` 不是合法 `host`，必須只保留 `https://a.com`。
- 在 JS 裡寫 `$keyword`：JS 變數是 `keyword`，`$keyword` 只屬於普通地址模板。
- 把地址規則的 `@js:` 原始碼當 URL：這通常說明該欄位沒有進入地址評估流程，或誤把頁內選擇器寫到地址欄位。
