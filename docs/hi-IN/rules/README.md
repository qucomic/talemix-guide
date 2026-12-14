# नियम पुस्तिका

[होम](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

नियम JSON ऑब्जेक्ट है। यह सामग्री को नहीं बचाता है, बल्कि सामग्री प्राप्त करने की विधि को बचाता है: पता, अनुरोध मोड, सूची नोड्स, फ़ील्ड चयन, पृष्ठ ब्रेक लिंक और आवश्यक JavaScript।

## पृष्ठ से सामग्री तक चार चरण

| चरण | पता क्षेत्र | सूची फ़ील्ड | कुंजी आउटपुट |
| --- | --- | --- | --- |
| खोज | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| स्थापित | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| लघु खेल सिफारिश। | `recommendUrl` | `recommendFeed.list` or `discoverList` | उत्पादन, नाटकों और वितरण स्रोतों |
| सामग्री | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| पाठ | `contentUrl` | कोई अलग सूची फ़ील्ड नहीं | `contentItems` |

पिछले चरण के परिणाम बाद के चरण में इनपुट होंगे:

- खोज / डिस्कवरी `*Result` आम तौर पर काम का विवरण पता है। `itemOpenMode: "directContent"`, या प्रत्यक्ष अध्याय पता या मीडिया लिंक।
- डायरेक्टरी चरण का उपयोग इस पते के लिए `chapterUrl` में किया जा सकता है; खाली छोड़ दें `chapterUrl` इसे सीधे अनुरोध करता है।
- `chapterResult` एक अध्याय का परिणाम है जो प्रत्येक अध्याय नोड द्वारा विच्छेदित है और `contentUrl` द्वारा उपयोग के लिए एक पता, एक आईडी या एक संरचित स्ट्रिंग हो सकता है।
- `chapterPayload` मूल पाठ डेटा जो निर्देशिका प्रतिक्रिया के साथ वापस आ गया है, वर्तमान अध्याय नोड से निकाला जा सकता है।
- अगर `chapterPayload` मान्य है, तो TaleMix सामग्री का अनुरोध छोड़कर उसे `contentItems` से पार्स करता है। वरना यह `contentUrl` से अनुरोध करता है, और वह खाली हो तो सीधे `chapterResult` इस्तेमाल करता है।

## नियम अभिव्यक्ति के तीन प्रकार

### 1. पता नियम

URL रिटर्न, या `searchUrl`, `chapterUrl`, `contentUrl` शब्दों में अनुरोध छोड़ देता है या छोड़ देता है।

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

अधिक जानकारी के लिए। [पता और अनुरोध नियम](02-address-and-request.md)。

### तत्वों को निकालने के लिए नियम

`searchList`, `discoverList`, `chapterList` जैसे सूची क्षेत्रों में तत्वों या JSON नोड्स की एक सूची।

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. मूल्य लेने के नियम

पाठ, विशेषताओं, HTML, URL, शब्दों में सूची या संरचित वस्तु `searchName`, `chapterResult`, `contentItems`।

```text
.title@text
a@href
#content@html
$.data.name
```

अधिक जानकारी के लिए। [चयनकर्ता और मूल्य](03-selectors-and-values.md)。

## चयनकर्ता उस व्यक्ति के सापेक्ष है जो इसे निष्पादित करता है।

- `searchList` / `discoverList` / `chapterList` ने पूरी तरह से कार्यान्वयन के लिए जवाब दिया।
- `searchName`, `searchAuthor`, `searchResult`, आदि, वर्तमान में `searchList` तत्वों का प्रदर्शन कर रहे हैं।
- `discover*` क्षेत्र वर्तमान `discoverList` तत्व के सापेक्ष निष्पादित किए जाते हैं।
- `chapterName`, `chapterResult`, `chapterPayload`, `chapterLock`, वर्तमान `chapterList` तत्व निष्पादन के विपरीत; `chapterResult` और `chapterPayload`, कम से कम एक पूर्ण।
- `contentItems` पाठ के संबंध में निष्पादन का उत्तर दें; जहां परिणामों के संबंध में `chapterPayload` है।
- चयनकर्ता की पिछली श्रृंखला में `@js:` के मूल्य का चयन करके प्रत्येक मूल्य के लिए अलग से निष्पादित किया जा सकता है।

## सीखने का मार्ग

- बस नियमों को लिखना शुरू करें:[फील्ड शब्दकोश](01-fields.md) → [चयनकर्ता](03-selectors-and-values.md) → [पूर्ण उदाहरण](07-examples.md)。
- गीत, पॉडकास्ट, या ऑडियो बुक:[ऑडियो प्ले संसाधन](01-fields.md#audio-playback)。
- लघु वीडियो, पूर्वावलोकन या पूर्ण खेल:[लघु खेल सिफारिश।](11-short-drama-recommendations.md)。
- POST, हेडर या GBK की आवश्यकता:[पता और अनुरोध](02-address-and-request.md)。
- गणना, डिक्रिप्ट या API विधानसभा की आवश्यकता है:[JavaScript नियम](04-javascript.md)。
- खोज / कैटलॉग / शरीर पाठ में निम्नलिखित पृष्ठ हैं:[पेज ब्रेक सत्र](05-pagination-and-session.md)。
- कॉमिक चित्रों को रेफर करने वाले या AES डिक्रिप्ट करने की आवश्यकता है:[चित्र और परिवर्तन](06-images-and-transforms.md)。
- उसी पृष्ठ पर कई ड्राइंग बेड या अलग-अलग चित्र हैं:[कॉमिक फोटो लाइन्स और चित्र](06-images-and-transforms.md#manga-image-lines)。
- अन्य आयोजक[अक्सर त्रुटियां और क्वेस्ट](08-troubleshooting.md)。

## अनुशंसित और संगत

दस्तावेज़ दो लेबल का उपयोग करता है:

- ** अनुशंसित **: वर्तमान टाइपोलॉजी नियम इंजन की स्पष्टता, उदाहरण के लिए, संरचित वस्तु, संरचित वस्तु।
- ** पुराने संस्करण संगत है **: लेखन पुराने नियम ESO / आईकान के आयात के लिए बनाए रखा, उदाहरण के लिए `@headers{...}` छवि suffix, `searchKey`, `searchPage`। नया नियम इस्तेमाल किया जा सकता है, लेकिन इन स्ट्रिंग प्रोटोकॉल का विस्तार जारी रखने की अनुशंसा नहीं की जाती है।


## लॉगिन और एक्सेस अनुरोध

लॉग इन करने के लिए स्रोत: पढ़ें [प्रमाणीकरण विन्यास को प्रदर्शित करना](09-authentication.md)नया नियम `auth` का उपयोग करता है; प्रमाणीकरण कोड वेब साइट `webview` + `cookieMode: "all"` का उपयोग यह घोषित करने के लिए किया जा सकता है कि किस ऑपरेशन को `requiredFor` द्वारा लॉगिन करने की आवश्यकता है। वास्तविक प्रमाण यह है कि इसे ग्राहक पक्ष पर स्वतंत्र रूप से रखने के लिए, अध्याय `chapterLock` मूल वाक्यविन्यास बनाए रखता है।


बैकअप डोमेन कॉन्फ़िगरेशन देखें [backupHosts : सह-स्थान और प्रमाणीकरण प्रतिबंध](10-backup-hosts.md)。
