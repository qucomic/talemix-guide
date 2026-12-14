<div lang="ar" dir="rtl">

# دليل القواعد

[الرئيسية](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

وهذه القاعدة هي المادة JSON، وهي لا توفر المحتوى، وإنما توفر طريقة الحصول على المحتوى: العنوان، وطريقة الطلب، وقائمة المرشحين، والاختيار الميداني، ووصلات فرز الصفحات، والرقم اللازم JavaScript.

## أربع مراحل من الصفحة إلى المحتوى

| المرحلة | العناوين الميدانية | المجالات المدرجة في القائمة | الناتج الرئيسي |
| --- | --- | --- | --- |
| البحث | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| وجدت | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| توصية قصيرة الأجل. | `recommendUrl` | `recommendFeed.list` أو `discoverList` | الإنتاج والدراما ومصادر التوزيع |
| المحتويات | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| النص | `contentUrl` | لا توجد قائمة منفصلة | `contentItems` |

وستكون نتائج المرحلة السابقة مدخلا في المرحلة اللاحقة:

- البحث/الكشف `*Result` عادة ما تكون تفاصيل العمل هي العناوين. `itemOpenMode: "directContent"` أو عنوان فصل مباشر أو وصلة إعلامية
- ويمكن استخدام مرحلة الدليل في هذا العنوان في عام `chapterUrl`؛ والإجازة فارغة `chapterUrl` تطلب ذلك مباشرة.
- `chapterResult` هي نتيجة فصل يفصله كل فصل من بنود الفصل ويمكن أن يكون عنوانا أو هويته أو خيط منظم للاستعمال بحلول عام `contentUrl`.
- `chapterPayload` يمكن استخلاص البيانات الأصلية للنص التي عادت استجابة الدليل من عقد الفصل الحالي.
- إذا كانت نتيجة `chapterPayload` صالحة، يتجاوز TaleMix طلب المحتوى ويحللها باستخدام `contentItems`. وإلا يرسل الطلب إلى `contentUrl`، أو يستخدم `chapterResult` مباشرة إذا كان الحقل فارغًا.

## ثلاثة أنواع من التعبير عن القواعد

### 1 - قواعد التناول

العودة URL، أو تجاوز الطلبات أو تجاوزها بالكلمات `searchUrl`، `chapterUrl`، `contentUrl`.


<div dir="ltr">

```text
/search?q=$keyword&page=$page
```

</div>



<div dir="ltr">

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

</div>


لمزيد من التفاصيل. [قواعد العنوان والطلب](02-address-and-request.md)。

### القواعد المتعلقة باستخراج العناصر

تعيد حقول القوائم مثل `searchList` و`discoverList` و`chapterList` عناصر أو قائمة من عقد JSON.


<div dir="ltr">

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

</div>


### 3 - قواعد أخذ القيمة

Res text, attributes, HTML, URL, list or structured object in the words `searchName`, `chapterResult`, `contentItems`.


<div dir="ltr">

```text
.title@text
a@href
#content@html
$.data.name
```

</div>


لمزيد من التفاصيل. [Selector " Values](03-selectors-and-values.md)。

## المختار قريب من من يقوم بتنفيذه

- `searchList` / `discoverList` / `chapterList` أجاب على التنفيذ ككل.
- تعمل `searchName` و`searchAuthor` و`searchResult` والحقول المشابهة على عنصر `searchList` الحالي.
- `discover*` حقول تنفذ بالقياس إلى العنصر الحالي البالغ `discoverList`.
- تعمل `chapterName` و`chapterResult` و`chapterPayload` و`chapterLock` على عنصر `chapterList` الحالي. يجب أن تكون قيمة واحدة على الأقل من `chapterResult` و`chapterPayload` متوفرة.
- يعمل `contentItems` على استجابة المحتوى، أو على النتيجة المضمّنة إن كان `chapterPayload` متوفرًا.
- Reect the value of `@js:` in the rear chain of the selectr to be executed separately for each value returned at the previous stage.

## طريق التعلم

- فقط ابدأ بكتابة القواعد[الخلاصات الميدانية](01-fields.md) → [المخلفات](03-selectors-and-values.md) → [مثال كامل](07-examples.md)。
- الأغنيه , البودكاس , او الكتاب الصوتي[Audio Play Resource](01-fields.md#audio-playback)。
- شريط فيديو قصير أو عرض أو مسرحية كاملة:[التوصية القصيرة.](11-short-drama-recommendations.md)。
- POST, header or GBK required:[العناوين والطلبات](02-address-and-request.md)。
- يلزم الحساب أو التشفير أو التجميع API:[JavaScript القاعدة](04-javascript.md)。
- وفيما يلي نص البحث/الكتالوج/الجسد:[الجلسة الافتتاحية](05-pagination-and-session.md)。
- الصور الهزلية تحتاج إلى حوكم أو AES فك التشفير:[الصور والتحويلات](06-images-and-transforms.md)。
- وهناك العديد من أساطيل الرسم أو الرسومات المختلفة على الصفحة نفسها:[خطوط التصوير الهزلي والرسومات](06-images-and-transforms.md#manga-image-lines)。
- - عضو آخر[حالات السطو والسرقة المتكررة](08-troubleshooting.md)。

## الموصى بها والمتوافقة

وتستخدم الوثيقة علامتين:

- ** أُوصي به**: وضوح محرك قاعدة التصنيف الحالي، مثل الجسم المنظم، الجسم المنظم.
- ** الصيغة القديمة متوافقة **: الكتابة المحتفظ بها لاستيراد القاعدة القديمة ESO/Ikan، مثل G. `@headers{...}` الصور suffix, `searchKey`, `searchPage`، ولكن لا يوصى بمواصلة توسيع نطاق هذه البروتوكولات.


## طلبات الحصول على القروض

المصدر: التسجيل: القراءة [توحيد تشكيلة التوثيق](09-authentication.md)- تستخدم القاعدة الجديدة `auth`؛ ويمكن للموقع الشبكي لرمز التوثيق أن يستخدم `webview` + `cookieMode: "all"` للإعلان عن العمليات التي تحتاج إلى قطع غيار بحلول عام `requiredFor`، والدليل الفعلي على ذلك هو إبقاءه مستقلا على جانب العملاء، ويحتفظ الفصل `chapterLock` بالوصايا الأصلية.


دعم المفاوضة [backupHosts: الاشتراك في المواقع وقيود التوثيق](10-backup-hosts.md)。

</div>
