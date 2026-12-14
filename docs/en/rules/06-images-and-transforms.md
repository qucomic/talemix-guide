# Images and transforms

`discoverCover`, `searchCover`, `chapterCover` and comics `contentItems` use the same set of photo resource protocols. They can return to normal pictures URL or to structured picture resources. The structured resources will be shown separately by " Photo address", "Independent header of the picture" and "Bytes after downloading".

## Number of fields and results applied

| Fields | Results Usage |
| --- | --- |
| `discoverCover` | The first effective photo resource to discover a work at this time |
| `searchCover` | The first valid photo resource of the current search for works |
| `chapterCover` | First valid picture resource for the current chapter |
| Comics `contentItems` | All photo resources, return in the order according to the rule |

All four fields supported the following five forms:

1. Normal URL string;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Chain rules (e.g., `img@src@js:...`) will be executed separately for each selected result JavaScript♪ So one of them `result` It's single. URL. The cover field ultimately takes the first valid object, and the comic book text keeps all objects.

## Left/ Right Cover

Adding additional client support will allow one to return with `discoverCover`, `searchCover`, `chapterCover`
`{"compose": [左图, 右图]}` objects. The array is fixed to two positions, each receiving a picture URL,
Including independence `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`relative. URL Separate
Parsing with the current response address. The normal array still uses the original cover semantic of the value, and the list of comics is unchanged.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

Client 's local synthesis is transparent PNG, with left-to-right equals and equals shown in full and space. Centred when single-side loading failed
Show another one, both of which fail with the original biting chart. The collection and history save the complete resource description of both.
Images are used separately for existing caches; downloading processes supporting offline covers are saved to synthesize PNG. The protocol needs to include
A new client achieved by group cover is not supported by the old version.

## Processes

1. Picture fields extract pictures from the current work node, chapter node or text response URL.
2. Aligns the corresponding URL response page to the current field.
3. Apply `headers` for downloading original bytes using a picture object.
4. Downloads are explicitly processed by **binary** and are not coded for UTF-8/GBK text.
5. Enforcement `transform`: Untreated, Native Base64, Native AES or Named JS.
6. Decoding and displaying the handler bytes as a picture.

This order is important. Encrypted bytes are random binary. If you decoded by GBK or UTF-8 before AES, there will be `Bad GBK encoding 0x...` or data damage.

## Process Result Cache

The original response needs to be downloaded and the Base64, AES or named JS processing is performed when a picture with `transform` is shown for the first time. The final byte of a successful image goes into the shared memory cache and the photo disk cache, so that pages, search pages, detailed pages, chapter cover and comic book reading pages can be used again, without downloading the code again as a result of switching pages.

Cache keys contain rules ID, rule change time, `loadJs` content, and complete photographic resources (URL, headers, transform and args). Changes to rules or processes will automatically use the new cache keys. The result of the failed processing will not be cached, and the click on the retry will be rerequested. The "Clean Picture Cache" and "Clean All Caches" in application will clear this final picture cache simultaneously.

## Normal

```json
"contentItems": ".content-img@src"
```

CSS The final result of `contentItems` is a list of pictures when you return more than `src`.

The cover is in the same way:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Photo Independence Request Header

** Recommended: Structured object**

```javascript
.manga-img@src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  }
})
```

Chain JS executed separately for each `src`, at which time `result` was a single URL.

Object format:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** Old version compatibility: `@headers` string suffix**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

The new rule does not recommend the string agreement again, as the object is easier to validate and expand.

The same object can be used directly on the cover. For example, searching the cover requires an independent Refererer:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Native Base64 Decoding (Recommended)

If the responder returned from the photo address was not photo binary but not
`data:image/...;base64,` prefix Base64 text, use original `base64`
Convert. It decodes directly on the Dart level, does not start QJS and does not pass the entire picture across the JS bridge:

```javascript
$.id@js:
({
  url: `https://c2.2thewash.com/comic/${result}/cover.jpg`,
  headers: {
    "Referer": host
  },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

The text of the cartoon is written in the same way:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: { "Referer": host },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

`base64` will ignore the blank characters in the response text and accept the full Base64 data
URL. `outputMime` may be omitted, at which point the application will give priority to MIME of the data URL, followed by a decoded photo byte recognition format.

Do not write `decodeBase64Image` names for this resource again. The name JS is suitable for a custom byte algorithm, which simply Base64 decodes with it will produce obvious serialization and memory costs.

<a name="aes-images"></a>
## Original AES Decrypt (recommended)

Standard AES - CBC / ECB does not require CryptoJS and `httpByte`. Return:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  },
  transform: {
    type: "aes",
    mode: "cbc",
    key: "mysecret789",
    iv: "mysecret789",
    keyEncoding: "utf8",
    ivEncoding: "utf8",
    padding: "pkcs7",
    outputMime: "image/webp"
  }
})
```

### AES Parameters

| Parameters | Allow Values | Annotations |
| --- | --- | --- |
| `type` | `aes` | shall fill |
| `mode` | `cbc` / `ecb` | Default `cbc` |
| `key` | String | To be filled, decoded must be 16, 24 or 32 bytes |
| `iv` | String | CBC must be filled and decoded to 16 bytes; ECB may be omitted |
| `keyEncoding` | `utf8` / `hex` / `base64` | Default `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Default Follow `keyEncoding` |
| `padding` | `pkcs7` / `none` | Default `pkcs7` |
| `outputMime` | MIME String | Recommended for explicit writing `image/webp`, `image/jpeg` or `image/png` |

