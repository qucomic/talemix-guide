# 規則欄位字典

本頁按執行階段列出當前 `Rule` 模型的欄位。空字串通常表示不啟用該能力或使用上游預設值。

## 基本欄位

| 欄位 | 型別 | 作用 |
| --- | --- | --- |
| `id` | String | 規則唯一標識，必填。同 ID 匯入時可能覆蓋現有規則。 |
| `name` | String | 規則顯示名稱，必填。 |
| `author` | String | 規則作者。 |
| `host` | String | 站點根地址，也是相對 URL 的基礎之一。建議寫完整 `https://...`。 |
| `backupHosts` | 同站映象來源陣列，最多 8 個。支援併發探測、快取、故障重選和手動固定；不會自動共享登入態。詳見 [備用域名](10-backup-hosts.md)。 |
| `icon` | String | 規則圖示 URL，可以是相對地址。 |
| `group` | String | 規則分組。 |
| `contentType` | int/String | 內容型別，見下表。 |
| `enabled` | bool | 規則是否啟用，預設 `true`。 |
| `createTime` | int | 建立時間後設資料。 |
| `modifiedTime` | int | 修改時間後設資料。 |
| `sort` | int | 首次匯入時的預設順序，沿用舊版語義：數值越大越靠前。匯入後順序由使用者在規則管理頁置頂或拖動調整，重複匯入和訂閱更新不會覆蓋本地順序。 |
| `viewStyle` | int | 首次匯入時的預設顯示樣式。使用者在應用內調整後，重複匯入和訂閱更新不會覆蓋本地選擇。 |
| `postScript` | String | 備註/相容後設資料；當前不作為主解析流程的後置指令碼執行。 |
| `subscriptionId` | String | 規則所屬訂閱的內部關聯值。 |
| `editProtection` | Object | 規則編輯保護資訊，應由應用生成，不建議手寫。 |
| `itemOpenMode` | String | `detail`（預設）進入詳情；`directContent` 由搜尋或發現結果直接開啟閱讀器或播放器，跳過目錄。 |

### `contentType`

| 數字 | 字串 | 內容 |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | 漫畫圖片 |
| `1` | `novel` / `文字` | 小說 |
| `2` | `video` / `视频` | 影片 |
| `3` | `audio` / `音频` | 音訊 |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | 混合內容 |

## 全域性請求與 JavaScript

| 欄位 | 作用 |
| --- | --- |
| `userAgent` | 該規則 HTTP 請求的 User-Agent。可填寫普通 UA 字串；相容舊規則時也可填寫 JSON 物件字串，作為該規則所有請求的全域性請求頭，請求物件中的同名 `headers` 會覆蓋它。 |
| `cookies` | 僅相容舊規則；實際 Cookie 在客戶端登入管理中儲存，普通編輯頁和分享規則不再使用。 |
| `auth` | 統一認證配置；網頁登入地址配置在 `entries` 的 `webview` 入口。詳見 [認證配置](09-authentication.md)。 |
| `loginUrl` | 舊欄位，僅匯入相容；自動歸入 `auth.entries`，新規則不再生成。 |
| `fetchMode` | `http` 或 `webview`。`webview` 用瀏覽器會話獲取渲染後 HTML，可保留驗證/Cookie。 |
| `useCryptoJS` | 為 `true` 時預載入內建 CryptoJS。常見可執行欄位中出現 `CryptoJS` 時也會自動檢測，但新規則只要依賴 CryptoJS 就應明確設為 `true`。 |
| `loadJs` | 當規則會話初始化時執行一次的 JS，用於定義公共函式和常量。 |

