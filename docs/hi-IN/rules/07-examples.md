# नियमों के पूरे उदाहरण

निम्नलिखित एक पूरी तरह से संरचित, आयात योग्य JSON टेम्पलेट का एक उदाहरण है। `example.com` एक डोमेन नाम है, और एक चयनकर्ता भी एक प्रस्तुति संरचना है जिसे लक्ष्य साइट से वास्तविक सामग्री पर कब्जा करने के लिए संशोधित किया जाना चाहिए।

## उदाहरण I: न्यूनतम उपन्यास नियम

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

ध्यान दें:

- `chapterUrl` खाली छोड़ दें, निर्देशिका `searchResult` / `discoverResult` पर उपलब्ध पृष्ठ के विवरण का अनुरोध करती है।
- `contentUrl` ने रिक्त छोड़ दिया, `chapterResult` ने सीधे पाठ में अनुरोध किया।
- `searchNextUrl` / `discoverNextUrl` वर्तमान प्रतिक्रिया से वास्तविक अगले पृष्ठ लिंक लेता है।

## उदाहरण II: POST + GBK + JavaScript नोवेल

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

मुख्य बिंदु:

- JS एड्रेस ऑब्जेक्ट्स `requestEncoding` को उसी समय `responseEncoding` से अलग करते हैं।
- सत्र शुरू होने पर `loadJs` फ़ंक्शन को इंजेक्ट किया जाता है। अन्य JSs को सीधे बुलाया जा सकता है।
- `a@text@js:cleanTitle(result)` एक श्रृंखला जे एस है, जो प्रत्येक शीर्षक को अलग से साफ करता है।
- `contentNextUrl` का `result` HTML का वर्तमान टेक्स्ट ब्रेक है।

## उदाहरण तीन: जनरल कॉमिक्स और फोटो हेडर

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

`searchCover`, `discoverCover`, `chapterCover` और `contentItems` उसी `{url, headers}` प्रारूप का उपयोग करते हैं। कवर पहला सक्रिय संसाधन लेता है; `contentItems` पहले सभी `data-src` लेता है और फिर प्रत्येक URL को एक स्वतंत्र चित्र वस्तु में लौटा देता है।

## उदाहरण चार: मूल AES - CBC कार्टून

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

इस तरह:

- अपनी खुद की फोटो डाउनलोड करें;
- अनिवार्य द्विआधारी प्रसंस्करण का जवाब देना;
- मूल निष्पादन का अनुप्रयोग AES - CBC / PKCS7;
- जे एस गुप्त पाठ की बड़ी मात्रा में संचारित नहीं करता है, न ही `CryptoJS` करता है।
- उसी AES वस्तु को कवर और कार्टून शरीर दोनों पर इस्तेमाल किया जा सकता है।

## उदाहरण पांच: Naming JS bytes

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

यह एक रूपक है। वास्तविक नियमों को ... `decodeImage` वास्तविक बाइट परिवर्तन के साथ साइट को बदल देता है।

नाम JS कवर भी सीधे उसी हैंडलर को संदर्भित करता है, उदाहरण के लिए:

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

`decodeImage` को `loadJs` में परिभाषित किया जाना चाहिए। जब संग्रह बहाल हो जाता है, तो `loadJs` को फिर से निष्पादित किया जाएगा, लेकिन खोज चरण के दौरान अस्थायी आधार पर बनाए गए वैश्विक चर को बहाल नहीं किया जाएगा, इसलिए आवश्यक पैरामीटर को `args` में रखा जाना चाहिए।

## उदाहरण VI: Waterfall प्रवाह की खोज

`discoverUrl` फील्ड सामग्री:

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

जब JSON में उपयोग किया जाता है, तो लाइन ब्रेक और डबल कोटेशन मार्क्स को सही ढंग से ट्रांसपोज किया जाना चाहिए; उपरोक्त को सीधे लागू बहु-लाइन नियम संपादक में चिपकाया जा सकता है।

## जटिल लेखन आदेश के लिए सरलता

1. केवल `host + searchUrl + searchList + searchName + searchResult` लिखें, यह पुष्टि करें कि सूची सफल है।
2. कवर, लेखक, स्थिति और प्रोफ़ाइल जोड़ें।
3. `chapterList + chapterName + chapterResult` के 3 सेट लिखें।
4. एकल पृष्ठ शरीर की सफलता की गारंटी के लिए `contentItems` लिखें।
5. अंतिम पृष्ठ, POST, GBK, जे एस, WebView या छवि परिवर्तन जोड़ें।

यह निर्णय लेना आसान बनाता है कि अनुरोध, सूची या फील्ड नियम हर बार त्रुटि का सवाल है एक नया परिवर्तनीय पेश किया गया है।
