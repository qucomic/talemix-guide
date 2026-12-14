<div lang="ar" dir="rtl">

# الصور والتحويلات

`discoverCover`, `searchCover`, `chapterCover` and comics `contentItems` Use the same set of photo resource protocols. They can return to normal image URL or to structured picture resources. The structured resources will be shown separately by "Photo address", In Independent header of the picture" and "Bytes after downloading."

## عدد الحقول والنتائج المطبقة

| الحقول | النتائج |
| --- | --- |
| `discoverCover` | أول مصدر للصور فعال لاكتشاف العمل في هذا الوقت |
| `searchCover` | أول مورد للصور ساري المفعول للبحث الحالي عن الأشغال |
| `chapterCover` | المصدر الأول للصورة الصحيحة للفصل الحالي |
| Comics `contentItems` | جميع موارد الصور، العودة حسب النظام |

وقدمت جميع المجالات الأربعة الدعم للاستمارات الخمسة التالية:

1. المعيار رقم URL؛
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

قواعد التحدي (مثلاً، `img@src@js:...`سيتم تنفيذ كل نتيجة من النتائج المختارة على حدة JavaScript♪ So one of them `result` إنها واحدة. URLالحقل الخفي يأخذ في نهاية المطاف أول شيء صالح، ونص الكتاب المصورة يحتفظ بجميع الأشياء.

## اليسار/الغطاء الأيمن

وسيتيح إضافة دعم إضافي من العملاء العودة بواقع `discoverCover` و`searchCover` و`chapterCover`
`{"compose": [左图, 右图]}` جسماً، المجموعة ثابتة على موقعين، لكل منهما صورة URL،
الاستقلالية `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`قريبي URL Separate
مع عنوان الرد الحالي، لا تزال المجموعة العادية تستخدم الغطاء الأصلي للقيمة، كما أن قائمة القصص المصورة لم تتغير.


<div dir="ltr">

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

</div>


التركيب المحلي للزبائن يتسم بالشفافية PNG مع تساوي اليسار إلى اليمين ومعادلة في المكان الكامل والمكان
وأظهرا واحدا آخر، فشل كلاهما في المخطط الأصلي للعض، فالجمع والتاريخ يوفران الوصف الكامل للموارد لكلاهما.
وتُستخدم الصور بصورة منفصلة للمخابرات الموجودة؛ وتُحفظ عمليات التنزيل الداعمة للأغطية الخارجية لتوليف رقم PNG.
ولا تدعم النسخة القديمة الزبون الجديد الذي تحقق بالتغطية الجماعية.

## العمليات

1. تستخرج حقول الصور الصور من عقد العمل الحالي، أو عقد الفصل أو الرد على النص URL.
2. يُحذّر الصفحة المقابلة من الرد رقم URL إلى الميدان الحالي.
3. تطبيق `headers` لتحميل المناشير الأصلية باستخدام جسم صورة
4. ويتم تجهيز الحمولات بشكل صريح بالمزدحمة**، وهي غير مشفرة للنص UTF-8 GBK.
5. Enforcement `transform` : Untreated, Native Base64, Native AES or Named JS.
6. تفكك وتظهر المعالج على شكل صورة.

هذا الأمر مهم، المشفّرات ثنائية عشوائيّة، إذا تم فككّرتَ بـ GBK أو UTF-8 قبل AES، سيكون هناك `Bad GBK encoding 0x...` أو تلف البيانات.

## عملية الصيت

ويتعين تنزيل الاستجابة الأصلية، كما أن عملية تجهيز الورقات المشتركة في القاعدة 64 وAES أو المسماة (الورقة المشتركة) تُجرى عندما تُعرض للمرة الأولى صورة مع `transform`، أما الصورة النهائية للصورة الناجحة فتنطلق إلى مخبأ الذاكرة المشتركة ومخبأ أقراص الصور، بحيث يمكن استخدام الصفحات، وصفحات البحث، والصفحات التفصيلية، والغطاء الفصلي، ومصفحات قراءة الكتب الهزلية مرة أخرى، دون تحميل الرمز مرة أخرى نتيجة لتغيير الصفحات.

ومفاتيح الصراصير تحتوي على هوية القواعد، وفترة تغيير القواعد، و`loadJs` محتوى، وموارد تصويرية كاملة (URL، والرؤس، والتحول، والعقبات)، والتغييرات في القواعد أو العمليات ستستخدم تلقائياً مفاتيح الكاشي الجديدة، ولن تكون نتيجة المعالجة الفاشلة محاكاة، وسيعاد طلب النقر على الصورة النهائية لـ (Clean Picture Cache) و(Clean All Caches)

## المعيار


<div dir="ltr">

```json
"contentItems": ".content-img@src"
```

</div>


CSS النتيجة النهائية لعام `contentItems` هي قائمة بالصور عندما تعود أكثر من `src`

والغطاء هو بنفس الطريقة:


<div dir="ltr">

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

</div>


## Photo Independence Request Header

** يوصى به: الجسم المنظم**


<div dir="ltr">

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

</div>


يُشغَّل JavaScript المتسلسل لكل قيمة `src` على حدة. عند كل تنفيذ، يكون `result` عنوان URL واحدًا.

الشكل الموضوعي:


<div dir="ltr">

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

</div>


** تطابق الصيغة القديمة: `@headers` خطاً مكشوفاً**


<div dir="ltr">

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

</div>


والقاعدة الجديدة لا توصي باتفاق الخيط مرة أخرى، لأن الهدف يسهل التصديق عليه وتوسيع نطاقه.

ويمكن استخدام نفس الجسم مباشرة على الغلاف، فعلى سبيل المثال، يتطلب البحث في الغلاف وجود محيل مستقل:


<div dir="ltr">

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

</div>


## Native Base64 Decoding (Recommended)

إذا عاد المستجيب من عنوان الصورة لم يكن ثنائيا للصور ولكن ليس
`data:image/...;base64,` prefix Base64 text, use original `base64`
يحدث فك الترميز مباشرة في طبقة Dart دون تشغيل QJS أو تمرير الصورة كاملة عبر جسر JavaScript:


<div dir="ltr">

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

</div>


ويكتب نص الكارتون بنفس الطريقة:


<div dir="ltr">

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

</div>


`base64` سيتجاهل الطابعات الفارغة في نص الرد ويقبل بيانات القاعدة 64 بكاملها
URL - ويمكن حذف `outputMime`، وعندها سيعطي الطلب الأولوية إلى MIME من البيانات URL، تليها صورة مزودة بنسخة بيانية.

ولا تكتب `decodeBase64Image` اسماً لهذا المورد مرة أخرى، والاسم المشترك مناسب لخوارزمية من الطراز الأول، التي ببساطة تؤدي إلى تسلسل واضح وتكاليف للذاكرة.

<a name="aes-images"></a>
## Original AES Decrypt (recommended)

المعيار AES-CBC /ECB لا يتطلب CryptoJS و`httpByte`.


<div dir="ltr">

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

</div>


### AES بارامترات

| البارامترات | السماح بالقيمة | الشروح |
| --- | --- | --- |
| `type` | `aes` | يملأ |
| `mode` | `cbc` / `ecb` | Default `cbc` |
| `key` | String | لكي يتم ملؤها، يجب أن تكون 16 أو 24 أو 32 |
| `iv` | String | CBC يجب ملؤها وتحللها إلى 16 بوصة؛ ECB يمكن حذفها |
| `keyEncoding` | `utf8` / `hex` / `base64` | Default `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Default Follow `keyEncoding` |
| `padding` | `pkcs7` / `none` | Default `pkcs7` |
| `outputMime` | سلسلة MIME | يُفضَّل تحديد `image/webp` أو `image/jpeg` أو `image/png` صراحةً. |

ملاحظة:

- يجب أن يكون طول البيانات المشفرة من مضاعفات حجم كتلة AES، وهو 16 بايت.
- `pkcs7` يقر ويحذف نهاية الرصيف؛ وكثيراً ما تظهر أخطاء الحفظ/الاحتفاظ بها على اعتبار أن الرضاعة باطلة أو غير مصنفة وليست صورة.
- لا تُديري الخيط السري أولاً ولا تُعيدي الرسالة

### The entire JS generation list of image objects


<div dir="ltr">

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

</div>


<a name="named-javascript-image-transforms"></a>
## الاسم رقم JavaScript: تحويل الصور

لا تستخدم إلا عندما تكون أصلية AES لا يمكن استخدامه للتعبير عن خوارزميات الموقع، مثل الأقراص، شرائح النسخ، XOR أو مراحل متعددة.

### 1 - تحديد وظيفة الاسم في `loadJs`


<div dir="ltr">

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

</div>


### 2 - اسم الوظيفة المرجعية الميدانية الصورية


<div dir="ltr">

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

</div>


`handler` يجب أن يكون محدداً صحيحاً رقم JavaScript ويجب العثور على وظيفة في عام `globalThis` ولا يمكن كتابة مدونة كاملة لمصدر الورقة المشتركة رقم `handler`.

يمكن أن تعيد الحقول `discoverCover` و`searchCover` و`chapterCover` كائن `transform` نفسه، بلا صيغة منفصلة للأغلفة.

### `context` بارامترات

| الحقول | المحتويات |
| --- | --- |
| `context.url` | الصورة الحالية مطلقة URL |
| `context.bytes` | أجهزة الاستنشاق المستعملة |
| `context.response.status` | HTTP رمز الحالة |
| `context.response.url` | الرد النهائي URL |
| `context.response.headers` | الهدف الرئيسي الرد |
| `context.response.mimeType` | نوع MIME للاستجابة، وقد تكون قيمته `null` أو غير دقيقة. |
| `context.args` | JSON Arguments in `transform.args` |

عودة المهام:

- `Array<number>`، يجب أن يكون كل رقم 0.255؛
- `Uint8Array`；
- Data URL, e.g. `data:image/webp;base64,...` ;
- `{bytes, mimeType}` أو `{data, mimeType}`.

** توصي بالعودة `{bytes: Array.from(bytes), mimeType: "image/webp"}`**

ولا يحتاج مجهز صور الاسم إلى الاتصال برقم `httpByte`، ويتم تجهيز الطلبات المتعلقة بالشبكة، والطلبات المقدمة، والتحويلات الثنائية، والاختباء الفاشل، والمخابرات حسب الطلب.

### الدورات واتفاقات الاستدامة

- `handler` يجب تعريفها في القاعدة `loadJs`، ليس فقط في البحث أو الاكتشاف المؤقتين للورقة المشتركة.
- ويجب أن تُكتب التشكيلة الدينامية المطلوبة للتجهيز إلى `transform.args` بدلا من الاعتماد على المتغيرات العالمية التي تُكتب مؤقتا في مرحلة البحث/الكشف.
- وتستخدم الورقة المشتركة اسماً بيانياً جلسة حصرية للصور لا تكرر جلسات الاكتشاف أو البحث أو التفاصيل أو القرار النصي؛ ولا يُصدر مُفتاح الصفحات مسبقاً جلسة للتصوير العملي.
- وتوفّر المجموعة ما مجموعه URL رأساً وتحولاً؛ ولا تزال المجموعة القديمة قابلة للقراءة إلا في عام URL.
- عند إعادة إنشاء الجلسة، يعتمد المعالج على `loadJs` وعلى البيانات الدائمة في `transform.args`. لا يُضمن استمرار الحالة العامة المؤقتة للعملية السابقة.

## كلمة المرور

### تَسْحبُ خيطَ "Second JS" في `contentItems`


<div dir="ltr">

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

</div>


ينبغي أن يكون نصها `{url, transform}` قطعة.

### سوء الفهم `httpByte` القيمة العائدة


<div dir="ltr">

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

</div>



<div dir="ltr">

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

</div>


### `Bad GBK encoding 0x...`

وهذا يعني أن ثنائي مشفر مشفوع بصورة خاطئة كنص، الصور المصنّفة `transform`، الرد الثنائي إلزامي، لذا يرجى تأكيد ما يلي:

- `contentType` هي `0`/`manga`؛
- `contentItems` في الواقع يعود `{url, transform}` بدلاً من نتيجة خيط الجسم؛
- أعد ترجمة القاعدة أو تشغيلها لاستخدام الكود الجديد المتضمن طلب البيانات الثنائية.

## ترتيب الخطوات الموصى به لتشخيص مشكلات AES

1. يحفظ ملفاً سرياً أصلياً يعيده الخادم أولاً
2. Decrypt with the same key/ iv/mode/padding in the officetop tool to confirm that it can be valid PNG / JPEG /WebP.
3. اختر `utf8` أو `hex` أو `base64` وفقًا للترميز الفعلي للمفتاح ومتجه التهيئة.
4. تحقق إذا كانت طلبات التصوير تتطلب مُحيل/وكيل/مُبتدئ.
5. أخيراً تحقق `outputMime`. MIME الأخطاء لا تتغير عادةً من التزيين بل تؤثر على التحلل والمخابرات

<a name="manga-image-lines"></a>
## خطوط التصوير الهزلي والرسومات

ولا يزال كل من الصور المصورة `contentItems` مطابقا لصفحة واحدة، ويمكن للصفحة نفسها أن تسجل الصورة الافتراضية على أعلى الصفحة.
`line` توفير خطوط أخرى في عام `lines` - لم تستخدم أي صور غير مقصودة أُعلن عنها في عام `line`
`default` - لا تزال الصور العادية URL وأجسام الموارد الوحيدة صالحة.


<div dir="ltr">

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

</div>


ويجري تحليل الموارد الاحتياطية بشكل منفصل بحلول عام URL وسيتبع التقصير في الفترة من `headers` إلى `transform` التشكيل المقابل لخارطة التقصير.
`"headers": {}` فرغ رئيس طلب الخلافة، `"transform": null` صورة الميراث.
نفس الصفحة تستخدم هويّة واحدة الجانب المتنقل يقدم "أكثر" في الزاوية اليمنى من صفحة القراءة

إذا كان الخط مطابقاً لرسومات مختلفة عندها يمكنك أن تصادر `mangaQualityLines` على قمة القواعد


<div dir="ltr">

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

</div>


المجموعة تستخدم قيمة المورد `line` من أجل الأولوية لكل صفحة من الطلبات
وعندما يفشل الجميع، تعود الصفحة إلى الصورة الافتراضية، ولا يلزم سوى التشكيلة `lines` لتوفير المرايا لنفس الصورة.
وتستعمل الحمولات الخارجية المورد الافتراضي للصفحة الواحدة.

</div>
