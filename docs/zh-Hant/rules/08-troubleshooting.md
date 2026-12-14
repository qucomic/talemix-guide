# 常見錯誤與排查

規則的錯誤應按執行階段排查，而不是一看到“載入失敗”就反覆改選擇器。一條資料鏈通常是：

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## 先做的五項檢查

1. `host` 是否是純 URL，而不是 Markdown 連結。
2. 地址請求最終是否到了預期頁面，有沒有被重定向到登入、驗證或 404 頁。
3. `*List` 是否能找到節點。
4. 在單個節點內，`*Name` 和 `*Result` 是否都非空。引擎會丟棄名稱或 URL 為空的項。
5. 相對 URL 是否應當相對當前頁，而不是簡單字串拼接 `host`。

## 發現分類顯示 JS 原始碼或 `${theme.name}`

原因通常是 `discoverUrl` 沒有先進入 JS 執行，或者規則並非真正以 `@js:` 開頭。

檢查：

- `@js:` 前是否只有空白；
- 是否誤寫成 `@js` / `@JS ` / 全形冒號；
- JS 最終是否返回 `频道::分类::URL` 字串或列表；
- 字串內是否誤使用並未定義的 `theme`。

當前分類順序是：`@@DiscoverRule:` → 開頭 `@js:` → legacy `::`。

## `FormatException: Unexpected character ... (async() => {`

這意味著 JavaScript 原始碼被送進了 JSON 解析器，而不是 JS 執行時。

常見原因：

- 欄位不支援 JS，卻直接放了 JS 原始碼；
- 應該寫 `@js:` 卻遺漏了字首；
- 呼叫方把 JS 返回的物件又字串化/二次解析了。

## `Converting object to an encodable object failed: Instance of 'Element'`

表示 HTML `Element` 物件被直接送入 JSON 邊界。跨 JS 邊界應傳字串、陣列或 JSON 物件，不傳 Dart/HTML DOM 物件。

優先使用：

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

或在 JS 之前用 `@text` / `@html` / `@outerHtml` / `@href` 把節點變成字串。

## `ReferenceError: 'xxx' is not defined`

先檢查 JS 作用域：

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

將變數宣告移到 `if` 外。如果是函式不存在，檢查 `loadJs` 是否成功初始化，函式名大小寫是否一致。

## `TypeError: not a function`

常見原因：

- 忘記 `await css(...)`，對 Promise 呼叫 `.join()` / `.map()`；
- 呼叫未定義的 `loadJs` 函式；
- 把 `httpByte` 返回的陣列當作 `{bytes}` 物件；
- 鏈式 JS 中 `result` 是單字串，卻對它呼叫了只適用陣列的業務函式。

## `SyntaxError: unexpected token '<'`

常見於：

```javascript
JSON.parse(result)
```

但 `result` 實際是 `<!DOCTYPE html>` 開頭的錯誤頁/登入頁。檢查請求 URL、HTTP 狀態、Cookie、Referer、User-Agent 和 `fetchMode`。

## HTTP 404 地址裡出現 `%40js%3A...`

這表示一整段 `@js:` 被當成 URL 字串並進行了 URL 編碼。

檢查：

- JS 是否寫在地址欄位（如 `contentNextUrl`）而不是普通屬性欄位；
- 是否真正以 `@js:` 開頭；
- 當前應用是否使用已支援該地址 JS 的新規則引擎版本。

## 列表匹配不到，但舊版可以

例如：

```text
.newbook_list&&.articlegeneral
```

當前支援 `&&` 並集。仍無結果時：

1. 檢查當前響應是否真的包含這兩類節點。
2. 檢查是否拿到桌面版頁面而規則是移動版選擇器，或反之。
3. 檢查 User-Agent、Cookie 和重定向後的最終 URL。
4. 分別單獨測試 `.newbook_list` 和 `.articlegeneral`。

## 有列表節點，但頁面仍說沒有內容

作品列表項需要 `name` 和 `result` 同時有效；章節項需要 `chapterName`，並且 `chapterResult` 或 `chapterPayload` 至少有一個有效。

單獨測試：

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

目錄同理。

## `chapterUrl` 留空後沒有章節

