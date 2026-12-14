# Mga address at request

Ang mga tuntunin sa address ay ginagamit sa `searchUrl` , `searchNextUrl` , `recommendUrl` , `discoverNextUrl` , `chapterUrl` , `contentUrl` at bahagi ng pahina break. Ang atas nito ay hindi lamang bumalik sa URL , kundi upang ilarawan din ang pamamaraan, headers, katawan at code.

## Normal URL template

Ang pinakasimpleng direksiyon ay isang strando:

```text
/search?q=$keyword&page=$page
```

Suportadong mga Pabagu - bagong template:

| Inirerekomenda | Pagiging Kasuwato | Kahulugan |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Maghanap ng mga Salita |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Kasalukuyang numero ng pahina, pasimula sa 1 |
| `$pageSize` | `${pageSize}` | Pahina sa laki ng konteksto, ang kasalukuyang daloy ng alituntunin ay karaniwang 20 |
| `$result` | `${result}` | Sa kabila ng mga resulta, e.g., mga detalye o mga direksiyon ng kabanata |
| `$lastResult` | `${lastResult}` | Ang direksiyong template ay katumbas ng mga resulta sa gawing itaas ng ilog |
| `$host` | `${host}`、`{{host}}` | Pamamahala `host` |
| `$baseUrl` | `${baseUrl}` | Sa Kasalukuyang Pahina ay Nakatuon ang Pansin |

Ang template ay pinapalitan ng isang beses lamang. Kung ang `keyword` ay isang string `$page` , hindi ito papalitan bilang isang pahinang numero variable.

### May Pasubaling URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` parcing ang kasalukuyang domain na pangalan.
- `../page/2.html` Parsed may kaugnayan sa kasalukuyang pahinang directory.
- `//cdn...` ang relatibong direksiyon ng protocol, at ang mga mapagkukunang grapiko ay magkakaisa ayon sa HTTPS ; ang address ng pahina ay nagmumungkahi ng kumpletong teksto na `https://` .

## Hingin ang mga Bagay na May Layunin

**Remmented **Recommend upang bumalik sa bagay kapag POST , header o code ay kinakailangan:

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

| Mga Tama | Uri | Mga Pahiwatig |
| --- | --- | --- |
| `url` | Pagpi - String | Ito ay mapupunô. ito ay maaring maging kamag-anak URL . |
| `method` | Pagpi - String | Default `GET` , na ginagawang uppercase. |
| `headers` | Paksa | Ang susing halaga ay gagawing strando, at ang header na pangalan ay pangangasiwaan ng case-by-case. |
| `body` | Spring/Object/ Listahan ng JSON | Ang mga String ay ipinadadala sa pamamagitan ng teksto, ang ibang mga halaga ay ginagamit bilang JSON Data preserve. |
| `requestEncoding` | Pagpi - String | URL / Kahilingan Encoding, Support UTFAnd ... GBK Series. |
| `encoding` | Pagpi - String | ** Ang lumang bersiyon ay tumutugma **: `requestEncoding` alyas, na hindi katumbas ng isang decode na pagtugon. |
| `responseEncoding` | Pagpi - String | Sapilitang tugon sa text decode, e. g. `gbk` . |
| `skip` | Bool | `true` ang nagpapakita na ang kasalukuyang kahilingan ay lubhang nalampasan. |

JavaScript ibinalik na string URL o bagay ay hindi na papalitan ng `$page` / `${keyword}` template. Ang strandong template ay dapat tuwirang gamitin sa JS upang kalkulahin:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Static JSON Hiniling na Bagay

Huwag mangailangan ng JavaScript o sumulat ng isang strando na JSON sa address field:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

Ang string sa Static JSON ay ibabalik sa executive legacy template replacement; ang JS ay ibabalik ang bagay.

## Kahilingan sa Pag - iiski

Ang mga sumusunod na return values ay lumilikha ng "jump request":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

Ang walang laman na pamamahala `""` ay hindi nangangahulugan ng eksaktong katulad ng pagbabalik `null` : ang isang blankong field ay karaniwang nangangahulugang isang default address gamit ang proseso; ang isang nakikitang tuntunin `null` ay nangangahulugang ang isang kahilingan ay hindi ipinadadala.

## GBK Kahilingan at tugon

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

- `requestEncoding: "gbk"` Para sa mga Tsino URL parameter at humiling ng ekwasyon.
- Ang bagay na katawan sa ilalim ng GBK ay ipapadala sa `application/x-www-form-urlencoded; charset=gbk` .
- `responseEncoding: "gbk"` ay ginagamit upang tumugon sa decoding. mga aplikasyon na hindi napupuno ay tumutukoy sa HTTP charset, HTML / XML charset deklarasyon, UTF - 8 facture, huling pagtatangka GBK .
- ** Ang lumang bersyon `encoding: "gbk"` lamang ay mapa ang request code*.*. Kung ang tugon ay dapat din GBK , isulat `responseEncoding` nang malinaw.

<a name="webview-mode"></a>
## WebView Mode

Nangungunang antas ng pamamahala:

```json
"fetchMode": "webview"
```

Ang mode na ito ay gumagamit ng isang visual browser sesyon upang ikarga ang pahina at bumalik sa salin HTMLThat 's na kailangan ko. JavaScript Rendering, Login Cookie o Site Deficiation GET page.

Pagtatalik:

- Mga GET na paglalayag lamang ang sinusuportahan.
- Hindi maisara ang pansamantalang folder: %s
- Hindi palihim na babalik sa HTTP nang hindi maipahayag ng WebView ang POST dahil mawawalan ito ng asseted browser sesyon.
- Huwag sumulat `@webview:`. Ang kasalukuyang tagatantiya ng address ay tahasang tumatanggi sa mga panlapi ng mga panlapi `@webview:`, `@web:`, `@http:` at `@hetu:`.

## " Cookie & Login Sesion "

- HTTP na tumutugon `Set-Cookie` ay papasok sa sesyon ng pamamahala.
- Ang Cookie ay pinaghihiwalay ng mga alituntunin, mga pangalan sa nasasakupan, mga landas at katiwasayan at hindi nagpapadala ng walang kaugnayang mga pangalan sa nasasakupan.
- WebView Sessions ay nagpapanatili sa browser Cookie at realitying katayuan.
- Ang `http.*` sa JS ay dumadaan din sa parehong kontroladong antas ng request at hindi isang independiyenteng hindi aktibong network.

<a name="javascript-requests"></a>
## JS Central Request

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

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` ang bumalik sa teksto ng pagtugon.
- `http.request(options)` ay bumalik `{status, url, headers, body, bytes}` .
- `httpByte(url, headers)` return byte arrays. ang mga tuntuning pamantayan ay hindi gumagamit nito upang magproseso ng mga larawan. image decryption ay dapat gamitin [Binagong Larawan](06-images-and-transforms.md)。

## Karaniwang mga Pagkakamali

- `url` Unquoted: `var url = https://...` ay hindi legal na JS at dapat isulat `var url = "https://..."` .
- Make the Markdown link a URL : `[https://a.com](https://a.com)` hindi tanggap `host` ; `https://a.com` lamang ang dapat panatilihin.
- Sa JS `$keyword` : JS variable `keyword` , `$keyword` ay isang normal na address template lamang.
- Ang address code. `@js:` Source URL : Ito ay karaniwang nagpapakita na ang field ay hindi pumapasok sa proseso ng pagtatasa ng address o na ang pahinang pili ay mali na isinulat sa address field.
