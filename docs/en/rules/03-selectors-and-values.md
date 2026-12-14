# Selectors and values

The extraction rules support CSS, XPath, JSONPath, regular, JavaScript, template, result merge and alternative exit. The engine compiles the whole expression, and does not simply do a global `split("||")` for JS source code.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` may be omitted. When the rules do not start with `//`, `$.` or other explicit prefixes, the default treatment is CSS.

### Take Fields

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| Postfix | Result |
| --- | --- |
| `@text` | Node text, default |
| `@html` | Converting node HTML to readable text removes scripts and pure tag interference |
| `@outerHtml` | Original Node HTML |
| `@href`、`@src`、`@data-src` | Corresponding Properties |
| `@abs:href` | **compatible syntax**: Current resolution is `href` attribute, true absolute URL standardized by subsequent address/resource process |

### Direct text reading

When distinguishing the node 's own text from that of future generations, use the visible `@css:`:

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` returns the direct text of the element itself, which does not contain the sub-elements text.
- `@textNodes` returns the direct text node of the element; the results of multiple matching elements are merged according to the normal list rules.

### CSS Query Results Set Operation

The results set is written after the complete CSS selector and before the reader:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Select a result for a single number, and negative numbers are counted at the end.
- `start:end` is a two-end range that can be added to `step`.
- `!` Excludes specified indexes or ranges.
- `[-1:0]` Reorder the results.
- The operation was executed for the complete query result and therefore cannot be written as `@css:.group@[1]>a`.

CSS can be used for relative subselectors:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

When fields are executed relative to the current list node, the selection starts with `>` meaning that only the direct sub-elements of the current node are matched, meaning the equivalent of `:scope > ...` in the current node domain:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` asks for any future offspring at any depth within the current node `a`.
- `>a@text` Query only the direct sub-elements of the current node `a`。
- Foreword `>` Ikan's relative CSS extensions; between selectors `>` Still normal. CSS Direct subset.

### The current list node itself takes value

The phrases `searchName`, `discoverName`, `chapterName` are executed relative to the current list nodes.
The writing depends on whether the list selector has selected the target element.

When the list nodes are outer packagings, the internal elements are to be continued:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

List Node is already the target `<a>` , directly read the current node:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Current engine compatibility `@text`、`@html`、`@outerHtml`、`@href` Wait for the lead. `@` It's written in English.
But the new rules are uniformly used without a lead. `@` It's... `text`、`html`、`outerHtml`、`href`。
The lead `@` is used mainly for the value suffix in the complete selection device, e. g. `a@text`.

### Structural Hypothetical

The rule engine supports the most common structural hypotheses in the browser:

- Location of children: `:first-child`, `:last-child`, `:only-child`, `:nth-child(...)`, `:nth-last-child(...)`
- Same type: `:first-of-type`, `:last-of-type`, `:only-of-type`, `:nth-of-type(...)`, `:nth-last-of-type(...)`
- Simple exclusion: `:not(...)`

`nth-*` Supports integers, `odd`, `even` and standard `An+B` formulas:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Position by Element Node, line breaks and pure text in HTML will not take up serial numbers; `*-of-type`
Counts only between the same label elements at the same parent point.

The current browser CSS4 is not complete. `:has(...)`, `:is(...)`, `:where(...)`,
Hypocrisy elements such as `:hover`, `:active`, `:checked` and `::before` are not available for use in rule-selectors.
These cases should be replaced with a stable class name/ attribute selector, using JavaScript if it is not possible to express them.

### Old version CSS Brief

Save for import of old rules:

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

The new rule gives preference to the standard CSS selector.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` may be omitted, and automatically identified at the beginning of `//`.

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

The current engine produces a subset of XPath required for rule resolution, which is not a complete W3C XPath engine. Clear support:

- `/` sub-axis, `//` descendant axes, and `/html/body/...` absolute path;
- `[2]` and behind grouping `(//div)[2]`;
- Attributes such as `[@id="content"]`, `[@data-type="book"]`;
- Properties include `contains(@class, "item")`;
- Text contains `contains(normalize-space(.), "下一章")`;
- `and`, `or` combinations in the term;
- `/text()` takes text, `/@href` takes properties, `/html()` converts to readable text, `/only()` uses compatible inner node reading.

Do not guess that any XPath axis, function or complex word can also work. If you go beyond the above range, use CSS or `@js:` instead, and verify it with a real response.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` may be omitted, prefixing is not sensitive.

Retake values for each JSON object in the list:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Regular value

** The old version is compatible**: a regular match can be obtained from the current text starting with `:`:

```text
:第\d+章
```

Complex positives recommend replacement rules or JSs, which are more readable.

## Results combined `&&`

`&&` will implement all branches and consolidate the results:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

There are two different types of card structures that apply to the same page. It is not an "intersection" of CSS, but a combination of the results of the rules.

## Stagger Merge `%%`

`%%` will take one result in the order of branches until all branches are exhausted:

```text
.primary%%.secondary
```

If both returns `[A1, A2]` and `[B1, B2, B3]` respectively, the result is:
`[A1, B1, A2, B2, B3]`. It is used to preserve the syntax of Legado's staggered expression, which is not equivalent to `&&`.

## Alternative Back `||`

`||` will execute from left to right and return the first non-empty result:

```text
.primary-title@text||h1@text||title@text
```

Not in conflict with JS `||`:

```javascript
@js:result.name || "未知名称"
```

The compiler will identify separator in quotation marks, brackets, objects, arrays and regular internals and will not blindly divide.

## Chain JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Order of implementation:

1. `.bookname>a@href` returns the list of URL first.
2. `@js:` executes separately for each URL in the list.
3. Each JS `result` is the current single URL string.
4. The return value of each JS is merged into the final list.

If you want JS to process the whole list at once, start with `@js:`, call the selection in JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

You can also continue to give the JS return value to a follow-up analyst.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

The order of execution is: JS executes first and returns the JSON string or object, then `@json:$..url`
Take all photo addresses from this return value. The tag at the subsequent stage must be located at JavaScript top layer;written in strings,
`@json:` inside the regular, object or function will not be used as a stage separator.

## String Template `{{...}}`

```text
作者：{{.author@text}}
```

Multiple list values are grouped by index:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

If the length of the two lists is different, the result is a shorter list.

## Replacing `##`

Format:

```text
规则##正则##替换文本##是否只替换第一个
```

Example:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- Do not write a replacement text to delete the match.
- The last paragraph `true` indicates the replacement of only the first; `false` or omitting all replacements.
- Replace text in support of `$1` and `${1}` capture groups.
- `##` will be analyzed as a top grammatical, and it is recommended to be replaced with JS at a very complex time.

When writing JSON, the negative slash in the regular rule goes through another JSON conversion. For example, filtering
`.txtnav@html` out of `dingdianzww.org`:

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON decoded, the actual positive is `dingdianzww\.org`. `@` is the Ikan rule separator, written directly
`@` is sufficient; do not write `\@`, which is not a legal conversion JSON.

## Difference between List and String

- list field.
- The value field returns multiple strings.
- When an internal call requires a single string, the multiple value is connected in two spaces.
- Do not rely on JS to automatically turn the element object to JSON. The HTML node that crosses the JS boundary is expressed in a string of HTML.
