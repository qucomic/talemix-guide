<div lang="ar" dir="rtl">

# تقسيم الصفحات والجلسات

وتحتوي القواعد على أربع صفحات مختلفة: استراحة بحث، وكسر في الاكتشاف، وصفحة فصلية للمحتويات، وفتح صفحة للجزء الرئيسي من الفصل نفسه، وهي ليست بالضبط نفس نوع المدخلات، وتهيئة الظروف ووقفها.

## صفحات البحث

### الطريقة الأولى: يتولى `searchUrl` إدراج `$page`


<div dir="ltr">

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

</div>


`searchNextUrl` If `searchUrl` contains `$page` or `searchPage`, the motor will reassess `searchUrl` when the user requests the next page.

### الطريقة الثانية: استخراج الصفحة التالية من الاستجابة الحالية


<div dir="ltr">

```json
"searchNextUrl": "a.next@href"
```

</div>


إذا كان `searchNextUrl` محدِّدًا من نوع CSS أو XPath أو JSONPath أو JavaScript، فإنه يعمل على استجابة صفحة البحث الحالية. يُستخدم عنوان البحث الحالي باعتباره `baseUrl` لحل الروابط النسبية:


<div dir="ltr">

```html
<a class="next" href="page-2.html">下一页</a>
```

</div>


الصفحة الحالية هي `https://example.com/search/index.html` والصفحة التالية هي `https://example.com/search/page-2.html`.

وإذا عاد المختار إلى قيم متعددة، فإن المحرك لن يستخدم إلا أول غير فارغ من طراز URL، وينبغي للمختار أن يضرب الصفحة التالية على وجه الدقة وألا يضرب وصلات مثل الصفحة السابقة في الوقت نفسه.

The `@js:` of `searchNextUrl` belong to the page extraction rule. The next page URL string should be returned and the requested object should not be returned.

### الأسلوب الثالث: `searchNextUrl` هو النموذج


<div dir="ltr">

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

</div>


عندما لا تبدو مثل المختار، تفعل ذلك عن طريق نموذج العنوان.

## استراحة للصفحة السرية

وتبين أن استراحة الصفحات مماثلة لصفحة البحث:


<div dir="ltr">

```text
分类::全部::/list/$page
```

</div>



<div dir="ltr">

```json
"discoverNextUrl": ".next@href"
```

</div>


- `discoverNextUrl` Empty and Current Category URL Ham `$page` / `searchPage` / `{{page}}`, re-evaluate the classification on the next page URL pir
- `discoverNextUrl` مستخرجة من الرد الموجود حالياً عندما يتم الاختيار.
- يمكن أن يستخدم الطلب المنظم للصفحة الأولى POST، وأن تستخدم الصفحات التالية GET عبر الروابط المستخرجة من الصفحة.
- يجب أن يعيد `@js:` في الحقل `discoverNextUrl` سلسلة عنوان URL بدل كائن طلب.

## `@js:` درجة وجدت

`discoverUrl` عند بداية عام `@js:`، ستقومون أولاً بتنفيذ الورقة المشتركة، ثم تحولون قيمة العودة إلى قائمة الفئات، ثم تسويونها عن طريق الإرث `::`:


<div dir="ltr">

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

</div>


السماح بالعودة:

- سلسلة واحدة؛
- (أ) قائمة دقيقة بالخيوط/الأهداف؛
- (أ) الغرض الهيكلي من الطلب (تُحفظ القيمة المطلوبة كفئة)؛
- `null` يشير إلى عدم وجود تصنيف.

The wrong old act is to divide the source code by `::` before implementing JS. The current classifier first checks `@@DiscoverRule:`, then starts with `@js:`, and lastly leaves the legacy string.

## صيغة الاستكشاف الجديدة `@@DiscoverRule:`

عناوين الجمع بين الوراثة والمرشحات المتعددة الخط:


<div dir="ltr">

