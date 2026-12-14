# Kumpletong halimbawa ng panuntunan

Ang sumusunod ay isang halimbawa ng isang ganap na nai-ayos, na-angkat na JSON template. `example.com` ay isang pangalang domain, at ang isang pilidor ay isa ring istrakturang representasyon na dapat baguhin upang makuha ang tunay na nilalaman mula sa target na lugar.

## Halimbawa I: Hindi gaanong bagong tuntunin

```json
{
  "id": "guide-basic-novel",
  "name": "手册示例小说",
  "author": "Ikan",
  "host": "https://www.example.com",
  "contentType": 1,
  "enabled": true,
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword&page=$page",
  "searchNextUrl": "a.next@href",
  "searchList": ".book-list .book-item",
  "searchName": ".title>a@text",
  "searchCover": ".cover@src",
  "searchAuthor": ".author@text",
  "searchDescription": ".description@text",
  "searchResult": ".title>a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/list/$page\n分类::玄幻::/sort/1/$page\n排行::热门::/top/hot/$page",
  "discoverNextUrl": "a.next@href",
  "discoverList": ".book-list .book-item",
  "discoverName": ".title>a@text",
  "discoverCover": ".cover@src",
  "discoverAuthor": ".author@text",
  "discoverDescription": ".description@text",
  "discoverResult": ".title>a@href",
  "enableMultiRoads": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": "#content@text"
}
```

Pansinin:

- `chapterUrl` Left blanko, directory ay humihiling ng mga detalye ng pahina na makukuha sa `searchResult` / `discoverResult` .
- `contentUrl` ang umalis na nakabunso, `chapterResult` ang direktang humiling sa teksto.
- `searchNextUrl` / `discoverNextUrl` ang tunay na susunod na pag-uugnay ng pahina mula sa kasalukuyang tugon.

## Halimbawa II: POST + GBK + JavaScript Novel

```json
{
  "id": "guide-gbk-js-novel",
  "name": "手册示例 GBK 小说",
  "host": "https://www.example.com",
  "contentType": "novel",
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "useCryptoJS": true,
  "loadJs": "function cleanTitle(value) { return String(value).replace(/\\s+/g, ' ').trim(); }\nfunction requestSign(value) { return CryptoJS.MD5(value).toString(); }",
  "enableSearch": true,
  "searchUrl": "@js:\n(() => {\n  const ts = String(Date.now());\n  return {\n    url: '/modules/article/search.php',\n    method: 'post',\n    headers: {\n      'Referer': host,\n      'X-Sign': requestSign(keyword + ts)\n    },\n    body: {searchkey: keyword, page: page, ts: ts},\n    requestEncoding: 'gbk',\n    responseEncoding: 'gbk'\n  };\n})()",
  "searchList": ".searchresult>p",
  "searchName": "a@text@js:cleanTitle(result)",
  "searchAuthor": ".author>a@text",
  "searchResult": ">a:nth-child(1)@href",
  "enableDiscover": false,
  "chapterList": "#chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentNextUrl": "@js:\n(() => {\n  const links = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return links ? links[1] : null;\n})()",
  "contentItems": "#content@html"
}
```

Mga susing punto:

- Ang JS address na mga bagay ay nagtatangi ng `requestEncoding` mula `responseEncoding` sa parehong panahon.
- Ang `loadJs` na tungkulin ay itinuturok kapag ang sesyon ay sinimulan. ang iba pang JSs ay maaaring tuwirang tawagin.
- Ang `a@text@js:cleanTitle(result)` ay isang chain JS, na hiwalay na naglilinis ng bawat pamagat.
- Ang `result` ng `contentNextUrl` ay ang kasalukuyang pagbasag ng teksto ng HTML .

## Halimbawa tatlo: Pangkalahatang komiks at mga header ng larawan

```json
{
  "id": "guide-basic-manga",
  "name": "手册示例漫画",
  "host": "https://www.example.com",
  "contentType": 0,
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "enableSearch": true,
  "searchUrl": "/search?keyword=$keyword&page=$page",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "searchAuthor": ".author@text",
  "searchResult": "a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/manga/$page",
  "discoverList": ".manga-card",
  "discoverName": ".name@text",
  "discoverCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "discoverAuthor": ".author@text",
  "discoverResult": "a@href",
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterCover": "img.chapter-cover@src@js:({url: result, headers: {Referer: host}})",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1'\n  }\n})"
}
```

