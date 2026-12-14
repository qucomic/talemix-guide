# 規則手冊總覽

[首頁](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

規則是一個 JSON 物件。它不儲存內容，而是儲存獲取內容的方法：地址、請求方式、列表節點、欄位選擇器、分頁連結和必要的 JavaScript。

## 從頁面到內容的四個階段

| 階段 | 地址欄位 | 列表欄位 | 關鍵輸出 |
| --- | --- | --- | --- |
| 搜尋 | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| 發現 | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| 短劇推薦 | `recommendUrl` | `recommendFeed.list` 或 `discoverList` | 作品、劇集與播放源 |
| 目錄 | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| 正文 | `contentUrl` | 無單獨列表欄位 | `contentItems` |

前一階段的結果會成為後一階段的輸入：

- 搜尋/發現的 `*Result` 通常是作品詳情地址。設定 `itemOpenMode: "directContent"` 時，也可以是章節地址或媒體直鏈。
- 目錄階段可在 `chapterUrl` 中使用該地址；`chapterUrl` 留空則直接請求它。
- `chapterResult` 是每個章節節點解析出的章節結果，可以是地址、ID 或供 `contentUrl` 使用的結構化字串。
- `chapterPayload` 可從當前章節節點提取已經隨目錄響應返回的正文原始資料。
- `chapterPayload` 有有效結果時不傳送正文請求，`contentItems` 直接解析該結果；否則正文階段使用 `contentUrl`，其留空時請求 `chapterResult`。

## 三類規則表示式

### 1. 地址規則

用在 `searchUrl`、`chapterUrl`、`contentUrl` 等欄位，返回 URL、請求物件或跳過請求。

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

詳見 [地址與請求規則](02-address-and-request.md)。

### 2. 取元素規則

用在 `searchList`、`discoverList`、`chapterList` 等列表欄位，返回元素或 JSON 節點列表。

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. 取值規則

用在 `searchName`、`chapterResult`、`contentItems` 等欄位，返回文字、屬性、HTML、URL、列表或結構化物件。

```text
.title@text
a@href
#content@html
$.data.name
```

詳見 [選擇器與取值](03-selectors-and-values.md)。

## 選擇器是相對誰執行的

- `searchList` / `discoverList` / `chapterList` 相對整個響應執行。
- `searchName`、`searchAuthor`、`searchResult` 等相對當前 `searchList` 元素執行。
- `discover*` 欄位相對當前 `discoverList` 元素執行。
- `chapterName`、`chapterResult`、`chapterPayload`、`chapterLock` 相對當前 `chapterList` 元素執行；`chapterResult` 與 `chapterPayload` 至少填寫一個。
- `contentItems` 相對正文請求響應執行；存在 `chapterPayload` 時則相對其結果執行。
- 選擇器後鏈式的 `@js:` 相對前一階段返回的每個值分別執行。

## 學習路線

- 剛開始寫規則：[欄位字典](01-fields.md) → [選擇器](03-selectors-and-values.md) → [完整示例](07-examples.md)。
- 對接歌曲、播客或有聲書：[音訊播放資源](01-fields.md#audio-playback)。
- 對接短影片、預覽或完整劇集：[短劇推薦規則](11-short-drama-recommendations.md)。
- 需要 POST、請求頭或 GBK：[地址與請求](02-address-and-request.md)。
- 需要計算、解密或 API 組裝：[JavaScript 規則](04-javascript.md)。
- 搜尋/目錄/正文有下一頁：[分頁與會話](05-pagination-and-session.md)。
- 漫畫圖片需要 Referer 或 AES 解密：[圖片與變換](06-images-and-transforms.md)。
- 同一頁漫畫有多個圖床或不同畫質：[漫畫圖片線路與畫質](06-images-and-transforms.md#manga-image-lines)。
- 已經出錯：[常見錯誤與排查](08-troubleshooting.md)。

## 推薦寫法與相容寫法

文件使用兩種標記：

- **推薦**：當前型別化規則引擎的清晰寫法，例如結構化請求物件、結構化圖片物件。
- **舊版相容**：為匯入 ESO/Ikan 舊規則保留的寫法，例如 `@headers{...}` 圖片字尾、`searchKey`、`searchPage`。新規則可以使用，但不建議繼續擴充套件這類字串協議。


## 登入與訪問要求

需要登入的來源請閱讀 [統一認證配置](09-authentication.md)。新規則使用 `auth`；驗證碼網站可用 `webview` + `cookieMode: "all"`，透過 `requiredFor` 宣告哪些操作需要登入。實際憑據在客戶端獨立儲存，章節 `chapterLock` 保持原語義。


備用域名配置參見 [backupHosts：併發選址與認證限制](10-backup-hosts.md)。
