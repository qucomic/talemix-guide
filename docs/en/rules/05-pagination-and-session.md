# Pagination and sessions

The rules have four different pages: a search break, a discovery break, a chapter table of contents page and a page break for the main part of the same chapter. They are not exactly the same type of input, trigger and stop conditions.

## Search Pages

### Mode I: `searchUrl` Take your own `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` If `searchUrl` contains `$page` or `searchPage`, the engine will reassess `searchUrl` when the user requests the next page.

### Mode 2: Take the next page from the current response

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Responds to the current page when it looks like the CSS / XPath / JSONPath / JS rule. The relative link is `baseUrl` as the current search page:

```html
<a class="next" href="page-2.html">下一页</a>
```

The current page is `https://example.com/search/index.html` and the next page is `https://example.com/search/page-2.html`.

If the Selector returns multiple values, the engine will only use the first non-empty URL. The Selector should precisely hit the next page and not hit links such as the previous page at the same time.

The `@js:` of `searchNextUrl` belongs to the page extraction rule. The next page URL string should be returned and the requested object should not be returned.

### Mode three: `searchNextUrl` is the template

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

When it does not look like a selector, do it by an address template.

## Discovery page break

The page break was found to be similar to the search page:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` Empty and Current Category URL Ham `$page` / `searchPage` / `{{page}}` , re-evaluate the classification on the next page URL。
- `discoverNextUrl` is extracted from the current found response when the selection is made.
- The structured first page request can be POST, and the next page can still be converted to GET with links from the page.
- The `@js:` of `discoverNextUrl` should return the URL string and not return the requested object.

## `@js:` Classes found

`discoverUrl` When starting with `@js:`, you will first execute JS, then convert the return value into a list of categories, and then resolve it by lgacy `::`:

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

Allow return:

- A single string;
- (a) A nested list of strings/objects;
- (a) Structured object of the request (the requested value will be saved as a category);
- `null` indicates that there is no classification.

The wrong old act is to split the source code by `::` before executing JS. The current classifier first checks `@@DiscoverRule:`, then starts with `@js:`, and lastly leaves the legacy string.

## The new edition found waterfalls, `@@DiscoverRule:`.

Generate combination addresses with multi-line filters:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

The waterfall address expression can be used:

- `host`: Ruled domain name;
- `rules`: `{name,key,option,value}` currently selected for each line;
- `values.筛选键`: Press `key` to read the currently selected value of the line, e. g.
  `values.area`、`values.year`；
- `params`: List of parameters like `key=value`.

You can also return a string of URL or a person with a request of `url` / `headers`. The waterfall configuration of JSON is `rules`, also compatible with aliases `list`.

Waterfall current expression can use a dynamic page number directly. Application will keep page break expression when actually sending a request
Based on the current page, the pages of GET URL and POST body can be automatically turned over:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

The following page breaks are supported:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Limited algorithms also support integers, brackets and `+ - * / %` and do not enforce arbitrary JavaScript.

For example, the POST JSON interface starting from 0 and using offsets:

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` when left blank, the current application will be used as long as the combo request contains a page break expression
Grouping and filtering groups generate a complete request for the next page. If the web site returns the next link by responding, or the next page
Algorithms cannot be described in page number expression and are then filled in `discoverNextUrl`; they still have higher priority when they are not empty.

### Group Group Filter

When the first-level channels, such as movies, TV shows, animations, etc., need to be screened independently, they will be on the top floor.
For `rules` read `groups`. Each subgroup has its own `rules`:

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

Grouping expressions may be used in addition to `host`, `rules`, `params`:

- `group.id`: Stabilization of the current level I channel;
- `group.name`: The current level I channel displays the name;
- `group.path`: Channel path in the example;
- `group.自定义字段`: Strings or numerical fields in clusters of objects other than `rules` / `list`.

When the site uses fixed position parameters instead of query parameters, the selected value can be selected by `values.筛选键`
_Other Organiser

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Apply to show channel one in the first row, only the filter line of the current channel, and keep each one separately
Channel last selected combination. The original single grouping of `rules` at the top level continues to be compatible.

## The short play recommends renewal.

Only `recommendUrl` is configured to continue with `discoverNextUrl`, which can use the entry break template when it is empty. When configured `recommendFeed`, the next request is generated by an independent `nextRequest` and only the first request is made when it is empty. [The short play recommends renewal.](11-short-drama-recommendations.md#recommendation-pagination)。

## Chapter Catalogue Page Break

```json
"chapterNextUrl": ".right>a@href"
```

Directory loading process:

1. Page 1.
2. Parsing and adding the current page chapter immediately.
3. Notify UI of the list of pages loaded and current sections.
4. Use `chapterNextUrl` to find the next page from the current page.
5. As long as the next page is not empty and has not been visited, it will continue.

** The list of chapters does not have a fixed limit of 20 pages**. It stops the cycle by visiting the URL collection and is heavy by chapter URL.

If each page of the site and between pages returns by " the last chapter before " , set up:

```json
"chapterSourceOrder": "desc"
```

The application will retain the order of origin in the loading and convert the entire directory to the new standard reading order after loading.
`@css:...@[-1:0]` Reverts only one selection in one page and does not express a complete cross-page reordering of the directory.

`chapterNextUrl` can also be an address template:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

But if the site returns duplicates of any page number to a different URL on the last page, the pure `$page` template does not automatically know when it ends. Priority is given to the real " Next Page " link.

When `chapterNextUrl` is CSS, XPath, JSONPath or `@js:`, it responds to the current table of contents page; the relative link is parsed with the current directory page address at `baseUrl`. Only the first non-empty URL is used when multiple values are returned.

## Part of the text

Website for “chapters divided into 1_2.html, 1_3.html”:

The normal page allows you to read the next page directly from CSS:

```json
"contentNextUrl": "a.next@href"
```

JavaScript needs to be judged according to the link text or page structure:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS, XPath, JSONPath and `@js:` are all responding to the current text break. Relative links are deciphered with the current page break address `baseUrl`; if multiple values are returned, the first non-empty URL is used. Here JS `result` is HTML, `baseUrl` is the current page break and `page` is the number of the page to be requested.

Current conditions of protection:

- `contentNextUrl` Stops when returning `null` / empty string;
- Next page URL stops at the same time as the current page URL;
- New page `contentItems` to stop when it is empty;
- ** The current maximum of 20 pages read in the main part of the same chapter.** This is the maximum protection limit for the main part of the chapter, not the page limit for the chapter directory.

## Page Break Looping

Search and Discovery Stream records the requested signature, which includes method, URL and body. If the next page produces identical requests, `paginationCycle` will be reported instead of an unlimited retry.

The directory page stops the cycle with access to URL. The page break must really create the next page address.

## `result` and `lastResult`

Principle of Understanding:

- **Address rule**: `result` is usually the result of a previous phase URL.
- ** Parsing rule**: `result` is the single value of the current response, the current list node or the top of the chain.
- `lastResult` Retain upstream process results so that the current rules even if `result` Change it to HTML/ Subnode, upstream address still available.

For example, the chapter pages may contain both "read immediately" content and the next level of link, and `contentItems` can select the current `result` or `lastResult` from the page.

## JS Session Range

- `loadJs` is performed once at initial session.
- Before each rule is implemented, the global variable will be updated.
- A directory of works can be loaded and the body can be loaded to share visible workflow sessions, so the global variables set by the JS can be used by the subsequent JS.
- Different rules and simultaneous processes do not share global objects.
- The session will be destroyed when you leave the corresponding process. Do not save the permanent login information with a JS global variable. The login session should be managed by Cookie session.