```javascript
@js:
`${host}/booklist?${params.join("&")}`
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
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

</div>


ويمكن استخدام تعبير عن عنوان الشلالات:

- `host`: اسم النطاقات الخاضعة للسيادة؛
- `rules`: `{name,key,option,value}` مختار حاليا لكل خط؛
- `values.筛选键`: Press `key` to read the currently selected value of the line, e.g.
  `values.area`、`values.year`；
- `params`: List of parameters like `key=value`.

ويمكنكم أيضا أن تعيدوا سلسلة من الـ URL أو أي شخص لديه طلب رقم `url`/`headers` تشكيلة الشلالات البالغة JSON هي `rules`، متوافقة أيضا مع الأسماء المستعارة `list`.

ويمكن أن يستخدم تعبير " هطول " الحالي رقماً دينامياً للصفحة مباشرة، وسيبقي التطبيق تعبيراً عن الكسر في الصفحات عند إرسال الطلب فعلياً.
واستنادا إلى الصفحة الحالية، يمكن تلقائيا تحويل صفحتي GET URL و POST إلى:


<div dir="ltr">

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

</div>


وتُدعم إجازات الصفحات التالية:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- وتدعم الخوارزميات المحدودة أيضاً المبردات والمعقوفتين و`+ - * / %` ولا تطبق التعسف JavaScript.

فعلى سبيل المثال، الواجهة البينية POST JSON التي تبدأ من صفر وتستعمل المعادلات:


<div dir="ltr">

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

</div>


`discoverNextUrl` عندما يُترك فارغاً، سيُستخدم الطلب الحالي طالما أن طلب الدمج يتضمن تعبيراً عن الكسر في الصفحة
وتولِّد مجموعات التجمُّع والتصفية طلباً كاملاً للصفحة التالية، إذا عاد الموقع الشبكي إلى الرابط التالي بالرد عليه، أو في الصفحة التالية.
ولا يمكن وصف الخوارزميات في التعبير عن عدد الصفحات ثم ملئت في عام `discoverNextUrl`؛ ولا تزال لها أولوية أعلى عندما لا تكون فارغة.

### مجموعة ملفات

وعندما يتعين فحص القنوات من المستوى الأول، مثل الأفلام، والمسلسلات التلفزيونية، والصور، وما إلى ذلك، بصورة مستقلة، فإنها ستكون في الطابق العلوي.
For `rules` يصبح نصها كما يلي: `groups`لدى كل مجموعة فرعية فريق خاص بها `rules`:


<div dir="ltr">

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

</div>


ويمكن استخدام أشكال التعبير الجماعي بالإضافة إلى `host` و`rules` و`params`:

- `group.id`: تحقيق الاستقرار في القناة الحالية من المستوى الأول؛
- `group.name`: يُظهر المستوى الحالي للقناة الأولى الاسم؛
- `group.path`: مسار القناة على سبيل المثال؛
- `group.自定义字段`: حقول نصية أو رقمية مخصّصة في كائن المجموعة، باستثناء `rules` و`list`.

وعندما يستخدم الموقع بارامترات ثابتة للموقع بدلا من بارامترات الاستفسار، يمكن اختيار القيمة المختارة بحلول عام `values.筛选键`
- عضو آخر


<div dir="ltr">

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

</div>


تطبيقاً لعرض القناة الأولى في الصف الأول فقط خط التصفية للقناة الحالية وإبقاء كل واحد على حدة
آخر مجموعة مختارة من القناة، لا تزال المجموعة الوحيدة الأصلية البالغة `rules` على المستوى الأعلى متوافقة.

## واللعبة القصيرة توصي بالتجديد.

فقط `recommendUrl` مهيأة للاستمرار `discoverNextUrl`التي يمكن أن تستخدم نموذج فتحة الدخول عندما تكون فارغة عندما يتم تشكيلها `recommendFeed`الطلب التالي يولده استقلال مستقل `nextRequest` والطلب الأول فقط يقدم عندما يكون فارغا. [واللعبة القصيرة توصي بالتجديد.](11-short-drama-recommendations.md#recommendation-pagination)。

## الفصل كتالوج الصفحة


<div dir="ltr">

```json
"chapterNextUrl": ".right>a@href"
```

</div>


عملية تحميل الأدلة:

1. الصفحة 1
2. Parsing and add the current page chapter immediately.
3. إخطار وحدة التفتيش المشتركة بقائمة الصفحات المحملة والأقسام الحالية.
4. استخدم `chapterNextUrl` للعثور على الصفحة التالية من الصفحة الحالية.
5. وما دامت الصفحة التالية غير فارغة ولم تزر، فإنها ستستمر.

** ليس لقائمة الفصول حد ثابت قدره 20 صفحة**، وهي توقف الدورة عن طريق زيارة مجموعة الـ URL، وهي ثقيلة بموجب الفصل URL.

إذا كل صفحة من الموقع و بين الصفحات يعودون بـ "الفصل الأخير قبل "


<div dir="ltr">

```json
"chapterSourceOrder": "desc"
```

</div>


وسيحتفظ الطلب بنظام المنشأ في التحميل ويحول الدليل بأكمله إلى نظام القراءة الموحد الجديد بعد التحميل.
`@css:...@[-1:0]` لا يرد سوى اختيار واحد في صفحة واحدة ولا يعبر عن إعادة ترتيب كامل للدليل عبر الصفحات.

`chapterNextUrl` يمكن أن يكون أيضا نموذج عنوان:


<div dir="ltr">

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

</div>


ولكن إذا عاد الموقع مرة أخرى أي عدد صفحات إلى مختلف URL على الصفحة الأخيرة، النقي `$page` النموذج لا يعرف تلقائياً متى ينتهي، الأولوية تمنح للعلاقة الحقيقية في الصفحة التالية.

عندما `chapterNextUrl` هو CSS, XPath, JSONPath أو `@js:`وهو يستجيب للجدول الحالي للمحتويات الصفحة؛ والصلة النسبية مع عنوان صفحة الدليل الحالي في الصفحة `baseUrl`فقط أول غير فارغ URL يُستخدم عندما تُعاد قيم متعددة.

## جزء من النص

مثال لموقع يقسّم الفصل إلى صفحات مثل 1_2.html و1_3.html:

الصفحة العادية تسمح لك بقراءة الصفحة التالية مباشرة من CSS:


<div dir="ltr">

```json
"contentNextUrl": "a.next@href"
```

</div>


JavaScript يلزم الحكم عليه وفقا لنص الوصلة أو هيكل الصفحات:


<div dir="ltr">

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

</div>


CSS, XPath, JSONPath and `@js:` are all responding to the current text break. Relative links are deciphered with the current page break address `baseUrl` ; if multiple values are returned, the first non-empty URL is used. Here JS `result` is HTML, `baseUrl` is the current page break and `page` is the number of the page to be requested.

الشروط الحالية للحماية:

- `contentNextUrl` توقف عند إعادة `null` / خيط فارغ؛
- وتتوقف الصفحة القادمة URL في نفس الوقت الذي توقف فيه الصفحة الحالية URL؛
- صفحة جديدة `contentItems` للتوقف عندما تكون فارغة؛
- ** الحد الأقصى الحالي البالغ 20 صفحة الوارد في الجزء الرئيسي من الفصل نفسه**. وهذا هو الحد الأقصى للحماية بالنسبة للجزء الرئيسي من الفصل، وليس الحد الأقصى لعدد صفحات دليل الفصل.

## كسر اللوبي

وتسجل صحيفة " البحث والإنقاذ " التوقيع المطلوب، الذي يشمل الأسلوب URL والجسد، وإذا قدمت الصفحة التالية طلبات متطابقة، سيُبلغ عن `paginationCycle` بدلاً من إعادة غير محدودة.

صفحة الدليل توقف الدورة بوصولها إلى URL، ويجب أن تُنشئ صفحة الاستراحة العنوان التالي.

## `result` و`lastResult`

مبدأ التفاهم:

- ** قاعدة الإضافات**: `result` ناتجة عادة عن المرحلة السابقة URL.
- ** قاعدة التعادل**: `result` هي القيمة الوحيدة للرد الحالي، أو القائمة الحالية أو أعلى السلسلة.
- `lastResult` Retain upstream process results so that the current rules even if `result` Change it to HTML / Subnode, upstream address still available.

فعلى سبيل المثال، قد تحتوي صفحات الفصل على كل من محتوى " القراء فورا " والمستوى التالي للصلة، ويمكن أن يختار `contentItems` الحالي `result` أو `lastResult` من الصفحة.

## JS Session Range

- `loadJs` يُؤدى مرة في الدورة الأولى.
- وقبل تنفيذ كل قاعدة، سيجري تحديث المتغير العالمي.
- ويمكن تحميل دليل للأشغال ويمكن تحميل الهيئة لتقاسم جلسات سير العمل المرئية، بحيث يمكن استخدام المتغيرات العالمية التي حددتها الورقة المشتركة لاحقاً.
- فالقواعد المختلفة والعمليات المتزامنة لا تتقاسم الأشياء العالمية.
- وستدمر الدورة عندما تغادرون العملية المناظرة، ولا تنقذوا المعلومات الدائمة عن الدخول مع متغير عالمي للورقة المشتركة، وينبغي أن تدار دورة قطع الأشجار في دورة كوكي.

</div>
