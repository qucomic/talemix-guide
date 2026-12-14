<div lang="ar" dir="rtl">

# المحدِّدات والقيم

The extraction rules support CSS, XPath, JSONPath, regular, JavaScript, template, result merge and alternative exit and the motor compiles the whole expression, and does not simply do a global `split("||")` for JS source code.

## CSS


<div dir="ltr">

```text
@css:.book-item
.book-item
```

</div>


`@css:` يمكن حذفها، وعندما لا تبدأ القواعد بـ `//` أو `$.` أو غير ذلك من الشروط المسبقة الصريحة، يكون العلاج الافتراضي CSS.

### خذ الحقول


<div dir="ltr">

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

</div>


| الوظيفة | النتيجة |
| --- | --- |
| `@text` | النص الرمزي، التقصير |
| `@html` | تحويل رقم HTML إلى نص قابل للقراءة يزيل النصوص والتدخل النقي |
| `@outerHtml` | Original Node HTML |
| `@href`、`@src`、`@data-src` | المراسلون |
| `@abs:href` | ** مركب متوافق**: القرار الحالي هو `href` سمة، مبدئي حقيقي رقم URL موحّد بعد ذلك عن طريق العنوان/عملية الموارد |

### القراءة المباشرة

عندما يميّز النص الخاص بالشعار عن نص الأجيال القادمة، يستعمل الظاهر `@css:`:


<div dir="ltr">

```text
@css:#content@ownText
@css:#content>p@textNodes
```

</div>


- `@ownText` يعيد النص المباشر للعنصر نفسه، الذي لا يتضمن نص العلاوات الفرعية.
- `@textNodes` يعيد النص المباشر للعنصر؛ وتدمج نتائج العناصر المتعددة المطابقة وفقا لقواعد القائمة العادية.

### عمليات مجموعة نتائج محدِّد CSS

وتُكتب النتائج المُحدَّدة بعد الاختيار الكامل للمادة CSS وقبل القراء:


<div dir="ltr">

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

</div>


- اختيار نتيجة لرقم واحد، وتحسب الأرقام السلبية في نهاية المطاف.
- `start:end` هي مجموعة من الجملتين يمكن إضافتها إلى `step`.
- `!` باستثناء فهرس أو نطاقات محددة.
- `[-1:0]` إعادة ترتيب النتائج.
- وقد نفذت العملية من أجل التوصل إلى نتيجة كاملة للاستفسار، وبالتالي لا يمكن كتابتها على أنها `@css:.group@[1]>a`.

CSS يمكن استخدامه للموصلات الفرعية النسبية:


<div dir="ltr">

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

</div>


وعندما تنفذ الحقول بالقياس إلى القائمة الحالية، يبدأ الاختيار برقم `>` بمعنى أنه لا يضاهى سوى المعالم الفرعية المباشرة للرقم الحالي، أي ما يعادل `:scope > ...` في مجال العقد الحالي:


<div dir="ltr">

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

</div>


- `a@text` يطلب أي انحراف مستقبلي في أي عمق في العقد الحالي `a`.
- `>a@text` Query only the direct sub-elements of the current node `a` sion
- تصدير `>` قريب (إيكان) CSS التمديدات؛ بين المختارين `>` ما زال طبيعياً CSS الغواصة المباشرة.

### عُقد القائمة الحالي نفسه يأخذ قيمة

The wordss `searchName`, `discoverName`, `chapterName` are executed relative to the current list nodes.
وتتوقف الكتابة على ما إذا كان مختار القائمة قد اختار العنصر المستهدف.

وعندما تكون العبوات المدرجة في القائمة عبوات خارجية، يتعين مواصلة العناصر الداخلية:


<div dir="ltr">

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

</div>


القائمة رقم هي بالفعل الهدف `<a>`، ويقرأ مباشرة العقد الحالي:


<div dir="ltr">

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

</div>


المحركات الحالية تتوافق مع `@text`، `@html`، `@outerHtml`، `@href` انتظروا القيادة `@` إنها مكتوبة بالإنكليزية
لكن القواعد الجديدة تستخدم بشكل موحد بدون دليل `@` إنه... `text`、`html`、`outerHtml`、`href`。
The lead `@` is used mainly for the value suffix in the complete selection tool, e.g. `a@text`.

