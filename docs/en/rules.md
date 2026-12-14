# Rule guide

[Home](README.md) · **Language** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

A rule describes how TaleMix finds and reads content from a source. This guide covers the main fields, testing workflow, and common failure cases.

## Import and test

Open Settings, then Rule management. Use Import to select a JSON file. You can also paste JSON in the import dialog. Import the example bundle, enable the rule you want, and try it in Rule debugging before editing it.

A JSON file can contain one rule object or an array of rule objects. Give each rule a unique identifier and a readable name. Test search and discovery independently, then check chapters and content in that order.

## Rule fields and content flow

Use a stable identifier, a display name, a source URL, and a content type. Enable search and discovery separately. The field names below are literal JSON keys.

Search and discovery produce a title and a result address. The address opens the detail page by default. Chapter rules turn that page into chapter links. Content rules turn a chapter response into text, images, or playable media.

If the chapter request field is empty, the engine can use the selected work address. If the content request field is empty, the engine can use the selected chapter address. For a single playable item, direct-content mode can skip the chapter list.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Addresses and requests

An address can be absolute or relative to the source. The engine resolves relative results in the context of the response that produced them. Build queries with the keyword and page variables. Add a discovery entry and confirm that its selection opens the expected URL.

Use a request object when an endpoint needs an HTTP method, headers, or a body beyond a simple URL. Keep request and response encodings separate when an older source requires them. Check the final URL and status in Rule debugging.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Selectors and values

Use CSS to match HTML lists and extract text or attributes. Field selectors run against each result node, so a selector that works against a whole page may produce nothing inside an item. XPath and JSONPath are also supported for appropriate response types.

Check that title and result selectors return values for the same item. Text, links, and images have different extractors. For JSON responses, inspect the real structure before writing a path.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## JavaScript processing

Use JavaScript when a request or an extracted value needs a transformation that selectors cannot express. Test the selector first, then add the smallest transformation needed. Return a value of the type expected by the receiving field.

Shared helpers can be declared in the session script. Keep their input explicit and keep credentials out of scripts and examples. A field transform can receive the current extracted value.

```text
loadJs
.title@text@js:String(result).trim()
```

## Pagination and sessions

Next-page fields should return an actual next address from the current response. Stop when the address is empty. Test the first two pages and the last page to catch duplicate results, a repeated cursor, or a link that returns to the first page.

Keep session-dependent steps in the same rule flow. If a result works only after reopening a browser, check whether the requests need the same rule session and whether the source requires sign-in.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Novels, manga, video and audio

A novel rule returns readable text. A manga rule returns image URLs or image resource objects. The reader keeps the order returned by the rule, so check page order before adding pagination or image transforms.

Video and audio rules can return a playable media URL or a supported resource object. A web page that embeds a player and a playable media file are different outputs. Check the media request, format, and any required headers in the player.

An image resource can specify a URL and headers. Add an image transformation only when the source requires it and the client supports that transform. Start with a working plain image rule before enabling additional processing.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## Site authentication

A rule can describe a site’s sign-in method. The authentication object defines the method and where it applies. The end user enters credentials through the app’s rule sign-in flow.

Keep passwords, session cookies, and access tokens out of shared JSON. Use explicit trusted HTTPS origins for authenticated requests and test the sign-in flow against a service you administer.

```text
auth.version
auth.entries
auth.inject
```

## Backup hosts

Set a backup host only when it serves the same source structure. Verify its URLs, selectors, and media responses separately. Keep sign-in and origin restrictions scoped to the endpoints they were designed for.

```text
backupHosts
```

## Short-drama recommendations

Short-drama recommendations use a video rule. Set the recommendation entry address and map the feed items. A dedicated feed can map previews, episode lists, and a cursor; a simpler rule can reuse discovery fields when their output matches the feed.

```text
recommendUrl
recommendFeed
```

## Troubleshooting

Start with the first failing stage. Check request URL and status, then verify the list selector, item fields, and final content selector. Compare a successful item with a failing one using saved sample responses.

For empty results, check whether the server returned a login page, an error page, or a different response format. A successful HTTP status does not guarantee the response contains content.

When sharing a bug report, include the app version, content type, failed stage, and a minimal rule or redacted response. Remove private addresses and credentials.

## Downloadable examples

These sample rules use CSS selectors and simple HTML fixtures. Read the JSON for each content type, or import the combined bundle.

[All four examples](../../rule_example/all.json) · [Novel](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json)

The bundled rules target the local demo server. When hosting this site, set the public base URL at build time to generate import files that point to your hosted fixtures.
