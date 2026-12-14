<div lang="ar" dir="rtl">

# توصيات المسلسلات القصيرة

وتنطبق التوصيات القصيرة الأجل على قواعد الفيديو المحمولة. (المجموعة `contentType: "video"` والاحتفاظ بـ `enableDiscover: true` (قيمة التقصير) وإذا لم يقدم المصدر سوى توصيات قصيرة، يمكن حذف `discoverUrl` و`enableSearch` من القائمة.

## الدخول والتفسير

- `recommendUrl` التوصية الأولى هي: تقديم الدعم الطبيعي URLنماذج لكسر الصفحات، وموضوع الطلب ومعالجة القاعدة `@js:`يمكن تسمية الجسم `method`, `headers` و `body`.
- `recommendUrl` فقط لا تزال تستخدم `discover*` لاستخراج الأشغال، و`discoverNextUrl` لتحميل الدفعة القادمة، و`chapter*`، و`content*` لاقتناء الأدلة ومصادر اللعب، ولا تشكل بوابة فهرسة الفشل `recommendUrl`.
- في نفس الوقت `recommendFeed`واللعبة القصيرة توصي باستخدام خريطة مستقلة.

| `recommendFeed` ميدانا | الدور |
| --- | --- |
| `list` | ومن الضروري ملء قائمة المقتطفات المتعلقة بالرد الكامل الموصى به. |
| `title` | الإسم الميداني للواجهة يحدده المختار |
| `id` | تم تثبيت العمل. `url`. |
| `url` | تفاصيل العمل أو الفهرس API - يمكن الوصول إلى المجموعة الكاملة حسب الحاجة بالاقتران مع `chapter*`. |
| `poster` | اختيار الغطاء لدعم العنوان أو معالجة مجموعة أو صورة الموارد. |
| `media` | شريط فيديو قصير أو استعراض مسبق يمكن أن يُلعب مباشرة، والقيم المتعددة مرشحة لنفس الفيديو [Video Resources](01-fields.md#video-resources)。 |
| `episodes` | دليل حلقات العمل المختار، ويحتوي على تعيينات `list` و`title` و`id` و`url` و`media`. |
| `mediaRole` | ويمكن تحديد الطبعة الخارجية `media` إلى `full` عندما تكون بالفعل شريط فيديو واحد كامل، وحتى إذا قُدِّمت عناوين تفصيلية وقواعد دليلية، فإن موارد الطبقات الخارجية تُستخدم مباشرة. |
| `nextRequest` | قواعد التمديد الاختياري لتلقي الرد الحالي وتوليد الطلب التالي. |

The three addresses correspond to different stages. The work `url` is available for Catalogue `chapter*`, a single collection `url` for playback information `content*`, and `media` is available directly from the players and the relative address is based on the current address responding to the corresponding request.

## شريط فيديو واحد وشاشة

والقاعدة التوضيحية الكاملة هي القاعدة التالية: ينبغي الاستعاضة عن عنوان الوصلة البينية والاختيار بالمصدر الفعلي.


<div dir="ltr">

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

</div>


ولا يمكن إغفال سوى أشرطة فيديو قصيرة تثبّت رقم IDs وعناوين اللعب رقم `url`، ويمكنك إضافة الفيديو الكامل إلى صفحة التفاصيل رقم `url` خريطة ومجموعة `"mediaRole": "full"`، ولا تزال الصفحة تعزف إلا بالفيديو الكامل.

## مجموعة كاملة من الواجهات البينية

`episodes.list` وترد قائمة اللعب الكاملة فيما يتعلق بالعمل الحالي. `episodes` الحقول مستخرجة بالمقارنة مع مجموعة واحدة على الأقل `media` أو `url` لكل مجموعة، يُلعب بها مباشرة `media`فقط في مجموعة واحدة `url`الطابق العلوي `contentItems` تم تشكيله و تشكيله `contentUrl` ويُطلب منها تحويل الطلب، ويوصى بأن تكون الاحتكارات مستقرة. `id` تُرسم الخرائط للسماح باسترجاع المجموعة نفسها بعد تغيير عنوان اللعب.


<div dir="ltr">

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

</div>


## تفاصيل هيئة العودة أو المجموعة الكاملة

وإذا كان الرد الموصى به لا يتضمن سوى استعراضات أولية أو جزء من المسرحية، يتم الحصول على فهرس كامل بالعمل `url` بالإضافة إلى المجالات القائمة `chapter*`، والافتراض التالي هو أن التفاصيل API تعيد الدخول الفعلي إلى `videos`، ويشير كل منها إلى مجموعة واحدة من الرسائل API.


<div dir="ltr">

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

</div>


`chapterUrl` عندما تغادرون مكاناً لطلب العمل `url` يجب تحويل الدليل API باستخدام `chapterUrl` وعندما لا يكون لديكم استعراض مسبق، يأخذ العميل الدليل ويلعب المجموعة الأولى، وعندما ترسمون العرض التمهيدي، يمكن تحميل الدليل بشكل مستقل واسترجاعه، ونقاط العرض، وقطعة التقدم الفعلية المسجلة بشكل منفصل.

<a name="recommendation-pagination"></a>
## إعادة النظر والتقدير

- `recommendFeed.nextRequest` فقط الدفعة الأولى مطلوبة عندما تغادر المكان يمكن أن تستخرج المجموعة الكاملة التالية من العناوين ويمكن استخدامها أيضا `@js:` قراءة الاستجابة الحالية `result`- عضو آخر URLor طلب مقدم من `null`ويجدد المصدر نفسه الطلب الأول ويمكن تغطية تشكيلة التمديد.HTTP وتحدد قاعدة التجديد طريقة الطلب وجسده.
- عندما تضاعف دفعة فارغة أو دفعة كاملة، يمكنك الاستمرار على طول الكاسر طالما لديك طلبات جديدة، وسوف يتم تحميل ثلاثة كحد أقصى من البطاطس في وقت ما، وسوف تجدد الطلبات المتكررة، وفي كل مرة يعود فيها الواجهة إلى المحتوى العشوائي، سيكون من الضروري أيضا التمييز بين الطلبات، على سبيل المثال، وبين معايير الكسر أو الصفحات التي تدعمها الوصلة البينية.
- التحقق من استقرار هوية العمل، وتحديد هويات كتاب اللعب، والروابط في الرد الفعلي، والتحقق من الخفافيش الأولى الفارغة، وكرر الشعار، والقطعة الكاملة من المدخل، والدليل عند الطلب، والتحقق المباشر لا يتحقق إلا من صحة هيكل القواعد.

</div>