`fetchMode: webview` 當前只支援 GET 導航，不支援帶 body 的 POST/PUT 請求。詳見 [WebView 模式](02-address-and-request.md#webview-mode)。

## 搜尋欄位

| 欄位 | 作用 |
| --- | --- |
| `enableSearch` | 是否啟用搜尋，預設 `true`。 |
| `searchUrl` | 首頁搜尋地址規則，常用 `keyword` 和 `page`。 |
| `searchNextUrl` | 搜尋下一頁。可以是頁面中的連結選擇器，也可以是地址模板。 |
| `searchList` | 從搜尋響應中取作品節點列表。 |
| `searchName` | 作品名稱，必要。 |
| `searchResult` | 作品詳情頁地址，直達模式下也可以是章節地址或媒體直鏈，必要。 |
| `searchTags` | 標籤列表。 |
| `searchCover` | 搜尋封面。可返回普通 URL、`URL + headers` 物件、原生 AES 或命名 JS 圖片資源。 |
| `searchAuthor` | 作者。 |
| `searchStatus` | 連載/完結等狀態。 |
| `searchChapter` | 最新章節名。 |
| `searchDescription` | 簡介。 |

## 發現欄位

`discover*` 的取值規則與同名 `search*` 欄位一致。

| 欄位 | 作用 |
| --- | --- |
| `enableDiscover` | 是否啟用發現，預設 `true`。 |
| `discoverUrl` | 發現分類與地址規則，支援 legacy `::`、`@js:`、`@@DiscoverRule:` 單組組合篩選，以及 `@@DiscoverRule:` + `groups` 分組組合篩選。 |
| `recommendUrl` | 可選短劇推薦首批請求，接受 URL、請求物件或 JS。優先於預設分類入口。 |
| `recommendFeed` | 可選獨立推薦解析，對映作品、預覽、全集和遊標。只配置入口時沿用 `discover*`。詳見 [短劇推薦規則](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | 發現下一頁連結選擇器或地址模板。 |
| `discoverList` | 作品節點列表。 |
| `discoverName` | 作品名稱，必要。 |
| `discoverResult` | 作品詳情頁地址，直達模式下也可以是章節地址或媒體直鏈，必要。 |
| `discoverTags` | 標籤列表。 |
| `discoverCover` | 發現封面。與 `searchCover` 使用同一圖片資源協議。 |
| `discoverAuthor` | 作者。 |
| `discoverStatus` | 狀態。 |
| `discoverChapter` | 最新章節名。 |
| `discoverDescription` | 簡介。 |

### `discoverUrl` 的 legacy 格式

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

兩段格式 `频道::URL` 也可用，此時分類名預設為“全部”。多條用換行或 legacy `&&` 分隔。

## 目錄欄位

| 欄位 | 作用 |
| --- | --- |
| `enableMultiRoads` | 是否啟用多線路目錄。 |
| `chapterUrl` | 目錄頁地址。留空時直接使用作品詳情地址。 |
| `chapterNextUrl` | 目錄下一頁選擇器或地址模板。 |
| `chapterList` | 章節節點列表。 |
| `chapterSourceOrder` | 站點完整目錄的原始順序：`asc`（預設，舊到新）或 `desc`（新到舊）。應用在目錄載入完成後統一轉換為正序閱讀語義。 |
| `chapterName` | 章節名稱，必要。 |
| `chapterResult` | 章節結果。可以返回地址、ID 或供 `contentUrl` 使用的結構化字串；與 `chapterPayload` 至少填寫一個。 |
| `chapterPayload` | 章節內嵌資料。用於目錄響應已經包含正文、圖片列表或播放資訊的情況；與 `chapterResult` 至少填寫一個。 |
| `chapterLock` | 章節鎖定狀態字串。 |
| `chapterRoads` | 多線路節點列表。 |
| `chapterRoadName` | 當前線路名稱。 |
| `chapterCover` | 章節封面。與搜尋/發現封面、漫畫正文圖片使用同一圖片資源協議。 |
| `chapterTime` | 保留/相容欄位；當前主目錄對映不消費該值。 |

開啟多線路時，先用 `chapterRoads` 得到每條線路，再在當前線路內執行 `chapterRoadName` 和章節規則。

`chapterSourceOrder` 描述整個目錄（包括所有分頁）的來源順序。不要用
`@css:...@[-1:0]` 代替它：該操作只反轉當前一次選擇器得到的節點，在分頁目錄中會變成“每頁倒序、頁面之間仍按原順序”。

## 正文欄位

| 欄位 | 作用 |
| --- | --- |
| `contentUrl` | 正文請求地址。僅在 `chapterPayload` 沒有有效結果時執行；留空則直接使用 `chapterResult`。返回 `null` 或 `{skip:true}` 可跳過請求。 |
| `contentNextUrl` | 正文內部下一頁地址，用於同一章被分成多個網頁的情況。 |
| `contentItems` | 小說返回文字列表，漫畫按頁返回圖片 URL/圖片物件，見[漫畫圖片線路與畫質](06-images-and-transforms.md#manga-image-lines)，影片返回播放地址、影片資源物件或資源陣列，見[影片資源與清晰度](#video-resources)；音訊見[音訊播放資源](#audio-playback)。 |
| `mangaQualityLines` | 可選漫畫畫質對映。用 `smooth`、`clear` 分別引用有序的圖片 `line` ID，首項優先。 |

正文輸入按以下順序決定：

1. `chapterPayload` 有有效結果：跳過正文請求，以該結果作為 `contentItems` 的 `result`；
2. 否則 `contentUrl` 非空：執行正文請求；
3. 否則請求 `chapterResult`，保持舊規則相容。

<a name="audio-playback"></a>
## 音訊播放資源

移動端使用 `contentType: "audio"` 播放歌曲、播客和有聲書。單條音訊可設定 `itemOpenMode: "directContent"`。當 `contentUrl` 和 `contentItems` 都留空時，列表結果地址或 `chapterResult` 直接作為媒體地址。多集內容使用預設的 `detail` 模式，並用現有章節欄位生成列表。

需要從頁面或介面解析音訊時，令 `contentItems` 返回 URL 字串或 `{url, headers}` 物件，例如 `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}`。相對地址以解析該資源的請求地址為基準，每集預設播放第一條有效的 HTTP(S) 地址。返回多個地址時，可在資源物件上填寫 `line`，例如 `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]`，移動端會提供音質切換。資源物件還可返回 `cover`（封面 URL）和 `lyrics`（LRC 或純文字）。這些屬性隨音訊資源返回。

- `line` 是音質名稱，按站點實際返回的音訊填寫。影片的 `qualityHeight` 用於畫素解析度，不參與音訊音質選擇。
- `headers` 是媒體請求頭。`cover` 可用相對地址，`lyrics` 填歌詞正文。
- 播放快取和離線下載由移動端管理，規則無需宣告相應欄位。桌面端當前只提供音訊入口提示。

## 已廢棄欄位

舊規則中的 `enableUpload`、`searchItems`、`discoverItems` 和
`chapterItems` 會在匯入時被靜默忽略，新規則匯出時也不會包含這些鍵。
請分別使用 `searchList`、`discoverList` 和 `chapterList` 描述節點列表。

內嵌正文示例：

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

正文階段的變數約定：`result` 是 `chapterPayload` 的結果，`lastResult` 是
`chapterResult`，`baseUrl` 是產生該章節的目錄頁地址。`chapterPayload` 只提供解析輸入，
不會覆蓋或改寫 `contentItems` 規則。

當 `chapterResult` 為空而 `chapterPayload` 有值時，應用會使用 payload 的穩定字串作為
相容章節結果，因此正文階段的 `lastResult` 也可讀取該字串。建議 payload 很大時仍額外
提供一個簡短、穩定且唯一的 `chapterResult`，便於閱讀記錄和快取索引。

<a name="video-resources"></a>
### 影片資源與清晰度

影片規則（`contentType: 2`）的 `contentItems` 可以返回 URL、`URL@headers{...}`、含 `url` 的影片資源物件，或這些值的陣列。相對地址由引擎根據當前正文來源解析。已有隻返回一個地址的規則可以沿用。

同一線路的同一集有多個播放地址時，讓 `contentItems` 的表示式返回資源陣列。以下示例是 JavaScript 表示式，完整規則 JSON 中的 `contentItems` 值為字串。

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight` 是每條影片資源上可選的正整數，單位為畫素。客戶端把 `720`、`1080` 顯示為 `720P`、`1080P`。請使用站點實際提供的解析度。
- 陣列第一條是預設播放地址。已支援影片資源陣列的舊版客戶端會讀取第一條，可據此安排相容性較好的預設地址。
- 每條地址按需攜帶自己的 `headers`、`format`、`variant` 或 `transform`。若提供 `variant`，同一集的同一媒體版本應使用穩定標識，簽名 URL 更新時也繼續使用該標識。
- 多線路用於切換獨立劇集目錄。同一集的不同解析度由 `contentItems` 返回，章節、線路和規則頂層欄位可沿用已有配置。
- 單條 HLS Master 地址可直接返回，由播放器讀取內部軌道。若多個檔位各有獨立地址，使用資源陣列。下載時可先選地址檔位，選中的地址為 HLS Master 時再選內部軌道。

### 圖片資源

`searchCover`、`discoverCover`、`chapterCover` 和漫畫 `contentItems` 共享基礎圖片物件格式，均支援：

- 普通 URL；
- `{url, headers}` 獨立請求頭；
- `{url, headers, transform: {type: "aes", ...}}` 原生 AES；
- `{url, headers, transform: {type: "js", handler, args}}` 命名 JS。

封面欄位只取規則結果中的第一個有效圖片資源；漫畫 `contentItems` 則保留全部圖片資源及順序。完整格式見 [圖片請求、AES 解密與命名 JS](06-images-and-transforms.md)。

## 欄位繼承要點

- `chapterUrl == ""` 不是錯誤：目錄預設繼承作品詳情地址。
- `contentUrl == ""` 不是錯誤：正文預設繼承章節地址。
- 地址規則中的 `result` 指當前流程的上游地址；取值規則中的 `result` 指當前響應或當前選中值。
