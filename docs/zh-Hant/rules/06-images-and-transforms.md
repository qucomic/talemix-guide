# 圖片請求、Base64/AES 解碼與命名 JS

`discoverCover`、`searchCover`、`chapterCover` 和漫畫 `contentItems` 使用同一套圖片資源協議。它們可以返回普通圖片 URL，也可以返回結構化圖片資源。結構化資源將“圖片地址”、“該圖片獨立請求頭”和“下載後的位元組變換”分開表達。

## 適用欄位與結果數量

| 欄位 | 結果用法 |
| --- | --- |
| `discoverCover` | 當前發現作品的第一個有效圖片資源 |
| `searchCover` | 當前搜尋作品的第一個有效圖片資源 |
| `chapterCover` | 當前章節的第一個有效圖片資源 |
| 漫畫 `contentItems` | 全部圖片資源，按規則返回順序顯示 |

四個欄位都支援以下五種形式：

1. 普通 URL 字串；
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

鏈式規則（例如 `img@src@js:...`）會對每個選擇器結果單獨執行 JavaScript，因此其中的 `result` 是單個 URL。封面欄位最終取第一個有效物件，漫畫正文保留全部物件。

## 左右組合封面

新增客戶端支援後，`discoverCover`、`searchCover`、`chapterCover` 可以返回一個
`{"compose": [左图, 右图]}` 物件。陣列固定為兩個位置，每個位置接受圖片 URL、
含獨立 `headers` / `transform` 的圖片物件，或缺圖時的 `null`。相對 URL 分別
以當前響應地址解析。普通陣列仍沿用原來的封面取值語義，漫畫正文圖片列表不變。

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

客戶端本地合成透明 PNG，左右等分、等比完整顯示並留間距。單側載入失敗時居中
顯示另一張，兩張都失敗時使用原有佔點陣圖。收藏和歷史儲存兩張圖的完整資源描述，
圖片分別複用已有快取；支援離線封面的下載流程儲存合成 PNG。該協議需要包含
組合封面實現的新客戶端，舊版本不支援。

## 處理流程

1. 圖片欄位從當前作品節點、章節節點或正文響應提取圖片 URL。
2. 將相對 URL 相對當前欄位所在的響應頁歸一化。
3. 應用使用圖片物件的 `headers` 下載原始位元組。
4. 下載明確按 **binary** 處理，不進入 UTF-8/GBK 文字解碼。
5. 執行 `transform`：無處理、原生 Base64、原生 AES 或命名 JS。
6. 將處理後位元組作為圖片解碼並顯示。

這個順序很重要。加密圖片位元組是隨機二進位制，如果在 AES 之前按 GBK 或 UTF-8 解碼，會出現 `Bad GBK encoding 0x...` 或資料損壞。

## 處理結果快取

帶 `transform` 的圖片首次顯示時需要下載原始響應並執行 Base64、AES 或命名 JS 處理。處理成功後的最終圖片位元組會進入共享記憶體快取和圖片磁碟快取，因此發現頁、搜尋頁、詳情頁、章節封面與漫畫閱讀頁可以複用同一結果，不會因為切換頁面再次下載和解碼。

快取鍵包含規則 ID、規則修改時間、`loadJs` 內容以及完整圖片資源（URL、headers、transform 和 args）。修改規則或處理函式後會自動使用新快取鍵。處理失敗的結果不會快取，點選重試仍會重新請求。應用中的“清理圖片快取”和“清理全部快取”會同時清除這類最終圖片快取。

## 普通圖片

```json
"contentItems": ".content-img@src"
```

CSS 返回多個 `src` 時，`contentItems` 的最終結果是圖片列表。

封面的普通寫法相同：

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## 圖片獨立請求頭

**推薦：結構化物件**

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

鏈式 JS 對每個 `src` 分別執行，此時 `result` 是單個 URL。

物件格式：

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

**舊版相容：`@headers` 字串字尾**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

新規則不建議再使用該字串協議，因為物件更容易驗證和擴充套件。

同一物件可直接用於封面。例如搜尋封面需要獨立 Referer：

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## 原生 Base64 解碼（推薦）

如果圖片地址返回的響應體不是圖片二進位制，而是沒有
`data:image/...;base64,` 字首的 Base64 文字，請使用原生 `base64`
變換。它在 Dart 層直接解碼，不啟動 QJS，也不會跨 JS 橋傳遞整張圖片：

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

漫畫正文使用相同寫法：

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

`base64` 變換會忽略響應文字中的空白字元，也接受完整的 Base64 data
URL。`outputMime` 可省略，此時應用會優先讀取 data URL 中的 MIME，再根據解碼後的圖片位元組識別格式。

不要再為這種資源編寫 `decodeBase64Image` 命名 JS。命名 JS 適合自定義位元組演算法，單純 Base64 解碼使用它會產生明顯的序列化和記憶體開銷。

<a name="aes-images"></a>
## 原生 AES 解密（推薦）

標準 AES-CBC/ECB 不需要 CryptoJS 和 `httpByte`。返回：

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

### AES 引數

