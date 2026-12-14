# Troubleshooting

The error of the rule should be checked at the implementation stage, rather than being repeatedly re-chosen when “failure to load” is observed. A data chain is usually:

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## Five tests first.

1. `host` is pure URL, not the Markdown link.
2. The address request eventually reaches the expected page and is re-directed to login, authenticate or 404 pages.
3. `*List` Whether or not to find nodes.
4. In a single node, `*Name` and `*Result` are not empty. Engines will discard names or items of URL that are empty.
5. Whether a relative URL should be relative to the current page, rather than a simple string spelled `host`.

## Found classification displaying JS source code or `${theme.name}`

The reason is usually `discoverUrl` not to enter JS enforcement first, or the rules do not really start with `@js:`.

Inspection:

- Whether there is only a gap before `@js:`;
- Whether it is wrongly written as `@js` / `@JS ` / full-angle imprint;
- JS ultimately returns `频道::分类::URL` string or list;
- Whether undefined `theme` is being used wrongly in a string.

The current order of classification is: `@@DiscoverRule:` → at the beginning `@js:` → legacy `::`.

## `FormatException: Unexpected character ... (async() => {`

This means that JavaScript source code is sent to JSON solver instead of JS running time.

Common causes:

- Fields do not support JS but simply release JS source code;
- It should be written in `@js:` without a prefix.
- The caller again stringes/resolves the object to which JS returned.

## `Converting object to an encodable object failed: Instance of 'Element'`

Means that HTML,`Element` objects are sent directly to the JSON boundary. Crossing the JS boundary should pass strings, arrays or JSON objects without the Dart/HTML DOM objects.

Priority use:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

or before JS `@text` / `@html` / `@outerHtml` / `@href` Turns a node into a string.

## `ReferenceError: 'xxx' is not defined`

Check JS domain first:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Moves the variable declaration outside of `if`. If a function does not exist, check that `loadJs` is successfully initialized and that the function name is consistent.

## `TypeError: not a function`

Common causes:

- Forget `await css(...)`, call Promise `.join()` / `.map()`;
- Call the undefined `loadJs` function;
- Consider the arrays returned by `httpByte` as objects of `{bytes}`;
- `result` of the chain JS is a single string, for which only array-based business functions are called.

## `SyntaxError: unexpected token '<'`

Commonly:

```javascript
JSON.parse(result)
```

However, `result` is actually the wrong page/entry page at the beginning of `<!DOCTYPE html>`. Checking requests URL, HTTP, Cookie, Referer, User-Agent and `fetchMode`.

## HTTP 404. It's in the address. `%40js%3A...`.

This means that an entire paragraph `@js:` is used as a URL string and is coded URL.

Inspection:

- JS is written in address field (e. g.) `contentNextUrl`) instead of the normal attribute field;
- Whether it really starts with `@js:`;
- Whether or not to use the new rule engine version that already supports the address JS.

## The list does not match, but the old version does.

For example:

```text
.newbook_list&&.articlegeneral
```

Current support for `&&` combined. If there is no result:

1. Checks whether the current response really contains both of these nodes.
2. Checks if you get a desktop page and the rules are a mobile version selector, or vice versa.
3. Check User-Agent, Cookie and the final URL.
4. Separately tested `.newbook_list` and `.articlegeneral`.

## There are list nodes, but the page still says no content

The list of works requires `name` and `result` to be effective at the same time; the chapter requires `chapterName`, and `chapterResult` or `chapterPayload` has at least one validity.

Single test:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

The list is the same.

## `chapterUrl` There's no chapter left.

`chapterUrl` If you leave a space, you will normally inherit the details of your work.

- `searchResult` / `discoverResult` does not point to the table of contents page;
- `chapterList` is the wrong page structure;
- Chapter API or another URL at which time `chapterUrl` is required;
- Page requires WebView rendering or login sessions.

## The directory page is always loaded

The directory will continue as long as `chapterNextUrl` returns the new unvisited URL. If a pure `$page` template is used, the server returns a duplicate page for super-large numbers, URL has been different and the engine cannot be judged to be over by URL.

Suggests a real link from the page to the next page:

```json
"chapterNextUrl": ".next@href"
```

Last page does not stop naturally at `.next`.

## `paginationCycle`

The method + URL + body is exactly the same as the requested page. Checks whether `$page` is actually involved in URL / body calculation, or whether the next page selector is wrong about the current page link.

## Request timeout, return details page more successful

Timeout is a failed request, not a rule-based grammatical error. Clicking across pages and details must use the same rule session and retryable chapter content provider.

The author of the rule should still examine:

- (b) Whether the site is limited in speed;
- Whether Referer/Cookie/User-Agent is retained in the cross-chapter request;
- JS has no waiting or unlimited cycle for more than five seconds.

## Chinese Spectrum

Discrepancies occurred during the response decodering phase, not related to CSS / XPath.

Order of processing:

1. Check HTTP `Content-Type` charset.
2. Check HTML `<meta charset="gbk">` or XML Encoding.
3. Explicitly write `responseEncoding: "gbk"` in the structured request.
4. If the search word is also GBK, write `requestEncoding: "gbk"`.

Do not just write legacy `encoding: "gbk"` but assume that the response must be decoded by GBK; it is a request code aliases.

## Picture Show Load Failed

Three levels of inspection:

1. URL Extract: `contentItems` Return correctly URL or `{url,...}`.
2. Photo request: Whether Referer, User-Agent, Cookie, HTTP is needed or not.
3. Processing/ Decoding: Whether normal bytes are really pictures; Whether AES key/ iv/ Mode/ padding is correct; Whether the name JS returns valid bytes and MIME.

### `Bad GBK encoding 0x...`

This is not a grammatical error of AES, but the secret text enters the text decode before decryption. After using structured `{url, transform}`, the image solver requests a binary response. See full check. [Picture request and change](06-images-and-transforms.md)。

### AES cannot be shown after

- Key UTF-8 text or hex/base64?
- Key decoded 16/24/32 bytes?
- CBC IV is 16 bytes?
- Station PKCS7 or nothing?
- Does the secret text contain a custom head/prefix that needs to be deleted? If it needs to be handled before the definition is defined, it should be named JS.

## WebView Not supported POST /body

This is a clear constraint, not a network problem. `fetchMode: webview` only supports GET navigation. If a search must be POST, it needs:

- Replace the entire rule with `fetchMode: http` and meet the site through HTTP Cookie/request header; or
- Use site GET to search for access.

Do not use `@webview:` to try to switch a single address, the prefix is not supported.

## How to judge whether it's a rule or a station?

- The same URL cannot be accessed under the current User-Agent/Cookie: address the website/network/certification first.
- The request was successful and the response was targeted, but `*List` was empty: the selection is a question.
- `*List` has elements, but all items have been discarded: `*Name` or `*Result`.
- The whole section of the address is the JS or `%40js`: the address assessment phase is problematic.
- JS stock track points to `analyzer.js`: View JS line number, field, Promise and return type.
- Picture URL is accessible but the image decoded failed: check if it is encrypted, HTML fail-safe chain response or MIME error.
