# JavaScript

JavaScript ay ginagamit para sa mga kalkulasyon, dynamic address, lagda, data integers at custom byte na hindi maipahahayag ng pilitor. Ang kasalukuyang mobile end ay gumagamit ng QuickJS running rule script.

## Pangunahin

```javascript
@js:
(() => {
  return result.trim();
})()
```

kodigo ng Hakbang:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

Ang mga tuntunin ng JS ay maaaring ibalik:

- `string` / `number` / `boolean`
- `null`
- JSON Natutol
- Array (ipinagwawalang - bahala ang nabanggit na mga pamantayan)
- Pangako, pati na ang mga resulta ng `async` IIFE

Ang mga contending field (kabilang ang mga address ng `recommendUrl` at `recommendFeed.nextRequest` JS) ay tumatanggap lamang ng URL strando, hiniling na mga bagay, o `null` . Natagpuan na `discoverUrl` JS ay maaaring bumalik ng mga strando, talaan, o hiniling na mga bagay. Comic `contentItems` return representations URL o naayos na mga bagay sa pamamagitan ng pahina. Ang salit-palit na pagguhit ng kama sa parehong pahina ay nasa `lines` hanay ng mga bagay sa parehong pahina at iniharap nang buo.[Mga linya at drowing ng Comic-photo](06-images-and-transforms.md#manga-image-lines). Video `contentItems` ay maaaring bumalik URL o[Ang mga bagay na pinagkukunan ng impormasyon sa video at ang kanilang mga hanay](01-fields.md#video-resources)。

## Panatilihin ang mga Kaibahan sa Buong Daigdig

Ang sumusunod na mga variables ay ina-apdeyt bago ang bawat pagpapatupad:

| Iba't Ibang Bagay | Kahulugan |
| --- | --- |
| `result` | Kasalukuyang input. Ang tuntuning address ay karaniwang isang resultang pasalungat sa agos ng ilog; ang tuntuning pangke-up ay ang kasalukuyang tugon o kasalukuyang halaga ng kadena. |
| `lastResult` | Halimbawa, ang teksto ng katawan ay maaaring gamitin para maingatan ang kabanata. |
| `baseUrl` | Kasalukuyang pahina na punung - puno ng direksiyon. |
| `host` | Pamamahala `host` . |
| `page` | Kasalukuyang bilang ng pahina, simula sa 1. |
| `pageSize` | Kasalukuyang laki ng pahina ayon sa konteksto. |
| `cookie` | Pamamahalaan ang kontekstong Cookie. |
| `keyword` | Hanapin ang mga salita; ang yugtong non-search ay karaniwang isang walang laman na strando. |

Pansinin:

- JS `keyword` , `page` , `result` , hindi `$keyword` , `$page` , `$result` .
- Huwag mong takpan ang mga reserbasyong ito bilang isang permanenteng pangglobong estado, at ang mga ito ay babaguhin bago ang susunod na pagpapatupad.
- Ang uri `result` ay depende sa lokasyon ng pagpatay, na maaaring isang string, JSON , array o byte array. Kung kailangan mong gamitin ang `Array.isArray(result)` o `typeof result` una.

## Chain JS at Independence JS

### Hinango JS: Value-by-halagang pagbitay

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS Unang nakuha ang isang larawan URL na talaan, JS extinctions bawat URL minsan, sa bawat pagkakataon `result` ay isang solong strando.

### Independiyenteng JS: Listahan ng Sarili-Aksiyon

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

Sa puntong ito, isang beses lamang isinasagawa ang JS, `result` ang kasalukuyang tugon sa pahina.

### Ang JS ay patuloy na nag-parse pagkatapos ng

Ang lumang bersyon ng mga alituntunin ay nagpapahintulot sa pagdaragdag ng JSONPath , CSS o XPath pagkatapos ng JS. Ang bagong bersyon ay nagpapanatili rin sa multi-stage na pagpapatupad na ito:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Ito ay hindi `@json:` bilang JavaScript . Ang makina ay magsisimula sa JS sa harap, pagkatapos ay ang halaga pabalik.
Ang susunod na yugto `result` . JS kung gayon ay dapat ibalik ang strando, bagay o talaan na mababasa ng kahalili.

## Pinili API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Bumalik |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Ang APIs na ito ay palakad at dapat `await` . Error:

```javascript
const title = css(result, ".title@text").join("");
```

Tama:

```javascript
const title = (await css(result, ".title@text")).join("");
```

## HTTP API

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

API para sa detalyadong mga pagpapahalaga sa pagbabalik [Mga Pangungusap at Kahilingan](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` ay isinasagawa minsan sa paunang pagpopondo ng isang sesyon ng pagpapatupad ng alituntunin, na angkop para sa mga pampublikong tungkulin:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Ang ibang larangan ay tuwirang tinatawag:

```javascript
@js:normalizeTitle(result)
```

Sumang - ayon:

- Ang `loadJs` ay nagbibigay ng kahulugan lamang sa mga tungkulin at kinakailangang mga konstante at hindi nagpapadala ng mga kahilingan na may kaugnayan sa kasalukuyang pahina sa yugto ng paunang pagpopondo.
- Ang kabahaging global variables ay nakikita lamang sa parehong nakikitang rule stream/section, at ang iba't ibang mga tuntunin ay hindi pareho ng JS global na mga bagay.
- Ang mga paghahanap, pagkakatuklas at detalye ng gawain ay bawat isa ay may pinangangasiwaang sesyon; ang katalogo ng akda at ang katawan ng akda ay kabahagi ng iisang daloy ng trabaho.
- Ang sesyon ay inilalabas pagkatapos ng paglisan mula sa katumbas na proseso at hindi maituturing na isang permanenteng database.

## CryptoJS

May dalawang opsyon:

```json
"useCryptoJS": true
```

o gamitin nang tuwiran ang `CryptoJS` sa mga tuntunin.

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Pamantayan AES - CBC / ECB para sa decryption sa komiks, hindi inirerekomenda ang manu - manong paghahatid ng isang malaking bilang ng mga byte sa ibayo ng tulay sa JS, pakisuyong gamitin ang [Orihinal na AES Image Transformation](06-images-and-transforms.md#aes-images)。

## Ipinangalan na JS Image Processor

Ito ay isang espesyal na byte champion para sa mga larawan, hindi isang ordinaryong selectioner JS. Defines isang pangalan function sa `loadJs` :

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

`contentItems` ang nagbabalik ng mga pangalan sa trabaho at parameter lamang:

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

Ikaw ay makikita ko sa dulo ng kasunduan. [Pangalan JavaScript Larawan Pagbabago](06-images-and-transforms.md#named-javascript-image-transforms)。

## Mga pagbabawal sa Seguridad at Pag - aari

- Ang default JS ay pumapatay ng halos 5 segundo ng obertaym.Ang pagtakbo ay matatapos pagkatapos ng paglipas ng panahon at hindi na magpapatuloy sa pagraranggo.
- May pang-itaas na limitasyon sa bilang ng memorya, salansanan, tulay at di-kumpletong tawag sa Pangako.
- Walang inilalaang kakayahang bumasa ng sistema.
- Ang mga importasyon ng kamag-anak, absolute, `file:` , HTTP / HTTPS at dinamikong panlabas na module ay ipinagbabawal.
- Huwag umasa sa isang timer o lumabas sa kasalukuyang pangako sa likod ng entablado.

## Karaniwang mga Pagkakamali

### `ReferenceError: content is not defined`

Ang mga variable ay may bisa lamang sa mga bloke kung saan ang mga ito ay ipinahayag:

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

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

### `TypeError: not a function`

Karaniwan:

- Walang `await css(...)` ;
- Ang mga tungkulin ng pagtawag ay hindi binigyang kahulugan noong `loadJs` ;
- Isaalang-alang ang mga byte na ibinalik ng `httpByte` bilang mga bagay na `{bytes: ...}` .

### `Unexpected token '<'`

Ang code ng JS source ay hindi karaniwang `<` , ngunit ang HTML na tugon ay inihatid sa `JSON.parse` . Check muna kung HTTP ay nasa isang estado, ano ang tugon at kung ang redirect/lcred-in page ay redirected.