| 引數 | 允許值 | 說明 |
| --- | --- | --- |
| `type` | `aes` | 必填 |
| `mode` | `cbc` / `ecb` | 預設 `cbc` |
| `key` | String | 必填，解碼後必須為 16、24 或 32 位元組 |
| `iv` | String | CBC 必填，解碼後必須為 16 位元組；ECB 可省略 |
| `keyEncoding` | `utf8` / `hex` / `base64` | 預設 `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | 預設跟隨 `keyEncoding` |
| `padding` | `pkcs7` / `none` | 預設 `pkcs7` |
| `outputMime` | MIME String | 推薦明確寫 `image/webp`、`image/jpeg` 或 `image/png` |

注意：

- 密文長度必須是 AES block size（16 位元組）的倍數。
- `pkcs7` 會驗證並刪除末尾 padding；key/iv 錯誤常會表現為 padding 無效或解密後不是圖片。
- 不要把密文先轉字串，也不要讓 JS 返回密文文字。

### 整段 JS 生成圖片物件列表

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
## 命名 JavaScript 圖片變換

只在原生 AES 不能表達站點演算法時使用，例如位元組亂序、按版本切塊、XOR 或多階段處理。

### 1. 在 `loadJs` 定義具名函式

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

### 2. 圖片欄位引用函式名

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

`handler` 必須是合法 JavaScript 識別符號，且必須能在 `globalThis` 上找到函式。不能把一整段 JS 原始碼寫入 `handler`。

同樣的 `transform` 物件可以由 `discoverCover`、`searchCover` 或 `chapterCover` 返回，不需要另一套封面語法。

### `context` 引數

| 欄位 | 內容 |
| --- | --- |
| `context.url` | 當前圖片絕對 URL |
| `context.bytes` | 應用已下載的原始位元組陣列 |
| `context.response.status` | HTTP 狀態碼 |
| `context.response.url` | 最終響應 URL |
| `context.response.headers` | 響應頭物件 |
| `context.response.mimeType` | 響應 MIME，可能為 `null` 或不準確 |
| `context.args` | `transform.args` 中的 JSON 引數 |

函式可返回：

- `Array<number>`，每個數必須在 0...255；
- `Uint8Array`；
- data URL，例如 `data:image/webp;base64,...`；
- `{bytes, mimeType}` 或 `{data, mimeType}`。

**推薦返回 `{bytes: Array.from(bytes), mimeType: "image/webp"}`。**

命名圖片處理器不需要呼叫 `httpByte`。網路請求、請求頭、二進位制傳輸、失敗重試和快取都由應用處理。

### 會話與持久化約定

- `handler` 必須定義在規則的 `loadJs` 中，不能只在某次搜尋或發現的臨時 JS 中定義。
- 處理所需的動態配置必須寫入 `transform.args`，不要依賴搜尋/發現階段臨時寫入的全域性變數。
- 圖片命名 JS 使用圖片專屬會話，不復用發現、搜尋、詳情或正文解析會話；頁面切換不會提前釋放正在工作的圖片會話。
- 收藏會儲存完整的 URL、headers 和 transform；舊收藏只有 URL 時仍可讀取。
- 重新建立會話後只保證 `loadJs` 中的 handler 和持久化的 `transform.args` 可用，不保證之前流程中的臨時全域性狀態仍存在。

## 錯誤寫法對照

### 在 `contentItems` 中拼“二次 JS”字串

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

應改為 `{url, transform}` 物件。

### 誤解 `httpByte` 返回值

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

這表示加密二進位制被錯誤當作文字解碼。結構化圖片 `transform` 會強制使用 binary 響應，因此請確認：

- `contentType` 是 `0` / `manga`；
- `contentItems` 真正返回了 `{url, transform}`，而不是物件的字串化結果；
- 應用已重新編譯/重啟，使用了包含 binary 請求契約的新程式碼。

## 除錯 AES 的建議順序

1. 先儲存一份伺服器返回的原始密文檔案。
2. 在桌面工具中用同一 key/iv/mode/padding 解密，確認能得到有效 PNG/JPEG/WebP。
3. 根據 key/iv 真實表示選擇 `utf8`、`hex` 或 `base64`。
4. 檢查圖片請求是否需要 Referer/User-Agent/Cookie。
5. 最後再檢查 `outputMime`。MIME 錯誤通常不會改變解密位元組，但會影響解碼和快取。

<a name="manga-image-lines"></a>
## 漫畫圖片線路與畫質

漫畫 `contentItems` 的每一項仍對應一頁。同一頁可在頂層記錄預設圖片的
`line`，並在 `lines` 中提供其他線路。沒有宣告 `line` 的預設圖片使用
`default`。普通圖片 URL 和單資源物件繼續有效。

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

備用資源各自解析 URL。省略 `headers` 或 `transform` 會沿用預設圖的對應配置。
`"headers": {}` 清除繼承的請求頭，`"transform": null` 清除繼承的圖片變換。
同一頁使用唯一的線路 ID。移動端在閱讀頁右上角「更多」提供「圖片線路」。

如果線路確實對應不同畫質，可在規則頂層配置 `mangaQualityLines`：

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

陣列使用資源的 `line` 值，順序表示每頁的請求優先順序。選中檔位的資源缺失或
全部失敗時，該頁回退到預設圖片。提供相同圖片的映象只需配置 `lines`。
離線下載使用每頁的預設資源。
