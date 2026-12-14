# 短劇推薦規則

短劇推薦適用於移動端影片規則。設定 `contentType: "video"`，並保留 `enableDiscover: true`（預設值）。如果來源只提供短劇推薦，可以省略 `discoverUrl` 並關閉 `enableSearch`。

## 入口與解析

- `recommendUrl` 是首批推薦請求。支援普通 URL、分頁模板、請求物件和 `@js:` 地址規則。物件可以指定 `method`、`headers` 和 `body`。
- 只配置 `recommendUrl` 時，繼續使用 `discover*` 提取作品、用 `discoverNextUrl` 載入下一批，並用 `chapter*`、`content*` 取得目錄與播放源。未配置 `recommendUrl` 時使用預設分類入口。
- 同時配置 `recommendFeed` 時，短劇推薦使用獨立對映。普通分類繼續解析各自的發現規則。

| `recommendFeed` 欄位 | 作用 |
| --- | --- |
| `list` | 必填，相對整個推薦響應提取作品列表。 |
| `title` | 必填，相對當前作品提取標題。介面欄位名由選擇器決定。 |
| `id` | 穩定作品標識。預設時使用規範化後的作品 `url`。兩者至少配置一個。 |
| `url` | 作品詳情頁或目錄 API。與 `chapter*` 配合可按需取得全集。 |
| `poster` | 可選封面，支援地址、地址陣列或圖片資源物件。 |
| `media` | 可直接播放的短影片或預覽。多個值表示同一條影片的候選 [影片資源](01-fields.md#video-resources)。 |
| `episodes` | 可選完整劇集目錄，內含 `list`、`title`、`id`、`url`、`media` 對映。 |
| `mediaRole` | 外層 `media` 已是完整單條影片時可設為 `full`。即使提供詳情地址與目錄規則，也直接播放外層資源。 |
| `nextRequest` | 可選續批規則，接收當前響應，生成下一次請求。 |

三種地址分別對應不同階段。作品 `url` 供 `chapter*` 獲取目錄，單集 `url` 供 `content*` 獲取播放資訊，`media` 供播放器直接開啟。相對地址以當前響應對應的請求地址為基準。

## 單條影片與遊標

下面是完整的示例規則。介面地址和選擇器需要按實際來源替換。

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

只有穩定 ID 和播放地址的短影片可以省略 `url`。完整影片還有詳情頁時，可以加上 `url` 對映並設定 `"mediaRole": "full"`，頁面繼續只播放完整影片。

## 介面內嵌全集

`episodes.list` 相對當前作品提取完整劇集列表。其他 `episodes` 欄位相對單集提取。每集至少有 `media` 或單集 `url`。有 `media` 時直接播放。只有單集 `url` 時，配置頂層 `contentItems`，需要轉換請求時再配置 `contentUrl`。建議對映穩定單集 `id`，便於播放地址變化後恢復到同一集。

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## 詳情頁返回正片或全集

如果推薦響應只包含預覽或部分劇集，用作品 `url` 加現有的 `chapter*` 欄位取得完整目錄。下面假設詳情 API 用 `videos` 返回正片條目，每個條目指向一個單集播放資訊 API。

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` 留空時直接請求作品 `url`。目錄 API 地址需要轉換時，用 `chapterUrl` 構造請求。沒有預覽時，客戶端取得目錄後播放第一集。配置預覽時，目錄可獨立載入和重試，預覽和正片進度分別記錄。目錄只有一條正片時顯示「觀看完整版」，有兩集及以上時顯示「觀看全劇」。只提供一條完整直播放源時無需這兩個入口。

<a name="recommendation-pagination"></a>
## 續批與驗證

- `recommendFeed.nextRequest` 留空時只請求首批。它可提取下一批完整地址，也可用 `@js:` 讀取當前響應 `result`，返回 URL、請求物件或 `null`。同源續批繼承首批的請求頭，續批配置可覆蓋。HTTP 方法和請求體由續批規則指定。
- 空批次或整個批次都是重複作品時，只要仍有新請求就可以沿遊標繼續。一次載入最多嘗試三批，重複請求會結束續批。介面每次返回隨機內容，也需要讓每批請求可區分，例如由介面支援的遊標或分頁引數產生不同請求。
- 驗證實際響應中作品 ID、劇集 ID 和連結的穩定性。檢查首批、空批帶遊標、重複遊標、單片完整版入口和按需目錄。離線校驗只能驗證規則結構。
