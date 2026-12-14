# 規則認證 v1

本協議用於站點賬號，不是 iKan 賬號系統。每條規則只儲存一個當前會話；密碼預設不落盤，僅在使用者主動開啟記住密碼後加密儲存。新憑據寫入平臺安全儲存，規則 JSON 只儲存認證方法。

## 編輯器位置

移動端和桌面端均可在“編輯規則 → 登入認證 → 認證配置 auth（JSON）”編輯完整認證物件；旁邊的幫助按鈕解釋協議欄位。已有 `auth` 會自動帶入，儲存時使用編輯後的 JSON，留空或填寫 `{}` 可移除配置。非法 JSON、非物件、不支援的協議版本和錯誤的頂層結構會阻止儲存並保留原規則。

此處只填寫認證方法，不填寫實際密碼或 Token；實際憑據仍透過“登入規則”獨立安全儲存。更新客戶端程式碼後需重新進入編輯頁建立新控制器。

## 最小 API 登入

以下 `auth` 物件可放入普通 iKan 規則。示例使用 example.com，實際地址需根據目標站點配置。

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` 當前僅支援 `1`，其他版本明確報錯。入口為 `api`、`manual`、`webview`；多個入口由使用者選擇。API 登入無需 `loginUrl`，`fields` 的 `name` 是提交欄位名。登入請求在計算動態頭後合併表單欄位，以 JSON 編碼提交；顯式 Content-Type 保留原值，僅缺失時補預設型別（部分站點會嚴格檢查 charset 大小寫）；`encoding: "form"` 改用 UTF-8 表單編碼，保留引號、`&`、中文等輸入。`request` 使用現有 URL / 請求物件 / `@js:` 地址語義，支援 `loadJs` 和 CryptoJS。不要在 JS 中拼接密碼字串。

## 提取與前置請求

提取項使用 `name` 標識內部憑據，`required` 預設為 `true`。`persist: false` 表示只用於本次流程；普通登入提取預設持久化，前置請求預設臨時。

| `source` | 配置 | 來源 |
| --- | --- | --- |
| `body` | `path` | 客戶端認證請求的 JSON 響應體 |
| `header` | `key`，可選 `path` | 客戶端認證響應頭，名稱不區分大小寫；`path` 可解析頭內 JSON |
| `cookie` | `key` | API 響應的 Set-Cookie，或受控 WebView 當前允許來源的 Cookie |
| `localStorage` | `key`，可選 `path` | 受控 WebView 當前允許來源 |
| `sessionStorage` | `key`，可選 `path` | 受控 WebView 當前允許來源 |
| `manual` | `name` 對應欄位 | 原生介面手動輸入 |

`path` 支援點路徑（`data.token`）和 JSONPath（`$.data.token`）。儲存值為 JSON 字串時，可先讀取 `key`，再透過 `path` 讀取內部欄位。必需憑據為空時禁止完成登入。

頂層 `prepare` 是最多 5 個順序請求：每項包含 `request`、可選 `success` 和 `extract`。前置請求的 Cookie 儲存在對應規則會話，提取的 CSRF 等臨時值可透過 `{{csrfToken}}` 注入下一請求的頭或 body。憑據引用由客戶端在指令碼求值結束後替換，不作為 JS 全域性變數提供。認證請求總是有超時上限。

`manual` 入口宣告 `fields` 與 `extract`，例如一個 `name: "accessToken"` 的密碼型輸入框和同名提取項。`webview` 入口宣告 `url`、精確 `origins` 與提取項；使用者點選“完成登入”觸發提取。WebView 在允許來源內讀取，阻止跳轉到未宣告來源。不同規則使用隔離的臨時瀏覽器會話。iOS/macOS 從當前私有 WebView 的 Cookie 倉庫讀取，可包含 HttpOnly；Android/Windows 當前只讀取當前頁可見 Cookie，不能提取 HttpOnly，介面會提示切換介面或手動憑據。客戶端不會退回讀取全域性 Cookie 倉庫。系統外部瀏覽器和第三方網頁任意 fetch/XHR 的響應不屬於可提取來源。網站的簡訊、掃碼、驗證碼可由使用者在網頁登入中完成，原生 API 多步驟挑戰不在本期範圍。

## 可選註冊入口與記住賬號密碼

在 `auth` 內配置可選 `registration`，與登入 `entries` 分開：

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

配置有效時，登入頁顯示“註冊賬號”；未配置時隱藏。URL 必須是允許來源內的絕對 HTTPS 地址；`origins` 精確包含協議、域名和埠，不能填寫任意路徑。需要跨來源驗證時顯式列出各來源。客戶端使用獨立臨時 WebView，限制頁面導航、禁止新視窗，不注入現有登入憑據；不攔截或提取註冊網路響應、不讀取註冊密碼、不自動判定成功、不自動登入，使用者完成後返回登入。此配置不會把註冊來源加入 Token 注入範圍。未確認註冊網頁時，不要臆造註冊連結。

API 原生表單提供兩個客戶端開關，不新增規則欄位：記住賬號預設開啟，記住密碼預設關閉。只有登入成功後才儲存勾選的欄位；下次僅預填，密碼仍隱藏，不自動提交。開關變化可立即刪除對應已儲存欄位，不會捕獲尚未提交的輸入。欄位值使用獨立 `login-forms` 安全儲存名稱空間，按規則與登入入口隔離，並繫結登入目標；不出現在規則、匯出檔案、指令碼或日誌中。退出登入和刪除規則會清理該規則所有記憶表單。網頁、手動 Token 入口不展示這兩個開關。

密碼預設不持久化的約定仍有效，使用者主動開啟“記住密碼”是唯一的新增例外；頁面文案會隨開關變化。認證規則編輯器的幫助已同步這些欄位。載入更新後的程式碼後，重新進入登入頁以初始化新表單狀態。

## 憑據使用與重新整理

`inject` 每項指定請求頭 `header`、`template`、精確 HTTPS `origins` 和可選 `pathPrefix`。原值使用 `{{accessToken}}`，Bearer 使用 `Bearer {{accessToken}}`，Cookie 可使用 `header: "cookie"` 與模板 `sid={{sessionId}}; csrf={{csrfToken}}`。多個憑據可組合在一個模板。只允許在宣告的協議、域名、埠和路徑範圍傳送，CDN 要獨立配置。規則認證配置/來源變化會使舊憑據失配，需要重新登入。

執行順序是“生成實際請求及動態簽名 → 客戶端注入憑據 → 傳送”。動態頭與認證頭同名時拒絕傳送，防止靜默覆蓋。常規內容/認證 HTTP 請求攜帶認證頭時不自動重定向（包括同源），規則應提供最終 HTTPS 地址；無認證的跨來源跳轉會移除原請求頭。搜尋、發現、目錄、正文和圖片使用統一認證請求通道；圖片物件僅宣告圖片真正需要的獨立頭，不復制 API authorization。

`check` 包含 `request`、`success`；提取完憑據後檢測透過才儲存。條件可指定 HTTP `status` 或響應體 `path` + `equals` / `nonEmpty`。HTTP 非 2xx 總是失敗。`expired` 使用同一條件格式，僅在明確匹配時認為失效；不要把所有 403 或解析錯誤定義為未登入。

可選 `refresh` 同樣包含 `request`、`success`、`extract`。同一規則併發請求共享一次重新整理，晚到的舊 Token 響應複用更新後的憑據。自動重放最多一次，僅 GET/HEAD；POST 登入、購買等有副作用的操作不自動重放。存在動態簽名時需宣告 `retryRequest`，它是一個重新求值的請求地址規則；`result` 是原請求 `{url, method, headers, body}`，必須重新生成 time/nonce/signature。未提供重簽入口時不自動重放，原請求返回撥用方。重新整理不迴圈重試；網路錯誤不直接刪除憑據。

原生影片線上播放透過本機迴環代理接入認證：播放器只收到隨機能力地址，不收到站點憑據。直鏈媒體按流轉發 Range/If-Range、HEAD 和狀態資訊；HLS 主清單、子清單、分片、初始化資源及金鑰 URL 均重寫到代理，以最終清單地址解析相對路徑。每個實際資源和每次重定向均重新按明確來源範圍取得憑據；跨來源不沿用原請求頭，拒絕 HTTPS 降級。該通道不把 Token 寫入媒體 URL、下載恢復描述或快取索引，播放器銷燬、切換來源或初始化失敗時關閉代理。當前單個 HLS 清單上限 2 MiB、每個播放會話最多對映 16384 個資源；不支援需要額外播放器協議的 DRM。

直鏈下載、HLS 清單/分片/金鑰下載和線上播放代理共用資源認證管線。流式資源僅依據明確的 HTTP `expired.status` 觸發重新整理，不讀取二進位制正文判斷業務碼；含正文條件的失效配置在此通道不觸發重新整理。同一規則共享一次重新整理，GET/HEAD 在重新整理後重新取得憑據並最多重放一次，保留 Range；POST 不自動重放。動態簽名仍須由規則提供可重新求值的請求邏輯，不能將舊時間戳寫死在媒體頭中。

`logout` 可配置遠端退出請求。退出先撤銷本地憑據、對應 Cookie 和網頁會話，取消待完成登入/重新整理寫回，再盡力遠端退出；失敗會提示遠端會話可能未撤銷。刪除規則同樣清理憑據。安全儲存可在重啟後恢復會話。

## 舊規則與匯出

舊 `cookies` 仍可匯入並用於舊規則，已有資料庫編碼保留相容欄位。新網頁登入取得的 Cookie 儲存於獨立安全會話，不再寫入規則。退出後用顯式撤銷標記防止舊預置 Cookie 自動重新生效。面向使用者的規則匯出預設刪除舊 `cookies`，因此分享檔案不攜帶舊登入態；內部資料庫編碼顯式保留舊欄位，以免升級悄悄丟失原賬號狀態。新 Token、動態 Cookie 和使用者選擇記住的密碼均不進入規則匯出。

不要在日誌記錄原始認證響應、請求 body、Cookie、authorization 或手動憑據。認證失敗提示使用受控資訊，不顯示可能回顯密碼/Token 的原始服務端文字。

### 宣告需要登入的操作

`auth.requiredFor` 是可選字串陣列。例如只限制搜尋：

```json
{"version": 1, "requiredFor": ["search"]}
```

支援 `discover`（發現）、`search`（搜尋）、`detail`（詳情）、`chapter`（目錄）、`content`（正文）和 `all`（全部）。多個操作可以組合。省略或空陣列沿用舊行為，不會主動攔截。詳情當前透過目錄請求載入，因此目錄請求同時滿足 detail 和 chapter 的訪問要求。章節 `lock` 的含義與展示不變，不增加 VIP 判斷。

同時配置 `auth.entries` 或舊 `loginUrl` 作為登入入口。舊網頁登入可僅宣告 `auth.version`、`requiredFor` 和可選 `registration`，Cookie 繼續由客戶端獨立儲存。要求登入但缺少入口時，客戶端提示更新規則。

客戶端在請求前檢查本地登入憑據；沒有憑據時顯示“去登入”，已有明確失效狀態時顯示“重新登入”。登入成功後返回原頁面並重試，取消不會觸發重試。多來源搜尋中只提示受影響來源，其他結果繼續顯示。不會把通用 403 或 VIP 鎖定推斷為登入失效；已配置的 `expired` 條件仍用於識別會話失效。


### 網頁登入統一到 auth

新規則不再配置頂層 `loginUrl`。驗證碼網站使用完整 Cookie 會話：

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` 與 `extract` 互斥；不填寫實際 Cookie。登入頁面提取後獨立加密儲存，按明確的來源隔離。同來源 HTTPS 網頁跳轉可以保留；不允許跨來源或降級跳轉攜帶登入會話。普通具名 Cookie / localStorage 提取方式保持不變。