`searchCover` , `discoverCover` , `chapterCover` at `contentItems` ay gumagamit ng parehong `{url, headers}` format.Pabalat kinuha ang unang aktibong mapagkukunan; `contentItems` unang kinuha ang lahat `data-src` at pagkatapos ay bumalik sa bawat URL sa isang independiyenteng larawan bagay.

## Halimbawa apat: Katutubo AES - CBC Cartoon

```json
{
  "id": "guide-aes-manga",
  "name": "手册示例 AES 漫画",
  "host": "https://www.example.com",
  "contentType": "manga",
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": ".cover@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})",
  "searchResult": "a@href",
  "enableDiscover": false,
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-r-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 ...'\n  },\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    keyEncoding: 'utf8',\n    ivEncoding: 'utf8',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})"
}
```

Sa ganitong paraan:

- Ikapit ang iyong sariling mga download ng larawan;
- Pagtugon sa sapilitang pagpoproseso ng binaryo;
- Pagkakapit ng orihinal na pagpatay AES - CBC / PKCS7 ;
- Ang JS ay hindi naghahatid ng maraming lihim na teksto, ni naghahatid man ito ng maraming lihim na teksto `CryptoJS`.
- Ang parehong AES bagay ay maaaring gamitin kapuwa sa pabalat at sa katawang cartoon.

## Halimbawa lima: Naming JS byte

```json
{
  "id": "guide-custom-image-manga",
  "name": "手册示例自定义图片处理",
  "host": "https://www.example.com",
  "contentType": 0,
  "loadJs": "function decodeImage(context) {\n  const bytes = new Uint8Array(context.bytes);\n  const key = context.args.xorKey;\n  for (let i = 0; i < bytes.length; i++) {\n    bytes[i] = bytes[i] ^ key;\n  }\n  return {bytes: Array.from(bytes), mimeType: 'image/webp'};\n}",
  "enableSearch": false,
  "enableDiscover": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'js',\n    handler: 'decodeImage',\n    args: {xorKey: 23}\n  }\n})"
}
```

Ito'y isang metapora. tunay na mga tuntunin ang dapat... `decodeImage` na pumalit sa lugar na iyon ng aktuwal na pagbabago sa byte.

Ang pangalan ding JS cover ay tuwirang tumutukoy sa iisang handler, e.g.:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: {Referer: host},
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {xorKey: 23}
  }
})
```

`decodeImage` ay dapat bigyang kahulugan sa `loadJs` . Kapag ang koleksiyon ay ibinalik, `loadJs` ay muling-executed, ngunit ang global variable na nilikha sa isang pansamantalang batayan sa panahon ng search phase ay hindi na ibabalik, kaya ang kinakailangang parameter ay dapat ilagay sa `args` .

## Halimbawa VI: Pagtuklas ng daloy ng talon

`discoverUrl` na nilalaman sa bukid:

```javascript
@js:
({
  url: `${host}/booklist?${params.join("&")}`,
  headers: {Referer: host}
})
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
        {"option": "玄幻", "value": "1"},
        {"option": "都市", "value": "2"}
      ]
    },
    {
      "name": "状态",
      "key": "status",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "连载", "value": "1"},
        {"option": "完结", "value": "2"}
      ]
    }
  ]
}
```

Kapag ginamit noong JSON , ang mga break ng linya at double quota marks ay kailangang tama transposed; ang nabanggit ay maaaring direktang i-stat sa application multi-line rule editor.

## Pagiging simple sa masalimuot na kaayusan sa pagsulat

1. Isulat lamang `host + searchUrl + searchList + searchName + searchResult` , tiyakin na ang talaan ay matagumpay.
2. Idagdag ang pabalat, awtor, katayuan at profile.
3. Isulat ang 3 set ng `chapterList + chapterName + chapterResult` .
4. Isulat ang `contentItems` upang matiyak ang tagumpay ng isang-pahinang katawan.
5. Idagdag ang huling pahina, POST , GBK , JS, WebView o pagbabago ng imahe.

Ginagawa nitong mas madali na hatulan kung ang kahilingan, ang talaan o ang tuntunin sa larangan ay isang suliranin ng pagkakamali tuwing isang bagong variable ang ipinakilala.
