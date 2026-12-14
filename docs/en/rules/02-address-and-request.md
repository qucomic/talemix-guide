# Addresses and requests

The address rules are used in `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` and part of the page break. Its task is not just to return to a URL, but also to describe method, headers, body and code.

## Normal URL templates

The simplest address is a string:

```text
/search?q=$keyword&page=$page
```

Supported template variables:

| Recommended | Compatibility | Meaning |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Search Words |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Current page number, starting with 1 |
| `$pageSize` | `${pageSize}` | Page size context, the current rule stream is usually 20 |
| `$result` | `${result}` | upstream results, e.g., details or chapter addresses |
| `$lastResult` | `${lastResult}` | Address template corresponds to upstream results |
| `$host` | `${host}`、`{{host}}` | Rule `host` |
| `$baseUrl` | `${baseUrl}` | Current Page Address |

Template is replaced only once. If `keyword` is a string `$page`, it will not be replaced as a page number variable.

### Relative URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` parsing the current domain name.
- `../page/2.html` Parsed relative to the current page directory.
- `//cdn...` is the relative address of the protocol, and the photographic resources will be unified according to HTTPS; the page address suggests a complete text of `https://`.

## Structured Requested Object

**Recommended **Recommended to return to object when POST, header or code is required:

```javascript
@js:
(() => {
  return {
    url: "/api/search",
    method: "post",
    headers: {
      "Referer": host,
      "X-Requested-With": "XMLHttpRequest"
    },
    body: {
      keyword: keyword,
      page: page
    },
    requestEncoding: "utf-8",
    responseEncoding: "utf-8"
  };
})()
```

| Properties | Type | Annotations |
| --- | --- | --- |
| `url` | String | It will be filled. It can be relative URL. |
| `method` | String | Default `GET`, which is converted to uppercase. |
| `headers` | Subject | The key value will be converted to a string, and the header name will be handled by case-by-case. |
| `body` | Spring/Object/ List/ JSON | Request body. Strings are sent by text, other values are used as JSON Data preservation. |
| `requestEncoding` | String | URL/ Request Encoding, Support UTFAnd... GBK Series. |
| `encoding` | String | ** Old version compatible **: `requestEncoding` aliases, which do not amount to a response decode. |
| `responseEncoding` | String | Forced response to text decode, e. g. `gbk`. |
| `skip` | Bool | `true` indicates that the current request has been significantly bypassed. |

JavaScript returned string URL or object is no longer to be replaced with `$page` / `${keyword}` template. The template string should be used directly in JS to calculate:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Static JSON Requested object

Do not need JavaScript or write a string of JSON in the address field:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

The string in Static JSON will be returned to the executive legacy template replacement; JS returns the object.

## Skip Request

The following return values create a "jump request":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

Empty rule `""` does not mean exactly the same as returning `null`: a blank field usually means a default address using the process; a visible rule `null` means that a request is not sent.

## GBK Requests and responses

```javascript
@js:
({
  url: `/search.php?key=${keyword}`,
  method: "post",
  body: { searchkey: keyword },
  requestEncoding: "gbk",
  responseEncoding: "gbk"
})
```

- `requestEncoding: "gbk"` For Chinese URL parameter and request encoding.
- The object body under GBK will be sent by `application/x-www-form-urlencoded; charset=gbk`.
- `responseEncoding: "gbk"` is used to respond to decoding. Applications that are not filled out refer to HTTP charset, HTML / XML charset declaration, UTF - 8 validity, last attempt GBK.
- ** The old version `encoding: "gbk"` only maps the request code**. If the response must also be GBK, write `responseEncoding` clearly.

<a name="webview-mode"></a>
## WebView Mode

Rule top level:

```json
"fetchMode": "webview"
```

This mode uses a visual browser session to load the page and return to the rendering HTMLThat's what I need. JavaScript Rendering, Login Cookie or Site Validation GET page.

Binding:

- Only GET navigation is supported.
- Could not close temporary folder: %s
- Not sneak back to HTTP when WebView cannot express POST because it will lose the validated browser session.
- Do not write `@webview:`. The current address assessor expressly rejects prefixes of `@webview:`, `@web:`, `@http:` and `@hetu:`.

## Cookie & Login Session

- HTTP responding `Set-Cookie` will enter the rule session.
- Cookie is separated by rules, domain names, paths and Secure and does not send unrelated domain names.
- WebView Sessions keep the browser Cookie and authentication status.
- The `http.*` in JS also passes through the same controlled request level and is not an independent inactive network.

<a name="javascript-requests"></a>
## JS Central Request

```javascript
const text = await http.get("/api/list");
const posted = await http.post("/api/search", { q: keyword }, {
  "X-Requested-With": "XMLHttpRequest"
});
const response = await http.request({
  url: "/api/detail",
  method: "GET",
  headers: { "Referer": host },
  encoding: "gbk"
});
```

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` returns the response text.
- `http.request(options)` returns `{status, url, headers, body, bytes}`.
- `httpByte(url, headers)` returns byte arrays. Standard rules do not use it to process pictures. Image decryption should be used [Structured Image Transformation](06-images-and-transforms.md)。

## Common Errors

- `url` Unquoted: `var url = https://...` is not legal JS and should be written `var url = "https://..."`.
- Make the Markdown link a URL: `[https://a.com](https://a.com)` not valid `host`; only `https://a.com` must be retained.
- In JS `$keyword`: JS variable `keyword`, `$keyword` is only a normal address template.
- The address code. `@js:` Source URL: This usually indicates that the field does not enter the address assessment process or that the page selector is erroneously written to the address field.