### البنية الأساسية

محرك القاعدة يدعم أكثر الافتراضات الهيكلية شيوعاً في المصفح:

- مكان الأطفال: `:first-child`، `:last-child`، `:only-child`، `:nth-child(...)`، `:nth-last-child(...)`
- نفس النوع: `:first-of-type`, `:last-of-type`, `:only-of-type`, `:nth-of-type(...)`, `:nth-last-of-type(...)`
- الاستبعاد البسيط: `:not(...)`

يدعم `nth-*` الأعداد الصحيحة و`odd` و`even` وصيغ `An+B` القياسية:


<div dir="ltr">

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

</div>


موقف ايمنت نود، استراحة خطية ونص نقي في HTML لن تأخذ الأرقام التسلسلية؛ `*-of-type`
يحسب فقط بين نفس العناصر الملصقة في نفس النقطة الوالدية.

دعم محدِّدات CSS الحديثة محدود. قد تختلف نتيجة `:has(...)` و`:is(...)` و`:where(...)` عن المتصفح.
وعناصر النبض مثل `:hover` و`:active` و`:checked` و`::before` غير متاحة للاستخدام في محرري القواعد.
وينبغي الاستعاضة عن هذه الحالات باسم/مختار ثابت من الفئة، باستخدام رقم JavaScript إذا تعذر التعبير عنها.

### النسخة القديمة CSS

فيما يتعلق باستيراد القواعد القديمة:


<div dir="ltr">

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

</div>


والقاعدة الجديدة تعطي الأفضلية للمختار المعياري رقم CSS.

## XPath


<div dir="ltr">

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

</div>


`@xpath:` يمكن حذفها، وتحديدها تلقائيا في بداية عام `//`.


<div dir="ltr">

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

</div>


المحركات الحالية تنتج مجموعة فرعية من XPath مطلوبة من أجل حل القاعدة، وهي ليست كاملة من طراز W3C XPath محرك، دعم واضح:

- `/` Sub-axis, `//` descendant axes, and `/html/body/...` absolute path;
- `[2]` وخلف التجميع `(//div)[2]`؛
- (أ) خصائص مثل `[@id="content"]`، `[@data-type="book"]`؛
- وتشمل الممتلكات `contains(@class, "item")`؛
- ويتضمن النص `contains(normalize-space(.), "下一章")`؛
- `and`, `or` combinations in the term;
- `/text()` يأخذ النص، `/@href` يأخذ الممتلكات، `/html()` يتحول إلى نص قابل للقراءة، `/only()` يستعمل قراءة متطابقة داخلي.

لا تَحْزرْ أيّ XPath كما يمكن للمحور أو الوظيفة أو الكلمات المعقدة أن تعمل إذا تجاوزت النطاق المذكور أعلاه، استخدم CSS أو `@js:` بدلا من ذلك، والتحقق منه مع استجابة حقيقية.

## JSONPath


<div dir="ltr">

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

</div>


`@json:` قد يُحذف، ولا يكون التثبيت حساساً.

استخرج القيم من كل كائن JSON في القائمة:


<div dir="ltr">

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

</div>


## القيمة العادية

** النسخة القديمة متوافقة**: يمكن الحصول على تطابق منتظم من النص الحالي ابتداء من عام `:`:


<div dir="ltr">

```text
:第\d+章
```

</div>


وتُوصى بالإيجابات المعقدة بقواعد بديلة أو JSs، وهي قواعد أكثر قابلية للقراءة.

## النتائج مجتمعة `&&`

`&&` سينفذ جميع الفروع ويوحد النتائج:


<div dir="ltr">

```text
.newbook_list&&.articlegeneral
```

</div>



<div dir="ltr">

```text
.newbook_title>a@text&&.p2>.blue@text
```

</div>


هناك نوعان مختلفان من هياكل البطاقات تنطبقان على نفس الصفحة، ليست "تقاطع" من عام CSS، بل مجموعة من نتائج القواعد.

## Stagger Merge `%%`

`%%` سوف تأخذ نتيجة واحدة في ترتيب الفروع إلى أن تستنفد جميع الفروع:


<div dir="ltr">

```text
.primary%%.secondary
```

</div>