Note:

- The text length must be a multiple of AES block size (16 bytes).
- `pkcs7` validates and deletes the end of the pedding; keep/iv errors are often shown as pedding is invalid or declassified and is not a picture.
- Do not turn the secret string first, and do not let JS back the text.

### The entire JS generation list of pictures objects

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-r-src");
  return urls.map(url => ({
    url,
    headers: { Referer: host },
    transform: {
      type: "aes",
      mode: "cbc",
      key: "mysecret789",
      iv: "mysecret789",
      padding: "pkcs7",
      outputMime: "image/webp"
    }
  }));
})()
```

<a name="named-javascript-image-transforms"></a>
## Name JavaScript Image Transformation

Use only when native AES cannot be used to express site algorithms, such as bytes, version slices, XOR or multiple stages.

### 1. Define a name function in `loadJs`

```javascript
function decodeMangaImage(context) {
  const bytes = new Uint8Array(context.bytes);
  const key = context.args.xorKey;

  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = bytes[i] ^ key;
  }

  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

### 2. Picture field reference function name

```javascript
.content-img@data-src@js:
({
  url: result,
  headers: { Referer: host },
  transform: {
    type: "js",
    handler: "decodeMangaImage",
    args: { xorKey: 23 }
  }
})
```

`handler` must be a valid JavaScript identifier and a function must be found on `globalThis`. An entire JS source code cannot be written to `handler`.

The same `transform` object can be returned by `discoverCover`, `searchCover` or `chapterCover`, without the need for another cover syntax.

### `context` Parameters

| Fields | Contents |
| --- | --- |
| `context.url` | Current picture is absolute URL |
| `context.bytes` | Apply downloaded original bytes |
| `context.response.status` | HTTP Status code |
| `context.response.url` | Final response URL |
| `context.response.headers` | Reply Header Object |
| `context.response.mimeType` | Response MIME, probably `null` or not accurate |
| `context.args` | JSON Arguments in `transform.args` |

function returns:

- `Array<number>`, each number must be 0.255;
- `Uint8Array`；
- Data URL, e.g. `data:image/webp;base64,...`;
- `{bytes, mimeType}` or `{data, mimeType}`.

** Recommends return `{bytes: Array.from(bytes), mimeType: "image/webp"}`.**

Name image processor does not need to call `httpByte`. Network requests, request headers, binary transfers, failed retrying and caches are processed by application.

### Sessions and durability agreements

- `handler` must be defined in rule `loadJs`, not only in a temporary JS search or discovery.
- The dynamic configuration required for processing must be written to `transform.args`, rather than relying on global variables that are temporarily written at the search/discovery stage.
- Picture name JS uses a photo exclusive session, which does not repeat the discovery, search, details or text resolution session; the page switch does not release a working photo session in advance.
- The collection saves complete URL, heads and transforms; the old collection is still readable only when URL.
- Recreates the session to ensure that only the handler of `loadJs` and the durable `transform.args` are available, and that the temporary global state of the previous process is not guaranteed.

## Error crossword

### Spelling the "Second JS" string in `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

should read `{url, transform}` objects.

### Misunderstanding `httpByte` Return value

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

This means that encrypted binary is wrongly decoded as text. Structured pictures `transform` The binary response is mandatory, so please confirm:

- `contentType` is `0` / `manga`;
- `contentItems` actually returns `{url, transform}` instead of the result of the stringing of the object;
- Apply re-compiled/restarted, using new codes containing binary requests.

## Debug the order of recommendations for AES

1. Saves an original secret file returned by the server first.
2. Decrypt with the same key/ iv/mode/padding in the desktop tool to confirm that it can be valid PNG/JPEG/WebP.
3. `utf8`, `hex` or `base64` according to the key/iv real expression.
4. Check if photo requests require Referer/User-Agent/Cookie.
5. Finally check `outputMime`. MIME errors do not usually change decryption bytes, but affect decodement and caches.

<a name="manga-image-lines"></a>
## Comic-photo lines and drawings

Each of the comics `contentItems` still corresponds to one page. The same page can record the default picture on top of the page.
`line` and provide other lines in `lines`. No default pictures declared for `line` are used
`default`. Normal pictures URL and single resource objects continue to be valid.

```json
{
  "url": "https://cdn1.example.org/photos/123/01.jpg",
  "line": "cdn1",
  "headers": {"Referer": "https://example.org/"},
  "lines": [
    {"line": "cdn2", "url": "https://cdn2.example.org/photos/123/01.jpg"},
    {"line": "cdn3", "url": "https://cdn3.example.org/photos/123/01.jpg"},
    {"line": "cdn4", "url": "https://cdn4.example.org/photos/123/01.jpg"}
  ]
}
```

The backup resources are analysed separately by URL. The default `headers` or `transform` will follow the corresponding configuration of the default map.
`"headers": {}` Clear the head of the succession request, `"transform": null` Clear the image of the inheritance.
The same page uses a single line ID. The mobile side provides "more" on the top right corner of the reading page.

If the line does correspond to different drawings, then you can configure `mangaQualityLines` at the top of the rules:

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

The array uses the resource 's `line` value, in order of priority per page of requests. The resource for the selected slot is missing or
When all fails, the page returns to the default picture. Only configuration `lines` is required to provide mirrors for the same picture.
Offline downloads use the default resource per page.
