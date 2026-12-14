# Mga selector at value

Ang mga alituntunin ng pagkuha ay sumusuporta sa CSS , XPath , JSONPath , regular, JavaScript , template, ang resulta ay pagsasanib at alternatibong paglabas.Ang makina ay binubuo ang buong ekspresyon, at hindi lamang gumagawa ng isang global `split("||")` para sa JS source code.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` ay maaaring alisin. Kapag ang mga tuntunin ay hindi nagsimula sa `//` , `$.` o iba pang maliwanag na prefix, ang default treatment ay CSS .

### Magtungo sa mga Larangan

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| Postfix | Resulta |
| --- | --- |
| `@text` | Node text, default |
| `@html` | Ang pagkumberte sa node HTML tungo sa nababasang teksto ay nag - aalis ng mga iskrip at purong panghihimasok sa tag |
| `@outerHtml` | Orihinal na Node HTML |
| `@href`、`@src`、`@data-src` | Katumbas na mga Tama |
| `@abs:href` | **compatible accept**: Kasalukuyang resolusyon ay `href` attribute, tunay na absolute URL na pamantayan na ginawa sa pamamagitan ng kasunod na direksiyon/resource proseso |

### Tuwirang basahin ang teksto

Kapag ipinakikita ang pagkakaiba ng sariling teksto ng node sa mga susunod na henerasyon, gamitin ang nakikita `@css:`:

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` ang nagbabalik ng direktang teksto ng elemento mismo, na hindi naglalaman ng sub-elemental na teksto.
- `@textNodes` ang nagbabalik ng direktang teksto node ng elemento; ang mga resulta ng multiple na tumutugmang elemento ay pinagsanib ayon sa normal na mga tuntunin ng talaan.

### CSS Nagkaroon ng Operasyon ang mga Resulta ng Query

Ang mga resultang itinakda ay isinulat pagkatapos ng kumpletong CSS na pili at sa harap ng mambabasa:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Pumili ng isang resulta para sa isang numero, at ang mga negatibong numero ay nabibilang sa dulo.
- Ang `start:end` ay isang dalawang-end range na maaaring idagdag sa `step` .
- `!` Natukoy na mga indise o hanay ang mga Excludes.
- `[-1:0]` Reorder ang mga resulta.
- Ang operasyon ay pinatay para sa kumpletong query resulta at kaya ay hindi maaaring isulat bilang `@css:.group@[1]>a` .

CSS ay maaaring gamitin para sa mga relatibong subselektor:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

Kapag ang mga field ay pinatay relatibo sa kasalukuyang listahan node, ang pagpili ay nagsisimula na may `>` na nangangahulugang ang mga direktang sub-elemental ng kasalukuyang node ay magkatumbas, na ang ibig sabihin ay katumbas ng `:scope > ...` sa kasalukuyang node domain:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` ay humihingi ng anumang susunod na supling sa anumang lalim sa loob ng kasalukuyang node `a` .
- `>a@text` Query lamang ang direktang sub-elemento ng kasalukuyang node `a` 。
- Foreword `>` Ikan's kamag-anak CSS extensions; sa pagitan ng mga pilitor `>` Still normal. CSS Direct subset.

### Ang kasalukuyang node ng listahan mismo ay mahalaga

Ang mga pariralang `searchName` , `discoverName` , `chapterName` ay pinatay na kamag-anak ng kasalukuyang talaan ng mga node.
Ang pagsulat ay depende sa kung pinili ng tagapili ng talaan ang target na elemento.

Kapag ang listahan ng mga node ay panlabas na mga pakete, ang panloob na mga elemento ay ipagpapatuloy:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

List Node ay target na `<a>` , direktang basahin ang kasalukuyang node:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Kasalukuyang makina compatibility `@text` 、 `@html` 、 `@outerHtml` 、 `@href` Maghintay para sa lead. `@` Ito ay nakasulat sa wikang Ingles.
Ngunit ang mga bagong alituntunin ay pare-parehong ginagamit nang walang tingga. `@` Ito ay... `text` 、 `html` 、 `outerHtml` 、 `href` 。
Ang lead `@` ay pangunahing ginagamit para sa halagang suffix sa kumpletong selection device, e. g. `a@text` .

