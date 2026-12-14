# JavaScript

JavaScript का उपयोग गणना, गतिशील पते, हस्ताक्षर, डेटा पूर्णांक और कस्टम बाइट के लिए किया जाता है जिसे चयनकर्ता द्वारा व्यक्त नहीं किया जा सकता है। वर्तमान मोबाइल अंत QuickJS चल रहे नियम स्क्रिप्ट का उपयोग करता है।

## मूल

```javascript
@js:
(() => {
  return result.trim();
})()
```

चरण कोड:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

जे एस नियम वापस आ सकते हैं:

- `string` / `number` / `boolean`
- `null`
- JSON वस्तु
- सरणी (ऊपर मूल्यों को शामिल करता है)
- Promise, जिसमें `async` IIFE के परिणाम शामिल हैं

पता क्षेत्र (`recommendUrl` और `recommendFeed.nextRequest` जे एस के पते सहित) केवल URL स्ट्रिंग्स, अनुरोधित वस्तुओं, या `null` को स्वीकार करते हैं। यह पाया गया कि `discoverUrl` जे एस स्ट्रिंग्स, सूचियों, या अनुरोधित वस्तुओं को वापस कर सकते हैं। कॉमिक `contentItems` रिटर्न पिक्चर्स URL या संरचित ऑब्जेक्ट्स पेज द्वारा। उसी पृष्ठ पर वैकल्पिक ड्राइंग बिस्तर उसी पृष्ठ पर ऑब्जेक्ट्स की `lines` सरणी में है और इसे पूर्ण रूप से प्रस्तुत किया गया है।[कॉमिक फोटो लाइन्स और चित्र](06-images-and-transforms.md#manga-image-lines)वीडियो `contentItems` URL या वापसी कर सकते हैं[वीडियो संसाधन ऑब्जेक्ट्स और उनकी सरणी](01-fields.md#video-resources)。

## ग्लोबल वैरिएबल्स रखें

प्रत्येक कार्यान्वयन से पहले निम्नलिखित चर अद्यतन किए जाते हैं:

| चर | अर्थ |
| --- | --- |
| `result` | वर्तमान इनपुट। पता नियम आमतौर पर एक अपस्ट्रीम परिणाम है; टेक-अप नियम वर्तमान प्रतिक्रिया या वर्तमान श्रृंखला मान है। |
| `lastResult` | अपस्ट्रीम चरण के परिणाम उदाहरण के लिए, अध्याय प्रविष्टि को संरक्षित करने के लिए शरीर के पाठ का विश्लेषण किया जा सकता है। |
| `baseUrl` | वर्तमान पृष्ठ पूर्ण पता |
| `host` | नियम `host`. |
| `page` | वर्तमान पृष्ठ संख्या, 1 के साथ शुरू |
| `pageSize` | संदर्भ में वर्तमान पृष्ठ का आकार। |
| `cookie` | नियम कुकी संदर्भ। |
| `keyword` | खोज शब्द; गैर-अनुसंधान चरण आमतौर पर एक खाली स्ट्रिंग है। |

ध्यान दें:

- जे एस `keyword`, `page`, `result`, `$keyword`, `$page`, `$result` नहीं।
- इन आरक्षणों को एक स्थायी वैश्विक राज्य के रूप में स्वयं-निर्धारण न करें, और अगले कार्यान्वयन से पहले उन्हें अपडेट किया जाएगा।
- टाइप `result` निष्पादन के स्थान पर निर्भर करता है, जो एक स्ट्रिंग, JSON, सरणी या बाइट सरणी हो सकता है। यदि आपको पहले `Array.isArray(result)` या `typeof result` का उपयोग करने की आवश्यकता है।

## चेन जेएस और स्वतंत्रता जेएस

### जंजीर JS: मूल्य-दर-मूल्य निष्पादन

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS First get a photo URL list, JS प्रत्येक URL बार निष्पादित करता है, हर बार `result` एक स्ट्रिंग है।

### स्वतंत्र जे एस: स्व-अधिग्रहण सूची

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

इस बिंदु पर, जे एस केवल एक बार निष्पादित करता है, `result` पूरी वर्तमान पृष्ठ प्रतिक्रिया है।

### जे एस के बाद पैर्सी जारी रहती है

नियमों का पुराना संस्करण जे एस के बाद JSONPath, CSS या XPath के अतिरिक्त होने की अनुमति देता है। नया संस्करण भी इस बहु-चरण कार्यान्वयन को बरकरार रखता है:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

यह नहीं है `@json:` के रूप में JavaScriptइंजन सामने संयुक्त सचिव के साथ शुरू होगा, फिर रिटर्न वैल्यू।
अगले चरण `result`। इसलिए जे एस को स्ट्रिंग, ऑब्जेक्ट या लिस्ट को वापस करना चाहिए जो उत्तराधिकारी को पढ़ सकता है।

## चयनकर्ता API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | वापस |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

ये APIs चल रहे हैं और `await` होना चाहिए। त्रुटि:

```javascript
const title = css(result, ".title@text").join("");
```

सही ढंग से:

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

विस्तृत रिटर्न मूल्यों के लिए API [पता और अनुरोध](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` एक नियम प्रवर्तन सत्र के आरंभीकरण में एक बार किया जाता है, जो सार्वजनिक कार्यों के लिए उपयुक्त है:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

अन्य क्षेत्रों को सीधे बुलाया जाता है:

```javascript
@js:normalizeTitle(result)
```

सहमत हो गया है:

- `loadJs` केवल कार्यों और आवश्यक स्थिरांक को परिभाषित करता है और प्रारंभिकीकरण चरण में वर्तमान पृष्ठ से संबंधित अनुरोधों को नहीं भेजता है।
- साझा वैश्विक चर केवल एक ही दृश्यमान नियम धारा / सत्र में दिखाई देते हैं, और विभिन्न नियम जेएस वैश्विक वस्तुओं को साझा नहीं करते हैं।
- प्रत्येक कार्य की खोज, खोज और विवरण में एक प्रबंधित सत्र होता है; काम की सूची और काम का शरीर उसी कार्य धारा को साझा करता है।
- सत्र संबंधित प्रक्रिया से प्रस्थान के बाद जारी किया जाता है और इसे स्थायी डेटाबेस नहीं माना जा सकता है।

## CryptoJS

दो विकल्प उपलब्ध हैं:

```json
"useCryptoJS": true
```

या नियमों में सीधे `CryptoJS` का उपयोग करें। आम उपयोग:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

मानक AES - कॉमिक पिक्चर्स डिक्रिप्शन के लिए CBC / ECB, जे एस में पुल भर में बड़ी संख्या में बाइट्स के मैनुअल ट्रांसमिशन की सिफारिश नहीं करता है, कृपया उपयोग करें [मूल AES छवि परिवर्तन](06-images-and-transforms.md#aes-images)。

## जेएस छवि प्रोसेसर

यह चित्रों के लिए एक विशेष बाइट बाइट परिवर्तन समझौते है, एक साधारण चयनकर्ता जे एस नहीं है। `loadJs` में नामित फ़ंक्शन को परिभाषित करता है:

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

केवल `contentItems` रिटर्न फंक्शन नाम और पैरामीटर:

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

मैं आपको सौदे के अंत में देखूंगा। [नाम JavaScript छवि परिवर्तन](06-images-and-transforms.md#named-javascript-image-transforms)。

## सुरक्षा और संसाधन बाधाएं

- डिफ़ॉल्ट जे एस ओवरटाइम के लगभग 5 सेकंड को निष्पादित करता है। समय समाप्त होने के बाद रन को समाप्त कर दिया जाएगा और पृष्ठभूमि में नहीं चलेंगे।
- स्मृति, ढेर, पुलों और अपूर्ण प्रोमाइज कॉलों की संख्या पर एक ऊपरी सीमा है।
- कोई सिस्टम रीडिंग क्षमता प्रदान नहीं की जाती है।
- सापेक्ष, पूर्ण, `file:`, HTTP / HTTPS और गतिशील बाहरी मॉड्यूल के आयात प्रतिबंधित हैं।
- वर्तमान वादा बैकस्टेज कार्य से एक टाइमर या निकास पर भरोसा न करें।

## सामान्य जे एस त्रुटियाँ

### `ReferenceError: content is not defined`

वैरिएबल केवल उन ब्लॉकों में मान्य हैं जहां उन्हें घोषित किया गया है:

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

आमतौर पर:

- No `await css(...)`;
- कॉल फ़ंक्शन को `loadJs` में परिभाषित नहीं किया गया;
- ध्यान दें कि बाइट्स `httpByte` द्वारा `{bytes: ...}` की वस्तुओं के रूप में वापस आ गए हैं।

### `Unexpected token '<'`

जे एस स्रोत कोड आमतौर पर `<` नहीं है, लेकिन HTML प्रतिक्रिया `JSON.parse` तक फैली हुई है। पहले चेक करें कि क्या HTTP एक राज्य में है, क्या प्रतिक्रिया है और क्या वैध / लॉज्ड-इन पृष्ठ को पुनर्निर्देशित किया गया है।
