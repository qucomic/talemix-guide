# 分頁、上下文與會話

規則有四種不同分頁：搜尋分頁、發現分頁、章節目錄分頁和同一章正文分頁。它們的輸入、觸發方式和停止條件不完全相同。

## 搜尋分頁

### 方式一：`searchUrl` 自帶 `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` 留空時，如果 `searchUrl` 含 `$page` 或 `searchPage`，引擎會在使用者請求下一頁時重新評估 `searchUrl`。

### 方式二：從當前響應取下一頁

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` 看起來像 CSS/XPath/JSONPath/JS 規則時，會對當前頁響應解析。相對連結以當前搜尋頁為 `baseUrl` 解析：

```html
<a class="next" href="page-2.html">下一页</a>
```

當前頁是 `https://example.com/search/index.html` 時，下一頁為 `https://example.com/search/page-2.html`。

如果選擇器返回多個值，引擎只使用第一個非空 URL。選擇器應精確命中“下一頁”，不要同時命中“上一頁”等連結。

`searchNextUrl` 的 `@js:` 屬於頁內取值規則，應返回下一頁 URL 字串，不要返回請求物件。

### 方式三：`searchNextUrl` 是模板

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

當它不像選擇器時，按地址模板執行。

## 發現分頁

發現分頁與搜尋分頁類似：

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` 留空且當前分類 URL 含 `$page` / `searchPage` / `{{page}}` 時，下一頁重新評估該分類 URL。
- `discoverNextUrl` 是選擇器時，從當前發現響應提取。
- 結構化首頁請求可以是 POST，後續頁仍可以根據頁內連結轉為 GET。
- `discoverNextUrl` 的 `@js:` 應返回 URL 字串，不返回請求物件。

## 發現 `@js:` 分類

`discoverUrl` 以 `@js:` 開頭時，會先執行 JS，然後把返回值歸一化為分類字串列表，最後按 legacy `::` 解析：

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

允許返回：

- 單個字串；
- 字串/物件的巢狀列表；
- 結構化請求物件（將儲存為分類的請求值）；
- `null` 表示無分類。

錯誤的舊行為是在執行 JS 前就對原始碼按 `::` 拆分。當前分類器先檢查 `@@DiscoverRule:`，再檢查開頭 `@js:`，最後才走 legacy 字串。

## 新版發現瀑布流 `@@DiscoverRule:`

用多行篩選器生成組合地址：

```javascript
@js:
`${host}/booklist?${params.join("&")}`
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
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

瀑布流地址表示式可使用：

- `host`：規則域名；
- `rules`：當前每一行選中的 `{name,key,option,value}`；
- `values.筛选键`：按 `key` 讀取該行當前選中的值，例如
  `values.area`、`values.year`；
- `params`：形如 `key=value` 的引數列表。

可返回 URL 字串，也可返回帶 `url` / `headers` 的請求物件。瀑布流配置 JSON 中 `rules` 也相容別名 `list`。

瀑布流表示式可以直接使用動態頁碼。應用會保留分頁表示式，在實際傳送請求時
按當前頁計算，因此 GET URL 和 POST body 都可以自動翻頁：

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

支援以下分頁寫法：

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- 受限算術還支援整數、括號及 `+ - * / %`，不會執行任意 JavaScript。

