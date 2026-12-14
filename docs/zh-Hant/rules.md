# 規則手冊

[首頁](README.md) · **語言** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

規則描述 TaleMix 如何從來源查詢、解析並展示內容。本手冊說明常用欄位、測試流程和排查方法。

## 匯入和測試

開啟設定, 然後是規則管理 。 使用匯入來選擇 JSON 檔案。 您可以在匯入對話方塊中貼上 JSON 。 匯入示例捆綁, 啟用您想要的規則, 並在規則除錯中嘗試後再編輯它 。

JSON 檔案可以包含一個規則物件或一系列規則物件。給每個規則一個獨特的識別符號和一個可讀名稱。獨立測試搜尋和發現,然後按此順序檢查章節和內容。

## 規則領域和內容流動

使用穩定的識別符號、 顯示名稱、 源 URL 和 內容型別。 啟用單獨搜尋和發現。 下面的欄位名稱是字串 JSON 金鑰 。

搜尋和發現生成一個標題和一個結果地址。地址預設開啟了細節頁。章節規則將該頁變成章節連結。內容規則將章節響應變為文字、影象或可播放媒體。

如果章節請求欄位是空的,引擎可以使用選定的工作地址。如果內容請求欄位是空的,引擎可以使用選定的章節地址。對於單個可播放專案,直接內容模式可以跳過章節列表。

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## 地址和請求

地址可以是絕對的,也可以是相對源的。引擎在生成這些地址的響應中解決相對結果。用關鍵詞和頁面變數構建查詢。新增一個發現條目,確認其選擇開啟了預期的URL。

當一個端點需要一個 HTTP 方法、 信頭或一個超出簡單 URL 的機構時使用請求物件。 當一箇舊源需要時, 請將請求和響應編碼分開 。 請檢查規則除錯中的最後 URL 和狀態 。

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## 選擇者和數值

使用 CSS 來匹配 HTML 列表並提取文字或屬性 。 欄位選擇器執行於每個結果節點, 因此一個對整頁工作的選擇器可能不會在專案內產生任何效果 。 XPath 和 JSONPath 也支援合適的響應型別 。

檢查標題和結果選擇器返回同一專案的值。 文字、 連結和影象有不同的提取器。 對於 JSON 響應, 請在寫入路徑前檢查真實結構 。

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## JavaScript 處理

當請求或提取的值需要選擇者無法表達的轉換時使用 JavaScript。先測試選擇者,然後新增所需的最小的轉換。返回接收欄位所期望的型別值 。

共享的幫助者可以在會話指令碼中宣告。 保持輸入清晰, 並且不包含指令碼和示例。 欄位轉換可以接收當前提取的值 。

```text
loadJs
.title@text@js:String(result).trim()
```

## 休會和會話

下一頁欄位應該從當前響應中返回一個實際的下一個地址。當地址為空時停止。測試前兩頁和最後一頁以獲取重複的結果、重複的游標或返回第一頁的連結。

在同一規則流中保持對會話的依賴步驟。 如果結果只在重新開啟瀏覽器後才有效, 請檢查請求是否需要相同的規則會話, 以及原始碼是否需要登入 。

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## 小說、漫畫、影片和音訊

小說規則返回可讀文字。 漫畫規則返回影象 URL 或影象資源物件。 讀者保留規則返回的順序, 所以在新增 pagination 或影象轉換前檢查頁面順序 。

影片和音訊規則可以返回一個可播放的媒體URL或一個支援的資源物件。嵌入玩家和可播放的媒體檔案的網頁是不同的產出。檢查媒體請求、格式以及玩家中需要的任何標題。

一個影象資源可以指定一個 URL 和信頭。 只有在原始碼需要時, 並且客戶端支援該修改時, 才會新增一個影象轉換 。 在允許額外處理之前, 以工作化的普通影象規則開始 。

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## 站點認證

一個規則可以描述一個站點的登入方法。認證物件定義了該方法及其適用之處。終端使用者透過應用程式的規則登入流程輸入證書。

保留密碼、 會話 cookie 和共享 JSON 中的訪問令牌。 使用明確信任的 HTTPS 源頭來驗證請求, 並對照您管理的一項服務測試登入流 。

```text
auth.version
auth.entries
auth.inject
```

## 備份主機

僅在備份主機服務於同一源結構時才設定備份主機。 請單獨驗證其 URL、 選擇器和媒體響應。 請將簽名和源限制範圍保持到它們設計的終點 。

```text
backupHosts
```

## 短片建議

短劇建議使用影片規則。設定推薦條目地址並對映種子專案。專用種子可以對映預覽、插曲列表和游標;更簡單的規則可以在輸出與種子匹配時重新使用發現欄位。

```text
recommendUrl
recommendFeed
```

## 麻煩的解決

從第一個失敗階段開始。 請檢查請求 URL 和狀態, 然後驗證列表選擇器、 專案欄位和最終內容選擇器。 使用儲存的樣本響應比較一個失敗專案 。

對於空結果,請檢查伺服器是否返回了登入頁面,錯誤頁面,或者不同的響應格式. HTTP 狀態成功不能保證響應包含內容.

共享錯誤報告時, 包括應用程式版本、 內容型別、 失敗的階段, 以及最小規則或編輯的響應 。 刪除私有地址和證書 。

## 下載規則示例

這些樣板規則使用 CSS 選擇器和簡單的 HTML 定點器。 讀取每個內容型別的 JSON, 或匯入組合捆綁 。

[所有四個例子](../../rule_example/all.json) · [小說](../../rule_example/novel.json) · [漫畫](../../rule_example/manga.json) · [影片](../../rule_example/video.json) · [音訊](../../rule_example/audio.json)

倉庫內的規則預設使用本地演示服務。部署時把公開站點的根網址傳給構建指令碼，便可生成訪問已部署示例的規則檔案。