`chapterUrl` 留空會正常繼承作品詳情地址。沒有章節通常不是因為留空，而是：

- `searchResult` / `discoverResult` 指向的不是目錄頁；
- `chapterList` 是錯誤頁面結構；
- 章節在非同步 API 或另一個 URL，這時需要填 `chapterUrl`；
- 頁面需要 WebView 渲染或登入會話。

## 目錄分頁一直載入

目錄只要 `chapterNextUrl` 返回新且未訪問的 URL 就會繼續。如果使用純 `$page` 模板，而伺服器對超大頁碼仍返回重複頁，URL 一直不同，引擎不能從 URL 判斷已結束。

推薦從頁面中取真實下一頁連結：

```json
"chapterNextUrl": ".next@href"
```

最後一頁沒有 `.next` 時自然停止。

## `paginationCycle`

表示下一頁請求的 method + URL + body 與已請求頁完全相同。檢查 `$page` 是否真正參與 URL/body 計算，或下一頁選擇器是否錯取了當前頁連結。

## 請求超時，返回詳情頁再點卻成功

超時是請求失敗，不是規則語法錯誤。跨章翻頁和詳情頁點選必須使用同一規則會話和可重試的章節內容提供者。

規則作者仍應檢查：

- 站點是否有限速；
- Referer/Cookie/User-Agent 是否在跨章請求中保留；
- JS 是否有超過 5 秒的等待或無限迴圈。

## 中文亂碼

亂碼發生在響應解碼階段，與 CSS/XPath 無關。

處理順序：

1. 檢查 HTTP `Content-Type` charset。
2. 檢查 HTML `<meta charset="gbk">` 或 XML encoding。
3. 在結構化請求中明確寫 `responseEncoding: "gbk"`。
4. 如果搜尋詞也要 GBK，再寫 `requestEncoding: "gbk"`。

不要只寫 legacy `encoding: "gbk"` 就假設響應一定按 GBK 解碼；它是請求編碼別名。

## 圖片顯示“載入失敗”

分三層檢查：

1. URL 提取：`contentItems` 是否返回正確 URL 或 `{url,...}`。
2. 圖片請求：是否需要 Referer、User-Agent、Cookie，HTTP 狀態是否成功。
3. 處理/解碼：普通圖片位元組是否真正是圖片；AES key/iv/mode/padding 是否正確；命名 JS 是否返回有效位元組和 MIME。

### `Bad GBK encoding 0x...`

這不是 AES 語法錯誤，而是密文在解密前進入了文字解碼。使用結構化 `{url, transform}` 後，圖片解析器會要求 binary 響應。完整排查見 [圖片請求與變換](06-images-and-transforms.md)。

### AES 後仍無法顯示

- key 是 UTF-8 文字還是 hex/base64？
- key 解碼後是否為 16/24/32 位元組？
- CBC IV 是否為 16 位元組？
- 站點是 PKCS7 還是無 padding？
- 密文是否包含自定義頭部/字首，需要先刪除？如需要自定義前處理，改用命名 JS。

## WebView 報不支援 POST/body

這是明確約束，不是網路問題。`fetchMode: webview` 只支援 GET 導航。如果某個搜尋必須 POST，需要：

- 將整條規則改為 `fetchMode: http`，並透過 HTTP Cookie/請求頭滿足站點；或
- 使用站點提供的 GET 搜尋入口。

不要使用 `@webview:` 企圖切換單個地址，該字首不支援。

## 如何判斷是規則問題還是站點問題

- 相同 URL 在當前 User-Agent/Cookie 下也無法訪問：先解決網站/網路/驗證。
- 請求成功且響應內有目標內容，但 `*List` 為空：選擇器問題。
- `*List` 有元素，但所有項被丟棄：`*Name` 或 `*Result` 問題。
- 地址中出現整段 JS 或 `%40js`：地址評估階段問題。
- JS stack trace 指向 `analyzer.js`：檢視 JS 行號、作用域、Promise 和返回型別。
- 圖片 URL 可訪問但圖片解碼失敗：檢查它是否是加密密文、HTML 防盜鏈響應或 MIME 錯誤。