### Hypothetical ng mga Istraktura

Sinusuporta ng makinang de - kuryente ang pinakakaraniwang kayarian sa browser:

- Lokasyon ng mga bata: `:first-child` , `:last-child` , `:only-child` , `:nth-child(...)` , `:nth-last-child(...)`
- Iisang uri: `:first-of-type` , `:last-of-type` , `:only-of-type` , `:nth-of-type(...)` , `:nth-last-of-type(...)`
- Simpleng Pagtakwil: `:not(...)`

`nth-*` Supports integers, `odd` , `even` at pamantayan `An+B` mga pormula:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Posisyon ni Elemento Node, mga sira sa linya at purong teksto sa HTML ay hindi kukuha ng sunud - sunod na numero; `*-of-type`
Kinabibilangan lamang sa pagitan ng parehong mga elementong pang-uri sa iisang magulang na punto.

Ang kasalukuyang browser CSS4 ay hindi kumpleto. `:has(...)` , `:is(...)` , `:where(...)` ,
Ang mga elementong pang-agham tulad ng `:hover` , `:active` , `:checked` at `::before` ay hindi magagamit para sa paggamit sa mga namamahalang-selektor.
Ang mga kasong ito ay dapat palitan ng matatag na pangalan ng klase/ attribute pilitor, gamit ang JavaScript kung hindi maaaring ipahayag ang mga ito.

### Lumang bersiyon CSS Maikli

Mag - ipon para sa pag - aangkat ng dating mga alituntunin:

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

Ang bagong tuntunin ay nagbibigay ng kagustuhan sa pamantayang CSS na pilidor.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` ay maaaring alisin, at awtomatikong matukoy sa simula ng `//` .

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

Ang kasalukuyang makina ay gumagawa ng isang subset ng XPath kailangan para sa resolusyon ng pamamahala, na hindi kumpletong W3C XPath Malinaw na suporta:

- `/` sub-axis, `//` inapong palakol, at `/html/body/...` absolutong landas;
- `[2]` at sa likod ng paggrupo `(//div)[2]` ;
- Attributes tulad ng `[@id="content"]` , `[@data-type="book"]` ;
- Kabilang sa mga propesiya ang `contains(@class, "item")` ;
- Naglalaman ang teksto ng `contains(normalize-space(.), "下一章")` ;
- `and` , `or` mga kombinasyon sa termino;
- `/text()` ang kumukuha ng teksto, `/@href` ang kumukuha ng mga katangian, `/html()` ang nakumberte upang mabasa ang teksto, `/only()` ang gumagamit ng magkakaugnay na panloob na pagbasa ng node.

