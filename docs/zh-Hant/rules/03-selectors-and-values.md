# 選擇器與取值規則

取值規則支援 CSS、XPath、JSONPath、正則、JavaScript、模板、結果合併和備選回退。引擎會先編譯整條表示式，不會簡單地對 JS 原始碼做全域性 `split("||")`。

## CSS

```text
@css:.book-item
.book-item
```

`@css:` 可省略。當規則不以 `//`、`$.` 或其他明確字首開頭時，預設按 CSS 處理。

### 取欄位

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| 字尾 | 結果 |
| --- | --- |
| `@text` | 節點文字，預設值 |
| `@html` | 將節點 HTML 轉為可讀文字，會去掉指令碼和純標籤干擾 |
| `@outerHtml` | 原始節點 HTML |
| `@href`、`@src`、`@data-src` | 對應屬性 |
| `@abs:href` | **相容語法**：當前解析為 `href` 屬性，真正的絕對 URL 歸一化由後續地址/資源流程完成 |

### 直接文字讀取

需要區分節點自身文字與後代文字時，使用顯式 `@css:`：

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` 返回元素自身的直接文字，不包含子元素文字。
- `@textNodes` 返回元素的直接文字節點；多個匹配元素的結果按正常列表規則合併。

### CSS 查詢結果集操作

結果集操作寫在完整 CSS 選擇器之後、讀取器之前：

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- 單個數字選擇一個結果，負數從末尾計數。
- `start:end` 是包含兩端的範圍，可增加 `step`。
- `!` 排除指定索引或範圍。
- `[-1:0]` 將結果倒序。
- 操作針對完整查詢結果執行，因此不能寫成 `@css:.group@[1]>a`。

CSS 節點內可以使用相對子選擇器：

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

當欄位相對於當前列表節點執行時，選擇器開頭的 `>` 表示只從當前節點的直接子元素開始匹配，語義相當於以當前節點為作用域的 `:scope > ...`：

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` 會查詢當前節點內任意深度的後代 `a`。
- `>a@text` 只查詢當前節點的直接子元素 `a`。
- 前導 `>` 是 Ikan 的相對 CSS 擴充套件；選擇器中間的 `>` 仍是普通 CSS 直接子組合符。

### 當前列表節點本身取值

`searchName`、`discoverName`、`chapterName` 等欄位相對當前列表節點執行。
寫法取決於列表選擇器是否已經選中了目標元素。

列表節點是外層容器時，需要繼續選擇內部元素：

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

列表節點已經是目標 `<a>` 時，直接讀取當前節點：

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

當前引擎相容 `@text`、`@html`、`@outerHtml`、`@href` 等前導 `@` 寫法，
但新規則統一使用不帶前導 `@` 的 `text`、`html`、`outerHtml`、`href`。
前導 `@` 主要用於完整選擇器中的取值字尾，例如 `a@text`。

### 結構偽類

規則引擎支援瀏覽器中最常用的結構偽類：

- 子節點位置：`:first-child`、`:last-child`、`:only-child`、`:nth-child(...)`、`:nth-last-child(...)`
- 同型別位置：`:first-of-type`、`:last-of-type`、`:only-of-type`、`:nth-of-type(...)`、`:nth-last-of-type(...)`
- 簡單排除：`:not(...)`

`nth-*` 支援整數、`odd`、`even` 和標準 `An+B` 公式：

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

位置按元素節點計算，HTML 中的換行和純文字不會佔用序號；`*-of-type`
只在同一父節點下的同標籤元素之間計數。

當前不是完整的瀏覽器 CSS4 實現。`:has(...)`、`:is(...)`、`:where(...)`、
`:hover`、`:active`、`:checked` 以及 `::before` 等偽元素不可用於規則選擇器。
遇到這些情況應改用穩定的類名/屬性選擇器，無法表達時再使用 JavaScript。

### 舊版 CSS 簡寫

為匯入舊規則保留：

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

新規則優先使用標準 CSS 選擇器。

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` 可省略，以 `//` 開頭時會自動識別。

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

當前引擎實現的是規則解析所需的 XPath 子集，不是完整的 W3C XPath 引擎。明確支援：

