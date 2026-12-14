<div lang="ar" dir="rtl">

# JavaScript

JavaScript يستخدم في الحسابات والعناوين الدينامية والتوقيعات وثلاجات البيانات والأعراف التي لا يمكن أن يعبر عنها المختار، ويستخدم الطرف المتنقل الحالي نص القواعد المعمول به لعام QuickJS.

## أساسي


<div dir="ltr">

```javascript
@js:
(() => {
  return result.trim();
})()
```

</div>


رمز الخطوة:


<div dir="ltr">

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

</div>


ويمكن إعادة القواعد الخاصة بالورقة المشتركة بين الوزارات:

- `string` / `number` / `boolean`
- `null`
- JSON Object
- مصفوفة تضمّ أنواع القيم المذكورة أعلاه.
- الوعد، بما في ذلك نتائج `async` IIFE

ولا تقبل الحقول (بما في ذلك عناوين `recommendUrl` و`recommendFeed.nextRequest` الورقة المشتركة) سوى URL خيوط أو أجسام مطلوبة أو `null`، ووجد أن `discoverUrl` من الورقة المشتركة يمكن أن تعيد الخيوط أو القوائم أو الأشياء المطلوبة، وأن الصور المصورة `contentItems` تعيد الصور URL أو الأشياء المهيكلة حسب الصفحة، وأن سرير السحب البديل في الصفحة ذاتها هو في مجموعة المواد `lines` في الصفحة نفسها، وهي معروضة بالكامل.[خطوط التصوير الهزلي والرسومات](06-images-and-transforms.md#manga-image-lines)الفيديو `contentItems` يمكن أن يعود URL أو[أجسام موارد الفيديو ومصفوفاتها](01-fields.md#video-resources)。

## الحفاظ على التغير العالمي

وتُحدَّث المتغيرات التالية قبل كل تنفيذ:

| المتغيرات | معنى ذلك |
| --- | --- |
| `result` | المدخلات الحالية - عادة ما تكون قاعدة العنوان نتيجة أولية؛ وقاعدة الاستلام هي الاستجابة الحالية أو القيمة التسلسلية الحالية. |
| `lastResult` | نتائج المرحلة التمهيدية، على سبيل المثال، يمكن تحليل نص الجسم للحفاظ على دخول الفصل. |
| `baseUrl` | العنوان الكامل للصفحة الحالية. |
| `host` | القاعدة `host` |
| `page` | العدد الحالي للصفحة، ابتداء من 1 صفحة. |
| `pageSize` | حجم الصفحات الحالي في السياق. |
| `cookie` | (سياق (كوكي |
| `keyword` | كلمات البحث، المرحلة غير البحثية هي عادة سلسلة فارغة. |

ملاحظة:

- JS `keyword`, `page`, `result`, not `$keyword`, `$page`, `$result`.
- ولا تُخفِّف هذه التحفظات على أنها دولة عالمية دائمة، وستُحدَّث قبل التنفيذ المقبل.
- النوع `result` يعتمد على موقع الإعدام، الذي قد يكون خطاً، JSON، صفيفة أو صفيفة فرعية، إذا كنت بحاجة إلى استخدام `Array.isArray(result)` أو `typeof result` أولاً.

## JavaScript المتسلسل والمستقل

### JavaScript المتسلسل: التنفيذ لكل قيمة


<div dir="ltr">

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

</div>


يستخرج CSS أولًا قائمة عناوين الصور، ثم يُنفَّذ JavaScript لكل عنوان على حدة. يكون `result` سلسلة عنوان واحدة في كل مرة.

### الورقة المشتركة المستقلة: قائمة المقتنيات الذاتية


<div dir="ltr">

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

</div>


يُنفَّذ JavaScript مرة واحدة، ويكون `result` كامل استجابة الصفحة الحالية.

### وتواصل الورقة المشتركة تذليلها بعد ذلك

تسمح القواعد القديمة بإضافة JSONPath أو CSS أو XPath بعد JavaScript. وتظل هذه المعالجة متعددة المراحل مدعومة:


<div dir="ltr">

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

</div>


هذا ليس `@json:` في عام JavaScript وسيبدأ المحرك بالورقة المشتركة في المقدمة ثم قيمة العودة.
المرحلة التالية `result`وعليه، يجب أن تعيد الورقة المشتركة الخيط أو الجسم أو القائمة التي يمكن للخلف أن يقرأها.

## المختار API


<div dir="ltr">

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

</div>


| API | العودة |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

هذه الـ APIs تمشي ويجب أن تكون `await`


<div dir="ltr">

```javascript
const title = css(result, ".title@text").join("");
```

</div>


صحيح:


<div dir="ltr">

```javascript
const title = (await css(result, ".title@text")).join("");
```

</div>


## HTTP API


<div dir="ltr">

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

</div>


API لقيم العودة المفصلة [العناوين والطلبات](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` يُؤدى مرة في بداية دورة لإنفاذ القواعد، مناسبة للمهام العامة:


<div dir="ltr">

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

</div>


وتسمى ميادين أخرى مباشرة:


<div dir="ltr">

```javascript
@js:normalizeTitle(result)
```

</div>


اتفقت على ما يلي:

- `loadJs` لا يحدد سوى الوظائف والثباتات اللازمة ولا يرسل طلبات تتعلق بالصفحة الحالية في مرحلة الاستهلالية.
- ولا تظهر المتغيرات العالمية المشتركة إلا في نفس المسار/الدورية المرئية، ولا تتقاسم القواعد المختلفة الأهداف العالمية للورقة المشتركة.
- وللتفتيش والاكتشافات والتفاصيل المتعلقة بالعمل دورة مدروسة؛ وتتقاسم فهرس العمل ومجموعة العمل نفس مسار العمل.
- وتصدر الدورة بعد خروجها من العملية المناظرة ولا يمكن اعتبارها قاعدة بيانات دائمة.

## CryptoJS

وهناك خياران متاحان:


<div dir="ltr">

```json
"useCryptoJS": true
```

</div>


أو استخدام `CryptoJS` مباشرة في القواعد: الاستخدام المشترك:


<div dir="ltr">

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

</div>


Standard AES - CBC / ECB for comic image decryption, does not recommend manual transmission of a large number of bytes across the bridge in JS, please use [Original: ENGLISH AES التحول الصوري](06-images-and-transforms.md#aes-images)。

## مؤسسة صورية تابعة للورقة المشتركة

وهذا اتفاق تغيير خاص بالصور، وليس بالورقة المشتركة للمختارين العاديين، يحدد وظيفة مسمّاة في عام `loadJs`:


<div dir="ltr">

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

</div>


`contentItems` إعادة الأسماء والبارامترات فقط:


<div dir="ltr">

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

</div>


سأراك في نهاية الصفقة [الاسم رقم JavaScript: تحويل الصور](06-images-and-transforms.md#named-javascript-image-transforms)。

## القيود على الأمن والموارد

- وتنفذ الورقة المشتركة عن التقصير حوالي 5 ثوان من العمل الإضافي، وسينتهي العمل بعد انقضاء الوقت ولن يستمر في العمل في الخلفية.
- وهناك حد أعلى لعدد الذاكرة والوجبات الخفيفة والجسور والمكالمات الوعودية غير المكتملة.
- ولا توجد قدرة على قراءة النظام.
- وتحظر واردات الوحدات الخارجية الدينامية والنسبية والمطلقة و `file:` و HTTP و HTTPS.
- لا تعتمد على جهاز توقيت أو خروج من مهمة الوعد الخلفية الحالية.

## JS Errors

### `ReferenceError: content is not defined`

ولا تكون المتغيرات صالحة إلا في الحيات التي يعلن فيها:


<div dir="ltr">

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

</div>



<div dir="ltr">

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

</div>


### `TypeError: not a function`

عادة:

- No `await css(...)` ;
- (ب) مهام الاتصال غير المحددة في `loadJs`؛
- اعتبروا البيوت التي أعيدت بحلول عام `httpByte` كأجسام من عام `{bytes: ...}`

### `Unexpected token '<'`

The JS source code is not usually `<`, but the HTML response is transmitted to `JSON.parse` and check first whether HTTP is in a state, what the response is and whether the validated/logged-in page is redirected.

</div>
