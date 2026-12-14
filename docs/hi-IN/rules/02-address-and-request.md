# पते और अनुरोध

पते के नियमों का उपयोग `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` और पेज ब्रेक के हिस्से में किया जाता है। इसका काम सिर्फ URL पर वापस नहीं आता है, बल्कि विधि, हेडर, शरीर और कोड का वर्णन भी करता है।

## सामान्य URL टेम्पलेट

सरलतम पता एक स्ट्रिंग है:

```text
/search?q=$keyword&page=$page
```

समर्थित टेम्पलेट चर:

| अनुशंसित | संगतता | अर्थ |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | शब्द खोजना |
| `$page` | `${page}`、`{{page}}`、`searchPage` | वर्तमान पृष्ठ संख्या, 1 के साथ शुरू |
| `$pageSize` | `${pageSize}` | पृष्ठ आकार संदर्भ, वर्तमान नियम धारा आम तौर पर 20 है |
| `$result` | `${result}` | अपस्ट्रीम परिणाम, उदाहरण के लिए, विवरण या अध्याय पते |
| `$lastResult` | `${lastResult}` | पता टेम्पलेट अपस्ट्रीम परिणाम के अनुरूप है |
| `$host` | `${host}`、`{{host}}` | नियम `host` |
| `$baseUrl` | `${baseUrl}` | वर्तमान पृष्ठ पता |

टेम्पलेट केवल एक बार बदल दिया है। यदि `keyword` एक स्ट्रिंग `$page` है, तो इसे पेज नंबर परिवर्तनीय के रूप में प्रतिस्थापित नहीं किया जाएगा।

### सापेक्ष URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` वर्तमान डोमेन नाम को पार्स करना।
- वर्तमान पृष्ठ निर्देशिका के सापेक्ष `../page/2.html` पार्सेड।
- `//cdn...` प्रोटोकॉल का सापेक्ष पता है, और फोटोग्राफिक संसाधनों को HTTPS के अनुसार एकीकृत किया जाएगा; पृष्ठ का पता `https://` का पूरा पाठ बताता है।

## संरचित अनुरोध वस्तु

** POST, हेडर या कोड की आवश्यकता होने पर ऑब्जेक्ट में लौटने के लिए सिफारिश की गई है:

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

| गुण | प्रकार | Annotation |
| --- | --- | --- |
| `url` | स्ट्रिंग | यह भर जाएगा। यह सापेक्ष URL हो सकता है। |
| `method` | स्ट्रिंग | डिफ़ॉल्ट `GET`, जो ऊपरी मामले में परिवर्तित हो जाता है। |
| `headers` | विषय | कुंजी मान को एक स्ट्रिंग में परिवर्तित किया जाएगा, और हेडर नाम को केस-बाय-केस द्वारा संभाला जाएगा। |
| `body` | स्प्रिंग / ऑब्जेक्ट / लिस्ट / JSON | अनुरोध शरीर। स्ट्रिंग पाठ द्वारा भेजे जाते हैं, अन्य मूल्यों का उपयोग JSON डेटा संरक्षण के रूप में किया जाता है। |
| `requestEncoding` | स्ट्रिंग | URL / अनुरोध एन्कोडिंग, समर्थन UTFAnd ... GBK सीरीज। |
| `encoding` | स्ट्रिंग | ** पुराने संस्करण संगत **: `requestEncoding` aliases, जो एक प्रतिक्रिया decode के लिए राशि नहीं है। |
| `responseEncoding` | स्ट्रिंग | पाठ decode, e.g. `gbk` के लिए मजबूर प्रतिक्रिया। |
| `skip` | बोबो | `true` इंगित करता है कि वर्तमान अनुरोध को काफी बायपास किया गया है। |

JavaScript लौटे स्ट्रिंग URL या ऑब्जेक्ट अब `$page` / `${keyword}` टेम्पलेट के साथ प्रतिस्थापित नहीं किया जा सकता है। टेम्पलेट स्ट्रिंग का उपयोग सीधे JS में गणना के लिए किया जाना चाहिए:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## स्थैतिक JSON अनुरोधित वस्तु

JavaScript की आवश्यकता नहीं है या पते के क्षेत्र में JSON की स्ट्रिंग लिखने की आवश्यकता नहीं है:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

स्टेटिक JSON में स्ट्रिंग को कार्यकारी विरासत टेम्पलेट प्रतिस्थापन में वापस कर दिया जाएगा; जे एस वस्तु को लौटा देता है।

