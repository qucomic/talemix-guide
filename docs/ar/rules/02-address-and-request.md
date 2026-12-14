<div lang="ar" dir="rtl">

# العناوين والطلبات

The address rules are used in `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` and part of the page break and Its task is not just to return to a URL, but also to describe method, headers, body and code.

## النموذج المعياري URL

أبسط عنوان هو خيط:


<div dir="ltr">

```text
/search?q=$keyword&page=$page
```

</div>


متغيرات النماذج الداعمة:

| الموصى بها | التوافق | معنى ذلك |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | البحث الكلمات |
| `$page` | `${page}`、`{{page}}`、`searchPage` | عدد الصفحات الحالي، ابتداء من 1 |
| `$pageSize` | `${pageSize}` | سياق حجم الصفحات، عادة ما يكون تدفق القواعد الحالي 20 |
| `$result` | `${result}` | النتائج الأولية، مثل التفاصيل أو عناوين الفصل |
| `$lastResult` | `${lastResult}` | نموذج العنوان يتوافق مع النتائج الأولية |
| `$host` | `${host}`、`{{host}}` | القاعدة `host` |
| `$baseUrl` | `${baseUrl}` | العنوان الحالي |

ولا يُستعاض عن النموذج إلا مرة واحدة، وإذا كان الرقم `keyword` هو الخيط `$page`، فإنه لن يُستعاض عنه باعتباره متغيرا في عدد الصفحات.

### النسبي URL


<div dir="ltr">

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

</div>


- `/book/123` تطابق اسم النطاق الحالي.
- يُحلّ `../page/2.html` بالنسبة إلى مجلد الصفحة الحالية.
- `//cdn...` هو العنوان النسبي للبروتوكول، وستوحد موارد التصوير الفوتوغرافية وفقاً لـ HTTPS؛ ويشير عنوان الصفحة إلى نص كامل قدره `https://`.

## الوجهة الهيكلية المطلوبة

** يوصى بالعودة إلى الجسم عندما يكون من المطلوب أن يكون العنوان أو الرمز POST:


<div dir="ltr">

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

</div>


| Properties | النوع | الشروح |
| --- | --- | --- |
| `url` | String | سوف يتم ملئها يمكن أن تكون نسبية URL |
| `method` | سلسلة نصية | القيمة الافتراضية هي `GET`، وتُحوّل طريقة الطلب إلى أحرف كبيرة. |
| `headers` | الموضوع | وستحوَّل القيمة الرئيسية إلى سلسلة، وسيعالج اسم رئيسها حسب كل حالة على حدة. |
| `body` | الربيع/الموضوع/القائمة JSON | الجسم الطلبي، تُرسل الأشرطة بالنص، وتُستخدم قيم أخرى كما يلي: JSON حفظ البيانات. |
| `requestEncoding` | String | URL / Request Encoding, Support UTFAnd ... GBK Series. |
| `encoding` | String | ** الصيغة القديمة المتوافقة **: `requestEncoding` اسم مستعار، لا تصل إلى حد رمز الاستجابة. |
| `responseEncoding` | String | Forced response to text decode, e.g. `gbk`. |
| `skip` | باول | `true` يشير إلى أن الطلب الحالي قد تجاوز إلى حد كبير. |

JavaScript خط العودة URL أو لم يعد يُستعاض عن الجسم بنموذج `$page`/`${keyword}`، وينبغي استخدام الخيط النموذجي مباشرة في الورقة المشتركة لحساب ما يلي:


<div dir="ltr">

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

</div>


## Static JSON

لا تحتاج إلى JavaScript أو تكتب سلسلة من JSON في ميدان العنوان:


<div dir="ltr">

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

</div>


تُعالَج السلاسل في قالب JSON الثابت وفق استبدال القوالب المتوافق مع الإصدارات السابقة، بينما يعيد JavaScript كائنًا.

## Skip Request

قيم العودة التالية تخلق "طلب القفز"


<div dir="ltr">

```javascript
@js:null
```

</div>



<div dir="ltr">

```javascript
@js:({ skip: true })
```

</div>



<div dir="ltr">

```javascript
@js:({ url: null })
```

</div>


ولا تعني القاعدة الفارغة `""` بالضبط ما تعنيه إعادة `null`: فالحقل الفارغ يعني عادة عنواناً غير مقصود باستخدام العملية؛ فالقاعدة الواضحة `null` تعني عدم إرسال طلب.

## GBK الطلبات والردود


<div dir="ltr">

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

</div>


- `requestEncoding: "gbk"` بالنسبة للمباراة الصينية URL وطلب التزيين.
- الجسم الجسم تحت GBK سيرسل بحلول `application/x-www-form-urlencoded; charset=gbk`
- `responseEncoding: "gbk"` يستخدم للرد على التزيين، وتشير الطلبات التي لم تُملأ إلى HTTP charset, HTML / XML charset declaration, UTF - 8 validity, آخر محاولة GBK.
- ** لا ترسم النسخة القديمة `encoding: "gbk"` سوى خريطة لرمز الطلب**. وإذا كان الرد يجب أن يكون أيضا GBK، يرجى كتابة `responseEncoding` بوضوح.

<a name="webview-mode"></a>
## WebView Mode

القاعدة العليا:


<div dir="ltr">

```json
"fetchMode": "webview"
```

</div>


هذه الطريقة تستخدم دورة مصفوفة بصرية لتحميل الصفحة والعودة إلى جعل HTMLThat ' ما أحتاج. JavaScript Rendering, Login كوكي أو Site Validation GET page.

الملزمة:

- فقط GET والملاحة مدعومة.
- لا يمكن إغلاق ملف مؤقت: ٪
- ولا يمكن للتسلل مرة أخرى إلى HTTP عندما لا يعبر WebView عن POST لأنه سيفقد جلسة المصفوفين المصدق عليها.
- لا تكتبي `@webview:` - يرفض أمين العنوان الحالي صراحة ما قبل `@webview:` و`@web:` و`@http:` و`@hetu:`.

## دورة لوجين كوكي

- HTTP الرد `Set-Cookie` سيدخل في دورة القواعد.
- ويفصل كوكي عن طريق القواعد، وأسماء النطاقات، والمسارات، والضمانات، ولا يرسل أسماء النطاقات غير ذات الصلة.
- WebView دورة تحافظ على حالة المهرّب والموثّقية.
- تمر طلبات `http.*` في JavaScript عبر طبقة الطلبات المقيّدة نفسها.

<a name="javascript-requests"></a>
## JS Central Request


<div dir="ltr">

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

</div>


- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` يُعيد نص الرد.
- `http.request(options)` عودة `{status, url, headers, body, bytes}`.
- `httpByte(url, headers)` العودة إلى الصفوف الجانبية - لا تستخدم القواعد الموحدة في تجهيز الصور، وينبغي استخدام التشفير في الصور. [التحول الهيكلي للصور](06-images-and-transforms.md)。

## الأخطاء المشتركة

- اقتباس `url`: الصيغة `var url = https://...` غير صالحة في JavaScript. اكتبها بالشكل `var url = "https://..."`.
- Make the Markdown link a URL : `[https://a.com](https://a.com)` not valid `host` ; only `https://a.com` must be retained.
- In JS `$keyword` : JS changing `keyword`, `$keyword` is only a normal address template.
- المصدر: `@js:` المصدر URL: يشير هذا عادة إلى أن الميدان لا يدخل في عملية تقييم العنوان أو إلى أن جهاز اختيار الصفحات يُكتب خطأ إلى ميدان العنوان.

</div>
