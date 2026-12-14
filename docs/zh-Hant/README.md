# TaleMix

用 TaleMix 閱讀小說和漫畫、觀看影片、收聽音訊。匯入規則即可新增內容來源。

[規則手冊](../zh-Hant/rules/README.md) · [規則範例](../../rule_example/all.json)

**語言** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## 下載與安裝

按裝置選擇可用的安裝包或商店入口。安裝後，可以匯入規則或訂閱新增內容來源。

- **Android** — 下載地址待發布
- **iOS** — 下載地址待發布

### 執行要求

- Android 7.0 或以上（API 24）。從應用商店以外安裝 APK 時，可能需要允許開啟該檔案的應用安裝未知應用。
- iOS 專案配置的最低部署版本為 iOS 13.0。安裝方式以釋出版本列出的分發連結為準。

## 專案截圖

| 首頁 | 搜尋 | 短劇 |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="首頁"> | <img src="../../screenshots/search.png" width="200" alt="搜尋"> | <img src="../../screenshots/shorts.png" width="200" alt="短劇"> |

| 歷史 | 分類 | 小說閱讀 |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="歷史"> | <img src="../../screenshots/classify.png" width="200" alt="分類"> | <img src="../../screenshots/read.png" width="200" alt="小說閱讀"> |

| 漫畫閱讀 | 影片播放 | 我的下載 |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="漫畫閱讀"> | <img src="../../screenshots/play.png" width="200" alt="影片播放"> | <img src="../../screenshots/download.png" width="200" alt="我的下載"> |

## 專案特色

- 閱讀小說和漫畫，觀看影片和短劇，收聽音樂和有聲書。
- 透過規則發現和搜尋內容，解析詳情、章節列表和正文。
- 使用 JSON 配置選擇器、請求、分頁和 JavaScript 處理邏輯。
- 支援匯入規則檔案和訂閱規則集合。規則作者可以獨立維護自己的規則集合。
- 支援收藏、歷史記錄、適用內容的離線下載和 16 種介面語言。

## 快速開始

開啟「發現」瀏覽已啟用的來源，或在「搜尋」中查詢作品。進入「設定」可以切換介面語言、管理規則和訂閱。

## 規則作者自主運營

規則作者可以自行維護內容源、分類、搜尋邏輯、名稱、圖示、訂閱和可選的推廣內容。訂閱連結可以直接分享，也可以透過二維碼分享。TaleMix 執行規則並展示結果。

### 運營流程

1. 編寫並測試規則，把規則 JSON 釋出到公開可訪問的 HTTPS 地址。
2. 如需推廣內容，將 `adUrl` 設為返回廣告 JSON 物件的獨立 HTTPS 地址。
3. 在 TaleMix 中新增訂閱連結，匯入規則。
4. 更新規則後，在 TaleMix 中重新整理訂閱以獲取新配置。
5. 廣告資料可獨立維護，客戶端下次獲取廣告資料時會讀取更新。

> 訂閱與廣告使用不同的地址。`adUrl` 應指向返回 JSON 的介面。

### 廣告欄位說明

| 欄位 | 說明 |
| --- | --- |
| `version` | 必填整數，目前為 `1`。 |
| `ads` | 必填陣列。空陣列表示沒有作者廣告。 |
| `id` | 必填的非空識別符號，在同一個響應內唯一。 |
| `placement` | 必填。使用 `category_masonry`、`detail_card`、`reader_chapter_end` 或 `video_preroll`。 |
| `imageUrl` / `targetUrl` | 圖片廣告使用絕對 HTTPS 地址。 |
| `videoUrl` | 前貼片廣告必填，使用 HTTPS MP4 連結。最多播放 15 秒，5 秒後可跳過，10 秒內未開始播放則超時。 |
| `posterUrl` | 可選的絕對 HTTPS 圖片地址，用於前貼片載入時的封面。 |
| `title` | 詳情頁和章末廣告必填，前貼片可選，分類瀑布流不使用。 |
| `description` / `buttonText` | 詳情頁和章末廣告的可選文字。 |
| `openMode` | 可選。`in_app` 在 TaleMix 內開啟，`external` 交給系統開啟。預設為 `in_app`。 |

分類廣告建議使用 5:7 圖片，詳情頁和章末廣告建議使用 1:1 圖片。其他比例按中心裁切。每個位置最多讀取五條有效廣告。廣告示例裡的地址用於展示格式。

## 規則範例

下載完整示例包或單個 JSON，在「規則管理」中匯入。示例使用原創測試內容，搜尋固定返回一個作品。

[所有四個例子](../../rule_example/all.json) · [小說](../../rule_example/novel.json) · [漫畫](../../rule_example/manga.json) · [影片](../../rule_example/video.json) · [音訊](../../rule_example/audio.json) · [廣告欄位說明 JSON](../../rule_example/rule_ads.json)

倉庫內的規則預設使用本地演示服務。部署時把公開站點的根網址傳給構建指令碼，便可生成訪問已部署示例的規則檔案。

## 規則開發

從完整手冊和章節索引入手。手冊涵蓋欄位、請求、選擇器、JavaScript、分頁、圖片、認證、備用域名和短劇推薦。可以下載示例檢視匯入格式。

[規則手冊](../zh-Hant/rules/README.md)

- [規則欄位字典](../zh-Hant/rules/01-fields.md)
- [地址與請求規則](../zh-Hant/rules/02-address-and-request.md)
- [選擇器與取值規則](../zh-Hant/rules/03-selectors-and-values.md)
- [JavaScript 規則](../zh-Hant/rules/04-javascript.md)
- [分頁、上下文與會話](../zh-Hant/rules/05-pagination-and-session.md)
- [圖片請求、Base64/AES 解碼與命名 JS](../zh-Hant/rules/06-images-and-transforms.md)
- [完整規則示例](../zh-Hant/rules/07-examples.md)
- [常見錯誤與排查](../zh-Hant/rules/08-troubleshooting.md)
- [規則認證 v1](../zh-Hant/rules/09-authentication.md)
- [備用域名 backupHosts](../zh-Hant/rules/10-backup-hosts.md)
- [短劇推薦規則](../zh-Hant/rules/11-short-drama-recommendations.md)

## 使用 AI 智慧體輔助編寫規則

可以讓智慧體讀取倉庫中的規則編寫技能，協助起草和檢查 JSON 規則。如果智慧體無法自動發現該技能，可以在請求裡指定檔案路徑。

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### 提示詞示例

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

對單條 JSON 規則執行校驗指令碼，然後在 TaleMix 中驗證實際結果。

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## 使用宣告

TaleMix 執行規則並展示從來源獲取的內容。示例規則和作者廣告用於演示格式。規則作者對其釋出的來源、推廣內容與配置負責。

## 問題反饋

反饋時請附上應用版本、平臺、裝置型號和復現步驟。規則問題請註明失敗環節，並提供已移除憑據的最小規則示例。

## 關於本倉庫

本倉庫收錄 TaleMix 釋出連結、截圖、規則文件和示例。客戶端程式碼單獨維護。
