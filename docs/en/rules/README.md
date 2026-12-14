# Rule manual

[Home](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

The rule is a JSON object. It does not save content, but instead saves the method of obtaining content: address, request mode, list nodes, field selection, page break links and necessary JavaScript.

## Four phases from page to content

| Phase | Address Fields | List Fields | Key Output |
| --- | --- | --- | --- |
| Search | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Found | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Short play recommendation. | `recommendUrl` | `recommendFeed.list` or `discoverList` | Productions, dramas and distribution sources |
| Contents | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Text | `contentUrl` | No separate list field | `contentItems` |

The results of the previous phase will be input into the later phase:

- Search/discovery `*Result` Usually the details of the work are the addresses. `itemOpenMode: "directContent"` , or a direct chapter address or media link.
- The directory phase can be used for this address in `chapterUrl`; leave blank `chapterUrl` requests it directly.
- `chapterResult` is the result of a chapter that is dissected by each chapter node and can be an address, an ID or a structured string for use by `contentUrl`.
- `chapterPayload` The original text data that has returned with the directory response can be extracted from the current chapter node.
- If `chapterPayload` is valid, TaleMix skips the content request and parses it with `contentItems`. Otherwise it uses `contentUrl` for the content request, or `chapterResult` directly if that field is empty.

## Three types of rule expression

### 1. Address rules

returns URL, or skips or skips requests in the words `searchUrl`, `chapterUrl`, `contentUrl`.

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

For more details. [Address and request rules](02-address-and-request.md)。

### Rules for extracting elements

Returns elements or a list of JSON nodes in list fields such as `searchList`, `discoverList`, `chapterList`.

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Value-taking rules

Returns text, attributes, HTML, URL, list or structured object in the words `searchName`, `chapterResult`, `contentItems`.

```text
.title@text
a@href
#content@html
$.data.name
```

For more details. [Selector & & Values](03-selectors-and-values.md)。

## The Chooser is relative to who executes it.

- `searchList` / `discoverList` / `chapterList` responded to implementation as a whole.
- `searchName`, `searchAuthor`, `searchResult`, etc., are currently performing `searchList` elements.
- `discover*` fields are executed relative to the current `discoverList` element.
- `chapterName`, `chapterResult`, `chapterPayload`, `chapterLock`, as opposed to the current `chapterList` element execution; `chapterResult` and `chapterPayload`, at least one completed.
- `contentItems` Respond to execution in relation to the text; where there is `chapterPayload`, in relation to the results.
- Select the value of `@js:` in the rear chain of the selectr to be executed separately for each value returned at the previous stage.

## Learning route

- Just start writing the rules:[Field Dictionary](01-fields.md) → [Selector](03-selectors-and-values.md) → [Full Example](07-examples.md)。
- The song, podcast, or audio book:[Audio Play Resource](01-fields.md#audio-playback)。
- Short video, preview or full play:[The short play recommendation.](11-short-drama-recommendations.md)。
- POST, header or GBK required:[Addresses and Requests](02-address-and-request.md)。
- Calculates, decrypts or API assembly is required:[JavaScript Rule](04-javascript.md)。
- The search/catalogue/ body text has the following page:[Page Break Session](05-pagination-and-session.md)。
- Comic pictures need to referer or AES decrypt:[Pictures and Transformations](06-images-and-transforms.md)。
- There are many drawing beds or different drawings on the same page:[Comic-photo lines and drawings](06-images-and-transforms.md#manga-image-lines)。
- _Other Organiser[Frequent Errors and Quest](08-troubleshooting.md)。

## Recommended and Compatible

The document uses two labels:

- ** Recommended**: Clarity of the current typology rule engine, e.g., structured object, structured object.
- ** The old version is compatible **: The writing retained for the import of the old rule ESO/Ikan, e. g. `@headers{...}` image suffix, `searchKey`, `searchPage`. The new rule can be used, but it is not recommended to continue expanding these string protocols.


## Login and access requests

Source to login: Read [Harmonize authentication configuration](09-authentication.md). The new rule uses `auth`; the authentication code web site can use `webview` + `cookieMode: "all"` to declare which operations require login by `requiredFor`. The actual proof is to keep it independently on the client side, chapter `chapterLock` maintains the original syntax.


Backup Domain Configuration See [backupHosts: co-location and authentication restrictions](10-backup-hosts.md)。