## निवेदन

निम्नलिखित रिटर्न मान एक "जम्प अनुरोध" बनाते हैं:

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

खाली नियम `""` का मतलब वास्तव में `null` लौटने के समान नहीं है: एक खाली क्षेत्र का मतलब आमतौर पर प्रक्रिया का उपयोग करके डिफ़ॉल्ट पता होता है; एक दृश्यमान नियम `null` का मतलब है कि एक अनुरोध नहीं भेजा जाता है।

## GBK अनुरोध और जवाब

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

- `requestEncoding: "gbk"` चीनी URL पैरामीटर और अनुरोध एन्कोडिंग के लिए।
- GBK के तहत ऑब्जेक्ट बॉडी को `application/x-www-form-urlencoded; charset=gbk` द्वारा भेजा जाएगा।
- `responseEncoding: "gbk"` का उपयोग डिकोडिंग का जवाब देने के लिए किया जाता है। जिन अनुप्रयोगों को भरा नहीं जाता है, वे HTTP charset, HTML / XML charset घोषणा, UTF-8 वैधता, अंतिम प्रयास GBK का उल्लेख करते हैं।
- ** पुराने संस्करण `encoding: "gbk"` केवल अनुरोध कोड** के नक्शे। यदि प्रतिक्रिया GBK भी `responseEncoding` स्पष्ट रूप से लिखनी चाहिए।

<a name="webview-mode"></a>
## WebView मोड

शीर्ष स्तर:

```json
"fetchMode": "webview"
```

यह मोड पृष्ठ लोड करने के लिए एक दृश्य ब्राउज़र सत्र का उपयोग करता है और प्रस्तुत करने के लिए लौटता है HTMLThat जिसकी मुझे आवश्यकता है। JavaScript प्रतिपादन, लॉग इन कुकी या साइट सत्यापन GET पृष्ठ।

बाध्यकारी:

- केवल GET नेविगेशन समर्थित है।
- अस्थायी फ़ोल्डर को बंद नहीं कर सका: %
- वापस नहीं आया HTTP जब WebView व्यक्त नहीं कर सकता POST क्योंकि यह मान्य ब्राउज़र सत्र खो देगा।
- `@webview:` न लिखें। वर्तमान पता आकलनकर्ता स्पष्ट रूप से `@webview:`, `@web:`, `@http:` और `@hetu:` के उपसर्ग को अस्वीकार करता है।

## कुकी और लॉगिन सत्र

- HTTP जवाब देने `Set-Cookie` नियम सत्र में प्रवेश करेगा।
- कुकी नियमों, डोमेन नामों, पथों और सुरक्षित द्वारा अलग है और असंबंधित डोमेन नामों को नहीं भेजती है।
- WebView सत्र ब्राउज़र कुकी और प्रमाणीकरण स्थिति रखते हैं।
- जे एस में `http.*` भी उसी नियंत्रित अनुरोध स्तर से गुजरता है और एक स्वतंत्र निष्क्रिय नेटवर्क नहीं है।

<a name="javascript-requests"></a>
## जेएस सेंट्रल अनुरोध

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

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` प्रतिक्रिया पाठ लौटाता है।
- `http.request(options)` रिटर्न `{status, url, headers, body, bytes}`।
- `httpByte(url, headers)` रिटर्न बाइट सरणी। मानक नियम चित्रों को संसाधित करने के लिए इसका उपयोग नहीं करते हैं। छवि डिक्रिप्शन का उपयोग किया जाना चाहिए। [संरचित छवि परिवर्तन](06-images-and-transforms.md)。

## सामान्य त्रुटियां

- `url` Unquoted: `var url = https://...` कानूनी संयुक्त सचिव नहीं है और इसे `var url = "https://..."` लिखा जाना चाहिए।
- Markdown link a URL: `[https://a.com](https://a.com)` वैध नहीं `host`; केवल `https://a.com` को बनाए रखा जाना चाहिए।
- जे एस `$keyword` में: जे एस चर `keyword`, `$keyword` केवल एक सामान्य पता टेम्पलेट है।
- पता कोड. `@js:` स्रोत URL : यह आमतौर पर इंगित करता है कि क्षेत्र पता मूल्यांकन प्रक्रिया में प्रवेश नहीं करता है या पेज चयनकर्ता को पता क्षेत्र में गलत तरीके से लिखा जाता है।