- `/` 子級軸、`//` 後代軸，以及 `/html/body/...` 絕對路徑；
- 節點位置 `[2]` 和分組後位置 `(//div)[2]`；
- 屬性謂詞，如 `[@id="content"]`、`[@data-type="book"]`；
- 屬性包含 `contains(@class, "item")`；
- 文字包含 `contains(normalize-space(.), "下一章")`；
- 謂詞內的 `and`、`or` 組合；
- `/text()` 取文字、`/@href` 取屬性、`/html()` 轉換為可讀文字、`/only()` 使用相容的節點內層讀取方式。

不要猜測任意 XPath 軸、函式或複雜謂詞也能工作。超出以上範圍時，改用 CSS 或 `@js:`，並用真實響應驗證。

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` 可省略，字首大小寫不敏感。

對列表中每個 JSON 物件再取值：

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## 正則取值

**舊版相容**：以 `:` 開頭可從當前文字中取正則匹配：

```text
:第\d+章
```

複雜正則推薦用替換規則或 JS，可讀性更高。

## 結果合併 `&&`

`&&` 會執行所有分支併合並結果：

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

適用於同一頁有兩種不同卡片結構。它不是 CSS 的“交集”，而是規則結果的並集。

## 交錯合併 `%%`

`%%` 會按分支順序輪流取一個結果，直到所有分支耗盡：

```text
.primary%%.secondary
```

若兩邊分別返回 `[A1, A2]` 和 `[B1, B2, B3]`，結果為
`[A1, B1, A2, B2, B3]`。它用於保留 Legado 的交錯表示式語義，不等同於 `&&`。

## 備選回退 `||`

`||` 會從左到右執行，返回第一個非空結果：

```text
.primary-title@text||h1@text||title@text
```

與 JS 中的 `||` 不衝突：

```javascript
@js:result.name || "未知名称"
```

編譯器會識別引號、括號、物件、陣列和正則內部的分隔符，不會盲目拆分。

## 鏈式 JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

執行順序：

1. `.bookname>a@href` 先返回 URL 列表。
2. `@js:` 對列表中每個 URL 分別執行一次。
3. 每次 JS 的 `result` 都是當前單個 URL 字串。
4. 每次 JS 的返回值再合併為最終列表。

如果希望 JS 一次性處理整個列表，請從 `@js:` 開始，在 JS 內主動呼叫選擇器：

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

也可以把 JS 的返回值繼續交給後續分析器。下面的舊版寫法仍受支援：

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

執行順序是：JS 先執行一次並返回 JSON 字串或物件，然後 `@json:$..url`
從該返回值中提取所有圖片地址。後續階段標記必須位於 JavaScript 頂層；寫在字串、
正則、物件或函式體內部的 `@json:` 不會被當作階段分隔符。

## 字串模板 `{{...}}`

```text
作者：{{.author@text}}
```

多個列表值會按索引組合：

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

如果兩個列表長度不同，結果以較短列表為準。

## 正則替換 `##`

格式：

```text
规则##正则##替换文本##是否只替换第一个
```

示例：

```text
.title@text##\s+## ##false
text##book##novel##true
```

- 不寫替換文字表示刪除匹配內容。
- 最後一段 `true` 表示只替換第一個；`false` 或省略表示全部替換。
- 替換文字支援 `$1` 和 `${1}` 捕獲組。
- `##` 會作為頂層語法解析，正則非常複雜時建議改用 JS。

寫入 JSON 時，正則中的反斜槓還要再經過一次 JSON 轉義。例如過濾
`.txtnav@html` 結果中的 `dingdianzww.org`：

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON 解碼後，實際正則是 `dingdianzww\.org`。`@` 是 Ikan 規則分隔符，直接寫
`@` 即可；不要寫成 `\@`，後者不是合法的 JSON 轉義。

## 列表與字串的差別

- 列表欄位使用元素列表。
- 取值欄位可以返回多個字串。
- 當某個內部呼叫需要單字串時，多值會用兩個空格連線。
- 不要依賴 JS 自動把元素物件轉 JSON。跨 JS 邊界的 HTML 節點會以 HTML 字串表示。
