# Pag-troubleshoot

Ang pagkakamali ng tuntunin ay dapat suriin sa yugto ng pagpapatupad, sa halip na paulit-ulit na muling-pili kapag ang “failure upang magkarga ng  loadi”. Ang isang data chain ay karaniwang:

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## Limang pagsubok muna.

1. `host` ay purong URL , hindi ang link ng Markdown.
2. Ang kahilingan ng address ay sa wakas umabot sa inaasahang pahina at muling ipina-redirect sa login, realityate o 404 pahina.
3. `*List` Mahahanap man o hindi ang mga node.
4. Sa isang node, `*Name` at `*Result` Ang mga makina ay mag - aalis ng mga pangalan o mga bagay na walang laman URL na walang laman.
5. Kung ang isang kamag-anak URL ay dapat may kaugnayan sa kasalukuyang pahina, sa halip na simpleng strando na binabaybay `host` .

## Natagpuang klasipikasyon na nagtatanghal ng JS source code o `${theme.name}`

Ang dahilan ay karaniwang `discoverUrl` na hindi muna papasok sa JS pagpapatupad, o ang mga alituntunin ay hindi talaga nagsisimula sa `@js:` .

Inspeksiyunin:

- Kung may puwang lamang bago ang `@js:` ;
- Hindi tama ang pagkakasulat nito bilang `@js` / `@JS ` / full-angle imprint;
- Ang JS sa wakas ay nagbabalik ng `频道::分类::URL` string o talaan;
- Kung ang di - maipaliwanag na bilang na `theme` ay maling ginagamit sa isang strando.

Ang kasalukuyang pagkakasunud-sunod ng klasipikasyon ay: `@@DiscoverRule:` → sa simula `@js:` → pamana `::` .

## `FormatException: Unexpected character ... (async() => {`

Ito ay nangangahulugang JavaScript source code ay ipinadala sa JSON finaler sa halip na JS running time.

Karaniwang mga sanhi:

- Hindi sinusuportahan ng mga field ang JS kundi basta naglalabas ng JS source code;
- Dapat itong isulat noong `@js:` nang walang panlapi.
- Muling tininigan ng tumatawag ang bagay na kinauuwian ng JS.

## `Converting object to an encodable object failed: Instance of 'Element'`

Ang ibig sabihin ay HTML , `Element` mga bagay ay direktang ipinadadala sa JSON hangganan. Ang pagtawid sa hangganan ng JS ay dapat magpasa ng mga strando, array o JSON mga bagay na walang Dart/ HTML DOM mga bagay.

Paunang gamit:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

o bago ang JS `@text` / `@html` / `@outerHtml` / `@href` ang isang node ay nagiging isang strando.

## `ReferenceError: 'xxx' is not defined`

Suriin muna ang JS domain:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Ililipat ang variable na deklarasyon sa labas ng `if` . Kung ang isang tungkulin ay hindi umiiral, suriin na `loadJs` ay matagumpay na inisyal at ang pangalan ng function ay hindi pabagu-bago.

## `TypeError: not a function`

Karaniwang mga sanhi:

- Kalimutan `await css(...)` , tawagin ang Pangako `.join()` / `.map()` ;
- Tawagin ang hindi pa naipaliwanag na `loadJs` na tungkulin;
- Isaalang-alang ang mga array na ibinalik ng `httpByte` bilang mga bagay na `{bytes}` ;
- `result` ng chain JS ay isang solong strando, kung saan ang mga tungkulin lamang ng array-based business ang tawag.

## `SyntaxError: unexpected token '<'`

Karaniwan na:

```javascript
JSON.parse(result)
```

Gayunman, `result` ay aktuwal na maling pahina/entry page sa simula `<!DOCTYPE html>` . Checking requests URL , HTTP , Cookie, Referer, User-Agent at `fetchMode` .

## HTTP 404. ito ay nasa direksiyon. `%40js%3A...` .

Ito ay nangangahulugan na ang isang buong parapo `@js:` ay ginagamit bilang isang URL strando at ay codeed URL .

Inspeksiyunin:

- Ang JS ay nakasulat sa address field (hal. g.) `contentNextUrl` ) sa halip na normal na larangan ng attribute;
- Kung talaga bang nagsisimula ito sa `@js:` ;
- Ginagamit man o hindi ang bagong bersiyon ng makina na sumusuporta na sa direksiyong JS.

## Ang talaan ay hindi tumutugma, ngunit ang lumang bersyon ay tumutugma.

Halimbawa:

```text
.newbook_list&&.articlegeneral
```

Kasalukuyang suporta para sa `&&` pinagsama-sama. kung walang resulta:

1. Sinusuri kung ang kasalukuyang tugon ay talagang naglalaman ng dalawang node na ito.
2. Tingnan kung mayroon kang desktop page at ang mga tuntunin ay isang mobile version selector, o ang kabaligtaran nito.
3. Check User-Agent, Cookie at ang panghuling URL .
4. Sa hiwalay na pagsubok `.newbook_list` at `.articlegeneral` .

## May mga list node, subalit ang pahina ay hindi pa rin nagsasabi ng nilalaman

Ang talaan ng mga gawa ay nangangailangan ng `name` at `result` upang maging epektibo sa parehong panahon; ang kabanata ay nangangailangan ng `chapterName` , at `chapterResult` o `chapterPayload` ay may hindi bababa sa isang fakultad.

Isang pagsubok:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

Ang talaan ay pareho.

## `chapterUrl` Walang natitirang kabanata.

`chapterUrl` Kung aalis ka sa kalawakan, karaniwan nang mamanahin mo ang mga detalye ng iyong gawa.