舊 `loginUrl` 在匯入、資料庫讀取及編輯時自動歸入 `auth.entries`；已有非空 `entries` 優先，遷移不會改動其配置或 Token 儲存範圍。舊安全儲存中的網頁登入 Cookie 可直接繼續使用。舊規則預置 Cookie 首次使用時轉存安全儲存，內部相容資料暫保留以防遷移失敗丟失；退出標記優先，且始終不進入公開匯出。編輯頁僅顯示 auth，不再提供獨立登入 URL 或 Cookie 輸入框。


### API 登入表單的公開預設值

`auth.entries[].fields[].defaultValue` 是可選字串，僅用於 API 登入表單的首次預填：

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

以上是入口中的表單片段，實際規則仍需配置真實的 request、success 和 extract。預設賬號密碼是隨規則公開分享的資訊，僅用於作者有意提供的共享賬號；`secret` 只隱藏輸入框，不加密規則內容。客戶端顯示“已填入來源提供的共享賬號，可自行修改”，使用者可修改或清空，必須主動點選登入。不會自動登入，也不向網頁登入表單注入預設值。

已儲存的個人表單或記憶開關設定優先：只儲存了賬號時密碼保持為空，不混入共享密碼；關閉記憶後重新進入也不補預設值。當前頁修改、清空、切換記憶設定都不觸發重新預填。作者新增或修改 defaultValue 不會使現有個人表單或認證憑據失效。預設值僅供 UI 使用，認證服務僅提交本次使用者確認的表單值。