وإذا عاد كلاهما `[A1, A2]` و`[B1, B2, B3]` على التوالي، فإن النتيجة هي:
`[A1, B1, A2, B2, B3]` هو مستعمل للحفاظ على النسيج من تعبير ليغادو المذهول، الذي لا يساوي `&&`.

## البديل `||`

`||` سينفذ من اليسار إلى اليمين ويعيد أول نتيجة غير فارغة:


<div dir="ltr">

```text
.primary-title@text||h1@text||title@text
```

</div>


لا يتعارض مع عامل JavaScript `||`:


<div dir="ltr">

```javascript
@js:result.name || "未知名称"
```

</div>


وسيحدد المجمّع المفصل في علامات الأسعار، والأقواس، والأجسام، والصفائف، والداخليات العادية، ولن يفرق العميان.

## Chain JavaScript


<div dir="ltr">

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

</div>


ترتيب التنفيذ:

1. `.bookname>a@href` يعيد قائمة URL أولاً.
2. `@js:` تنفذ تنفيذاً مستقلاً لكل URL في القائمة.
3. وكل ورقة من الورقة المشتركة `result` هي الخيط الوحيد الحالي البالغ URL.
4. تُدمج القيمة التي يعيدها كل تنفيذ لـJavaScript في القائمة النهائية.

إذا أردتم أن تجهزوا جميع القائمة في وقت واحد، تبدأوا بـ `@js:`، اتصلوا بالاختيار في الورقة المشتركة:


<div dir="ltr">

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

</div>


ويمكنكم أيضاً أن تواصلوا إعطاء قيمة العودة للورقة المشتركة لمحلل متابعة.


<div dir="ltr">

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

</div>


يُشغَّل JavaScript أولًا ويعيد نص JSON أو كائنًا، ثم يقرأ `@json:$..url` النتيجة.
خذ جميع العناوين الضوئية من قيمة العودة هذه يجب أن تكون العلامة في المرحلة التالية على الطبقة العليا JavaScript؛ مكتوبة في الخيوط
`@json:` داخل النظام أو الجسم أو الوظيفة لن يُستخدم كمنفصل عن المرحلة.

## النموذج الأولي `{{...}}`


<div dir="ltr">

```text
作者：{{.author@text}}
```

</div>


وتُجمع قيم القائمة المتعددة حسب المؤشر:


<div dir="ltr">

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

</div>


وإذا كان طول القائمتين مختلفين، فإن النتيجة هي قائمة أقصر.

## Replacing `##`

الشكل:


<div dir="ltr">

```text
规则##正则##替换文本##是否只替换第一个
```

</div>


مثال:


<div dir="ltr">

```text
.title@text##\s+## ##false
text##book##novel##true
```

</div>


- لا تكتبي نص بديل لحذف المباراة
- وتشير الفقرة الأخيرة `true` إلى الاستعاضة عن الأول فقط؛ أو `false` أو إغفال جميع الإحلال.
- يستعاض عن النص المؤيد لمجموعات الأسر البالغ عددها `$1` و `${1}`.
- `##` سيجري تحليلها على أنها جدول زمني رفيع، ويوصى بالاستعاضة عنها بالورقة المشتركة في وقت معقد جداً.

عند الكتابة JSON، يمر الاصطدام السلبي في القاعدة العادية بتحويل آخر قدره JSON، على سبيل المثال، التصفير
`.txtnav@html` من أصل `dingdianzww.org`:


<div dir="ltr">

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

</div>


JSON تم تفككها، والإيجابية الفعلية هي `dingdianzww\.org`. `@` هي فصل حكم إكان، مكتوب مباشرة
`@` كافية؛ لا تكتب `\@`، وهو ليس تحويلا قانونيا JSON.

## الفرق بين القائمة والخطة

- حقل القائمة
- حقل القيمة يعيد خيوط متعددة
- عندما تتطلب مكالمة داخلية سلسلة واحدة، تكون القيمة المتعددة مرتبطة في مكانين.
- ولا تعتمد الورقة المشتركة على تحويل العنصر تلقائياً إلى JSON، وقد أُعرب عن العقد رقم HTML الذي يعبر حدود الورقة المشتركة في سلسلة من المواد HTML.

</div>
