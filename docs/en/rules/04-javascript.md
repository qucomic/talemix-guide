# JavaScript

JavaScript is used for calculations, dynamic addresses, signatures, data integers and custom bytes that cannot be expressed by the selector. The current mobile end uses the QuickJS running rule script.

## Basic

```javascript
@js:
(() => {
  return result.trim();
})()
```

Step code:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

JS rules can be returned:

- `string` / `number` / `boolean`
- `null`
- JSON Object
- Array (includes the above values)
- Promise, including results of `async` IIFE

Address fields (including addresses of `recommendUrl` and `recommendFeed.nextRequest` JS) only accept URL strings, requested objects, or `null`. It was found that `discoverUrl` JS can return strings, lists, or requested objects. Comic `contentItems` returns pictures URL or structured objects by page. The alternate drawing bed on the same page is in the `lines` array of objects on the same page and is presented in full.[Comic-photo lines and drawings](06-images-and-transforms.md#manga-image-lines). Video `contentItems` can return URL or[Video resource objects and their arrays](01-fields.md#video-resources)。

## Keep Global Variables

The following variables are updated before each implementation:

| Variables | Meaning |
| --- | --- |
| `result` | Current input. The address rule is usually an upstream result; the take-up rule is the current response or current chain value. |
| `lastResult` | Outcomes of the upstream phase. For example, the body text can be analysed to preserve the chapter entry. |
| `baseUrl` | Current page full address. |
| `host` | Rule `host`. |
| `page` | Current page number, starting with 1. |
| `pageSize` | Current page size in context. |
| `cookie` | Rule Cookie context. |
| `keyword` | Search words; the non-search stage is usually an empty string. |

Note:

- JS `keyword`, `page`, `result`, not `$keyword`, `$page`, `$result`.
- Do not self-cover these reservations as a permanent global state, and they will be updated before the next implementation.
- The type `result` depends on the location of the execution, which may be a string, JSON, array or byte array. If you need to use `Array.isArray(result)` or `typeof result` first.

## Chain JS and Independence JS

### Chained JS: Value-by-value execution

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS First get a photo URL list, JS executes each URL once, each time `result` is a single string.

### Independent JS: Self-Acquisition List

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

At this point, JS executes only once, `result` is the entire current page response.

### JS continues to parse after

The old version of the rules allows for the addition of JSONPath, CSS or XPath after JS. The new version also retains this multi-stage implementation:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

This is not a `@json:` as JavaScript. The engine will start with the JS in front, then the return value.
Next stage `result`. JS must therefore return the string, object or list that the successor can read.

## Selector API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Back |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

These APIs are walky and must be `await`. Error:

```javascript
const title = css(result, ".title@text").join("");
```

Correctly:

```javascript
const title = (await css(result, ".title@text")).join("");
```

## HTTP API

```javascript
const text = await http.get("/api/data");
const text2 = await http.post("/api/search", {q: keyword}, {Referer: host});
const response = await http.request({
  url: "/api/data",
  method: "GET",
  headers: {Referer: host},
  encoding: "gbk"
});
const bytes = await httpByte("/binary/file", {Referer: host});
```

API for detailed return values [Addresses and Requests](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` is performed once in the initialization of a rule enforcement session, suitable for public functions:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Other fields are called directly:

```javascript
@js:normalizeTitle(result)
```

Have agreed:

- `loadJs` defines only functions and necessary constants and does not send requests related to the current page at the initialization stage.
- Shared global variables are only visible in the same visible rule stream/session, and different rules do not share JS global objects.
- Searches, discovers and details of the work each have a managed session; the catalogue of the work and the body of the work share the same work stream.
- The session is released after departure from the corresponding process and cannot be considered a permanent database.

## CryptoJS

Two options are available:

```json
"useCryptoJS": true
```

or use `CryptoJS` directly in the rules. Common usage:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Standard AES - CBC / ECB for comic pictures decryption, does not recommend manual transmission of a large number of bytes across the bridge in JS, please use [Original AES Image Transformation](06-images-and-transforms.md#aes-images)。

## Named JS Image Processor

This is a special byte bytes change agreement for pictures, not an ordinary selectioner JS. Defines a named function in `loadJs`:

```javascript
function decodeImage(context) {
  const bytes = new Uint8Array(context.bytes);
  // 按站点算法修改 bytes
  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

`contentItems` returns function names and parameters only:

```javascript
img@data-src@js:({
  url: result,
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {version: 1}
  }
})
```

I'll see you at the end of the deal. [Name JavaScript Image Transformation](06-images-and-transforms.md#named-javascript-image-transforms)。

## Security and resource constraints

- The default JS executes about 5 seconds of overtime. The run will be terminated after the time has elapsed and will not continue running in the background.
- There is an upper limit on the number of memory, stacks, bridges and uncompleted Promise calls.
- No system reading capability is provided.
- Imports of relative, absolute, `file:`, HTTP / HTTPS and dynamic external modules are prohibited.
- Do not rely on a timer or exit from the current Promise backstage task.

## Common JS Errors

### `ReferenceError: content is not defined`

Variables are valid only in blocks where they are declared:

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

```javascript
// 正确
let content;
if (title) {
  content = await css(result, "a@href");
} else {
  content = await css(result, "html");
}
return content;
```

### `TypeError: not a function`

Usually:

- No `await css(...)`;
- Calls functions not defined in `loadJs`;
- Consider the bytes returned by `httpByte` as objects of `{bytes: ...}`.

### `Unexpected token '<'`

The JS source code is not usually `<`, but the HTML response is transmitted to `JSON.parse`. Check first whether HTTP is in a state, what the response is and whether the validated/logged-in page is redirected.