- `searchResult` / `discoverResult` ang talaan ng nilalaman na pahina;
- `chapterList` ang maling kayarian ng pahina;
- Kabanata API o iba pang URL kung saan kinakailangan ang oras `chapterUrl`;
- Ang Pahina ay nangangailangan ng WebView sesyon sa pagsasalin o login.

## Ang pahina ng directory ay laging nakakarga

Ang directory ay tutuloy habang `chapterNextUrl` ay nagbabalik ng bagong unvised URL . Kung ang isang purong `$page` template ay gagamitin, ang server ay babalik ng isang kopyang pahina para sa super-larang numero, URL ay iba at ang makina ay hindi maituturing na tapos ng URL .

Iminumungkahi ang isang tunay na kawing mula sa pahina hanggang sa susunod na pahina:

```json
"chapterNextUrl": ".next@href"
```

Ang huling pahina ay hindi likas na humihinto sa `.next` .

## `paginationCycle`

Ang paraan + URL + katawan ay eksaktong pareho ng hiniling na pahina. Checks kung `$page` ay aktuwal na kasangkot sa URL / body kalkulasyon, o kung ang susunod na pahinang pili ay mali tungkol sa kasalukuyang link.

## Humiling ng panahon, ibalik ang mga detalye sa pahinang mas matagumpay

Ang timeout ay isang bigong kahilingan, hindi isang tuntunin-based gradwadong kamalian sa balarila.[kailangan ng sanggunian] Ang pag-ikot sa mga pahina at detalye ay dapat gumamit ng parehong sesyon ng alituntunin at retrityable kabanata content provider.

Dapat pa ring suriin ng awtor ng tuntunin:

- (b) Kung limitado ang bilis ng lugar;
- Kung ang Referer/Cookie/User-Agent ay pinananatili sa cross-chapter na kahilingan;
- Ang JS ay walang paghihintay o walang hangganang siklo sa loob ng higit sa limang segundo.

## Panonood ng mga Tsino

Ang mga discrepancies ay nangyari sa panahon ng tugong decodering phase, hindi nauugnay sa CSS / XPath .

Kaayusan ng pagproseso:

1. Tignan HTTP `Content-Type` Lumangoy.
2. Hinango HTML `<meta charset="gbk">` o XML Encoding.
3. Isulat sa maikli ang `responseEncoding: "gbk"` sa naka-ayos na kahilingan.
4. Kung ang salitang search ay GBK din , isulat `requestEncoding: "gbk"` .

Huwag lamang magsulat ng pamana `encoding: "gbk"` kundi ipagpalagay na ang tugon ay dapat i-decode ng GBK ; ito ay isang request code alyas.

## Sawi ang Pagpapakita ng Pasan

Tatlong antas ng pagsisiyasat:

1. URL Examine: `contentItems` Bumalik ng tama URL o `{url,...}` .
2. Kahilingan ng larawan: Kailangan man Referer, User-Agent, Cookie, HTTP o hindi.
3. Ang Processing/ Dekoding: Kung baga ang normal na bytes ay tunay na mga larawan; Whether AES key/ iv/ Mode/panding ay tama; Kung baga ang pangalang JS ay babalik na may bisa bytes at MIME .

### `Bad GBK encoding 0x...`

Hindi ito kamalian sa balarila na AES , ngunit ang lihim na teksto ay pumapasok sa teksto decode bago i-cryption. Pagkatapos gamitin ang naka-ayos `{url, transform}` , ang consolutor ay humihiling ng isang baryong tugon. Tingnan ang buong pagsusuri. [Humiling at nagbabago ang larawan](06-images-and-transforms.md)。

### AES ay hindi maaaring ipalabas pagkatapos ng

- Susi UTF–8 teksto o hex/base64?
- Tinanggal ang susi 16/24/32 byte?
- CBC IV ay 16 na byte?
- Istasyon PKCS7 o wala?
- Ang lihim na teksto ba ay naglalaman ng isang custom head/prefix na kailangang alisin? kung kailangan itong hawakan bago bigyang kahulugan ang kahulugan, dapat itong bigyan ng pangalan na JS.

## WebView Hindi suportado POST /body

Ito ay isang malinaw na stript, hindi isang network problema. `fetchMode: webview` lamang ay sumusuporta sa GET na nabigasyon. kung ang isang paghahanap ay dapat na POST , ito ay nangangailangan:

- Palitan ang buong tuntunin ng `fetchMode: http` at matugunan ang lugar sa pamamagitan ng HTTP Cookie/request header; o
- Gamitin ang site GET para maghanap ng ma-access.

Huwag gamitin ang `@webview:` upang sikaping palitan ang isang address, ang unlapi ay hindi suportado.

## Paano hahatulan kung ito'y isang tuntunin o isang istasyon?

- Ang parehong URL ay hindi maaaring ma-access sa ilalim ng kasalukuyang User-Agent/Cookie: address ang website/network/certification muna.
- Ang kahilingan ay matagumpay at ang tugon ay inaasinta, subalit `*List` ay walang laman: ang pagpili ay isang tanong.
- Ang `*List` ay may mga elemento, ngunit ang lahat ng mga bagay ay itinapon: `*Name` o `*Result` .
- Ang buong bahagi ng address ay ang JS o `%40js` : ang address pagtatasa phase ay problematiko.
- Ang JS stock track ay nakaturo sa `analyzer.js` : Tingnan ang JS line number, field, Pangako at return type.
- Ang Larawan URL ay madaling makuha ngunit ang imahe ay sira: tingnan kung ito ay encrypted, HTML bigo-ligtas na chain reaction o MIME error.