例如從 0 開始並使用偏移量的 POST JSON 介面：

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` 留空時，只要組合請求中含分頁表示式，應用就會複用當前
分組和篩選組合生成下一頁完整請求。若網站透過響應返回下一頁連結，或下一頁
演算法無法用頁碼表示式描述，再填寫 `discoverNextUrl`；非空時它仍具有更高優先順序。

### 分組組合篩選

當電影、電視劇、動漫等一級頻道需要各自獨立的組合篩選時，將頂層
`rules` 改為 `groups`。每個分組擁有自己的 `rules`：

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

分組表示式除 `host`、`rules`、`params` 外，還可使用：

- `group.id`：當前一級頻道的穩定標識；
- `group.name`：當前一級頻道顯示名稱；
- `group.path`：示例中的頻道路徑；
- `group.自定义字段`：分組物件中除 `rules` / `list` 外的字串或數值欄位。

當網站使用固定位置引數而不是查詢引數時，可透過 `values.筛选键` 將選中值
放到對應位置：

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

應用會在第一行顯示一級頻道，只顯示當前頻道的篩選行，並分別保留每個
頻道上次選中的組合。頂層 `rules` 的原有單組寫法繼續相容。

## 短劇推薦續批

只配置 `recommendUrl` 時，續批沿用 `discoverNextUrl`，後者留空時可使用入口的分頁模板。配置 `recommendFeed` 時，由獨立的 `nextRequest` 生成下一批請求，留空時只請求首批。詳見 [短劇推薦續批](11-short-drama-recommendations.md#recommendation-pagination)。

## 章節目錄分頁

```json
"chapterNextUrl": ".right>a@href"
```

目錄載入流程：

1. 請求第 1 頁。
2. 立即解析並追加當前頁章節。
3. 將已載入頁數和當前章節列表通知 UI。
4. 用 `chapterNextUrl` 從當前頁找下一頁。
5. 只要下一頁非空且未訪問過，就繼續。

**章節目錄沒有固定 20 頁上限**。它透過已訪問 URL 集合停止迴圈，並按章節 URL 去重。

如果站點每頁及頁間都按“最新章節在前”返回，請設定：

```json
"chapterSourceOrder": "desc"
```

應用會保留載入中的來源順序，待完整目錄載入結束後再整體轉換為舊到新的規範閱讀順序。
`@css:...@[-1:0]` 只反轉一頁中的一次選擇結果，不能表達跨分頁的完整目錄倒序。

`chapterNextUrl` 也可以是地址模板：

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

但如果網站在最後一頁仍對任意頁碼返回不同 URL 的重複內容，純 `$page` 模板無法自動知道何時結束。優先使用頁面真實“下一頁”連結。

當 `chapterNextUrl` 是 CSS、XPath、JSONPath 或 `@js:` 取值規則時，它針對當前目錄頁響應執行；相對連結以當前目錄分頁地址為 `baseUrl` 解析。返回多個值時只使用第一個非空 URL。

## 正文內部分頁

用於“一章被分成 1_2.html、1_3.html”的網站：

普通頁面可以直接用 CSS 讀取下一頁：

```json
"contentNextUrl": "a.next@href"
```

需要根據連結文字或頁面結構判斷時可以使用 JavaScript：

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS、XPath、JSONPath 和 `@js:` 取值規則都針對當前正文分頁響應執行。相對連結以當前分頁地址為 `baseUrl` 解析；若返回多個值，只使用第一個非空 URL。此處 JS 的 `result` 是當前正文分頁的 HTML，`baseUrl` 是當前分頁地址，`page` 是即將請求的頁碼。

當前實現的保護條件：

- `contentNextUrl` 返回 `null` / 空字串時停止；
- 下一頁 URL 與當前 URL 相同時停止；
- 新頁 `contentItems` 為空時停止；
- **同一章正文分頁當前最多讀取 20 頁**。這是正文分頁的保護上限，不是章節目錄分頁上限。

## 分頁迴圈檢測

搜尋和發現流會記錄請求籤名，簽名包括 method、URL 和 body。如果下一頁產生完全相同的請求，會報 `paginationCycle`，而不是無限重試。

目錄分頁使用已訪問 URL 停止迴圈。所以分頁規則必須真正產生新的下一頁地址。

## `result` 與 `lastResult`

理解原則：

- **地址規則**：`result` 通常是上一階段的 URL/結果。
- **解析規則**：`result` 是當前響應、當前列表節點或鏈式上一步的單個值。
- `lastResult` 保留上游流程結果，使當前規則即使把 `result` 換成 HTML/子節點，仍可獲得上游地址。

例如章節頁可能同時包含“立即閱讀”內容和下一級連結，`contentItems` 可以根據頁面是否有內容選擇當前 `result` 或 `lastResult`。

## JS 會話範圍

- `loadJs` 在會話初始化時執行一次。
- 每次規則執行前，保留全域性變數會被重新整理。
- 一個作品的目錄載入和正文載入可以共享顯式作品流會話，因此目錄 JS 設定的全域性變數可供後續正文 JS 使用。
- 不同規則和併發流程不共享全域性物件。
- 離開對應流程後會話會被銷燬，不要用 JS 全域性變數儲存永久登入資訊。登入 Session 應由 Cookie 會話管理。