Huwag hulaan na ang anumang XPath axis, function o masalimuot na salita ay maaari ring gumana. Kung lumampas ka sa nasabing range, gumamit ng CSS o `@js:` sa halip, at patunayan ito sa pamamagitan ng isang tunay na tugon.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` ay maaaring alisin, ang pag-unlaping ay hindi sensitibo.

Kuning muli ang mga halaga para sa bawat JSON bagay sa talaan:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Regular na halaga

** Ang lumang bersyon ay tumutugma**: ang isang regular na posporo ay maaaring makuha mula sa kasalukuyang teksto simula sa `:` :

```text
:第\d+章
```

Ang mga komplikadong positibo ay nagmumungkahi ng mga kapalit na tuntunin o JSs , na mas madaling basahin.

## Pinagsama - samang mga Resulta ang `&&`

`&&` ang magpapatupad sa lahat ng sangay at makapagpapatibay sa mga resulta:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

Mayroong dalawang magkaibang uri ng mga kayariang kard na kumakapit sa parehong pahina. ito ay hindi isang "intereksyon" ng CSS , kundi kombinasyon ng mga resulta ng mga alituntunin.

## Stagger Merge `%%`

Ang `%%` ay magkakaroon ng isang resulta sa pagkakasunud-sunod ng mga sanga hanggang sa maubos ang lahat ng mga sanga:

```text
.primary%%.secondary
```

Kung kapuwa sila kapuwa babalik `[A1, A2]` at `[B1, B2, B3]` ayon sa pagkakasunod, ang resulta ay:
`[A1, B1, A2, B2, B3]` . Ito ay ginagamit upang ingatan ang koleksyon ng pahilis na ekspresyon ni Legado, na hindi katumbas ng `&&` .

## Alternatibong Pagbabalik `||`

`||` ang mag-host mula kaliwa pakanan at ibabalik ang unang non-walang-sala na resulta:

```text
.primary-title@text||h1@text||title@text
```

Hindi katunggali ang JS `||` :

```javascript
@js:result.name || "未知名称"
```

Makikilala ng tagatipon ang separator sa quota marks, brackets, bagay, hanay at regular na panloob at hindi bulag na mababahagi.

## Tanikala JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Kaayusan ng pagpapatupad:

1. `.bookname>a@href` ang unang bumalik sa talaan ng URL.
2. `@js:` ang hiwalay na paglalapat para sa bawat URL sa talaan.
3. Ang bawat JS `result` ay ang kasalukuyang nag-iisang URL strando.
4. Ang halaga ng pagbabalik ng bawat JS ay pinagsasama sa huling talaan.

Kung nais mong iproseso agad ng JS ang buong talaan, magsimula sa `@js:` , tawagan ang napili sa JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

Maaari mo ring patuloy na bigyan ang JS ng halaga sa pagbabalik sa isang follow-up analyst.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

Ang pagkakasunud - sunod ng pagpatay ay: Ang JS ang unang pumapatay at bumabalik JSON string o bagay, pagkatapos `@json:$..url`
Kunin ang lahat ng photo address mula sa return na ito. Ang tag sa kasunod na yugto ay dapat na nasa JavaScript itaas na layer; nakasulat sa mga strando,
`@json:` sa loob ng regular, bagay o tungkulin ay hindi gagamitin bilang isang stage separator.

## String template `{{...}}`

```text
作者：{{.author@text}}
```

Ang maraming listahan ng mga pamantayan ay binubuo ng indise:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

Kung magkaiba ang haba ng dalawang talaan, ang resulta ay isang mas maikling talaan.

## Pinalitan ang `##`

Pahiwatig:

```text
规则##正则##替换文本##是否只替换第一个
```

Halimbawa:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- Huwag sumulat ng isang kahaliling teksto upang alisin ang posporo.
- Ang huling parapo `true` ay nagpapahiwatig ng pagpapalit lamang ng una; `false` o pagtanggal ng lahat ng mga kapalit.
- Palitan ang teksto bilang suporta sa `$1` at `${1}` na grupong bihag.
- `##` ang susuriin bilang isang nangungunang balarila, at iminumungkahi na palitan ng JS sa isang napakasalimuot na panahon.

Halimbawa, sa pagsulat ng JSON , ang negatibong pagkakalas sa regular na pamamahala ay dumadaan sa isa pang JSON na kumbersiyon.
`.txtnav@html` sa `dingdianzww.org` :

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON decoded, ang aktuwal na positibo ay `dingdianzww\.org` . `@` ay ang Ikan rule separator, na direktang isinulat
Ang `@` ay sapat na; huwag isulat `\@` , na hindi legal na konbersiyon JSON .

## Pagkakaiba sa Pagitan ng Listahan at ng String

- larangan ng listahan.
- Ang larangan ng pagpapahalaga ay nagbabalik ng maraming kuwerdas.
- Kapag ang isang panloob na tawag ay nangangailangan ng isang solong strando, ang multiple na halaga ay konektado sa dalawang espasyo.
- Huwag umasa sa JS upang awtomatikong i-ikot ang elementong bagay sa JSON . Ang HTML node na tumatawid sa hangganan ng JS ay ipinapahayag sa isang strandong HTML .
