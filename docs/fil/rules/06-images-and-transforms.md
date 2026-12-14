# Mga larawan at transform

`discoverCover` , `searchCover` , `chapterCover` at komiks `contentItems` ay gumagamit ng parehong set ng photo resource protocols. Ang mga ito ay maaaring bumalik sa normal na mga larawan URL o mag-ayos ng mga mapagkukunan ng larawan. Ang mga naka-ayos na mapagkukunan ng larawan ay hiwalay na ipapalabas ng "Photo address", "Independent header ng larawan" at "Bytes pagkatapos ma-download".

## Bilang ng mga larangan at mga resulta ay ikinapit

| Mga Larangan | Mga Resulta |
| --- | --- |
| `discoverCover` | Ang unang mabisang mapagkukunan ng larawan na natuklasan sa panahong ito |
| `searchCover` | Ang unang mabisang pinagkukunan ng larawan ng kasalukuyang paghahanap ng mga trabaho |
| `chapterCover` | Unang angkop na larawan para sa kasalukuyang kabanata |
| Comics `contentItems` | Lahat ng mapagkukunan ng larawan, bumalik ayon sa pagkakasunud - sunod ayon sa tuntunin |

Ang lahat ng apat na larangan ay sumuporta sa sumusunod na limang anyo:

1. Normal URL string;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Chain rules (e.g., `img@src@js:...` ) ay hiwalay na bibitayin para sa bawat napiling resulta JavaScript ♪ So isa sa mga ito `result` It's single. URL . Ang saklaw ng pabalat ay sa wakas kumukuha ng unang makatwirang bagay, at ang teksto ng komiks ay nagpapanatili ng lahat ng bagay.

## Kaliwa/tamang Takpan

Ang pagdaragdag ng karagdagang suporta ng kliyente ay magpapahintulot sa isa na bumalik na may `discoverCover` , `searchCover` , `chapterCover`
`{"compose": [左图, 右图]}` mga bagay. Ang array ay nakapirme sa dalawang posisyon, bawat isa ay tumatanggap ng larawan URL ,
Nagpapahiwatig ng pagsasarili `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`kamag - anak. URL Hiwalay
Ang normal na array ay gumagamit pa rin ng orihinal na takip na semantiko ng halaga, at ang talaan ng komiks ay hindi nagbabago.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

Ang lokal na synthesis ng Client ay transparent PNG , na may kaliwang-to-right equals at katumbas na ipinapakita sa buo at espasyo. Centred kapag nabigo ang isahang-side loading
Ipakita ang isa pa, na ang dalawa ay nabigo sa orihinal na tsart ng pagkagat.Ang koleksiyon at kasaysayan ay nagliligtas sa kumpletong likas na paglalarawan sa dalawang ito.
Ang mga imahen ay hiwalay na ginagamit para sa mga umiiral na cache; ang pag-download ng mga proseso na sumusuporta sa mga saklaw ng offline ay nai-i-record PNG . Ang protocol na kailangan upang isama ang mga protocol
Ang isang bagong kliyente na nakamit sa pamamagitan ng takip ng grupo ay hindi sinusuportahan ng lumang bersyon.

## Mga Proseso

1. Ang mga field ng larawan ay kumukuha ng mga larawan mula sa kasalukuyang work node, kabanata node o text reaction URL .
2. Aligns ang katumbas na URL reces page sa kasalukuyang larangan.
3. Pahiran ng `headers` para sa pag-download ng orihinal na byte gamit ang isang larawan bagay.
4. Ang mga download ay malinaw na pinoproseso sa pamamagitan ng **binaryo* at hindi codeed para sa UTF–8/ GBK teksto.
5. Enforcement `transform` : Hindi Nagamot, Katutubo Base64, Katutubo AES o Napangalanang JS.
6. Pag-cyod at pagpapakita ng handler byte bilang isang larawan.

Mahalaga ang order na ito. Encrypted bytes is random binary. Kung i-decode ng GBK o UTF–8 bago ang AES , magkakaroon ng `Bad GBK encoding 0x...` o pinsala sa datos.

## Ang mga Proseso ay Nagbunga ng Cach

Ang orihinal na tugon ay kailangang i-download at ang Base64, AES o pinangalanang JS processing ay isinasagawa kapag ang isang larawan na may `transform` ay ipinapakita sa unang pagkakataon. Ang panghuling byte ng isang matagumpay na imahe ay napupunta sa kabahaging memory cache at ang photo disk cache, upang ang mga pahina ng paghahanap, mga detalyadong pahina, kabanatang pabalat at komiks na mga pahina ay maaaring gamitin muli, nang hindi muling i-download ang code bilang resulta ng mga switching page.

Ang mga susi ng bigote ay naglalaman ng mga tuntuning ID, rule change time, `loadJs` nilalaman, at kumpletong mga mapagkukunang grapiko ( URL , mga header, pagbabago at args). Ang mga pagbabago sa mga alituntunin o proseso ay awtomatikong gagamit ng bagong mga susi ng cache. Ang resulta ng bigong pagpoproseso ay hindi lalagyan ng cache, at ang klik sa retry ay sabay na irerequested. Ang "Clease Picture Cache" at "Please All Caches" sa aplikasyon ay magliliwanag sa panghuling larawan caches.

## Normal

```json
"contentItems": ".content-img@src"
```

CSS Ang huling resulta ng `contentItems` ay isang talaan ng mga larawan kapag ikaw ay bumalik higit `src` .

Ang pabalat ay gayon din:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Ang Pagkasang - ayon sa Larawan ay Nangangailangan ng Ulo

** Iminungkahi: Siradong bagay***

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

Si Chain JS ay hiwalay na pinatay para sa bawat `src` , kung saan ang oras `result` ay isang nag-iisang URL .

Object format:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** Lumang bersyon compatibility: `@headers` string suffix****

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

Ang bagong tuntunin ay hindi muling nagrerekomenda ng striktong kasunduan, yamang ang bagay ay mas madaling patunayan at palawakin.

Ang parehong bagay ay maaaring tuwirang gamitin sa pabalat. Halimbawa, ang paghahanap sa pabalat ay nangangailangan ng isang independiyenteng Referer:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Mga Katutubong Base64 Desoding (Recommented)

Kung ang tumutugon ay bumalik mula sa direksiyon ng larawan ay hindi photo binary ngunit hindi
`data:image/...;base64,` unlaping Base64 teksto, gamitin ang orihinal na `base64`
Ito ay direktang nagreresulta sa antas ng Dart, hindi nagsisimula QJS at hindi nalampasan ang buong larawan sa ibayo ng tulay na JS:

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

Ganito rin ang pagkakasulat ng teksto ng cartoon:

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

`base64` ang magwawalang-bahala sa mga blankong karakter sa teksto ng tugon at tatanggapin ang buong datos ng Base64
URL . `outputMime` ay maaaring alisin, sa puntong ang aplikasyon ay magbibigay priyoridad sa MIME ng data URL , na sinundan ng isang decoded photo byte recognition format.

Huwag isulat ang `decodeBase64Image` na pangalan para sa resource na ito. Ang pangalang JS ay angkop para sa isang kaugalian byte algorithm, na ang simpleng Base64 decodes na kasama nito ay magdudulot ng maliwanag na serialization at halaga ng memorya.

<a name="aes-images"></a>
## Orihinal AES Decrypt (muling isinaayos)

Pamantayan AES - CBC / ECB ay hindi nangangailangan ng CryptoJS at `httpByte` . Pagbabalik:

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

### AES Parameter

| Mga Parameter | Hayaang Magkaroon ng mga Pamantayan | Mga Pahiwatig |
| --- | --- | --- |
| `type` | `aes` | ay matatapos |
| `mode` | `cbc` / `ecb` | Defult `cbc` |
| `key` | Pagpi - String | Upang mapuno, dapat ay 16, 24 o 32 byte |
| `iv` | Pagpi - String | CBC ay kailangang lagyan at i - decode sa 16 na byte; ECB ay maaaring alisin |
| `keyEncoding` | `utf8` / `hex` / `base64` | Defult `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Default Pagkatapos ng `keyEncoding` |
| `padding` | `pkcs7` / `none` | Defult `pkcs7` |
| `outputMime` | MIME String | Iminungkahi para sa detalyadong pagsulat `image/webp` , `image/jpeg` o `image/png` |

Pansinin:

- Ang haba ng teksto ay dapat isang multiple na AES block na sukat (16 bytes).
- `pkcs7` kumpirmasyon at deletes ang dulo ng peding; madalas na ipinapakita ang mga pagkakamali ng panatili/iv habang ang peding ay walang bisa o declassified at hindi isang larawan.
- Huwag mo munang baligtarin ang lihim na tali, at huwag hayaang ibalik ng JS ang teksto.

### Ang buong JS na talaan ng mga larawan na mga bagay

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

<a name="named-javascript-image-transforms"></a>
## Pangalan JavaScript Larawan Pagbabago

Gamitin lamang kapag hindi magamit ang katutubong AES upang ipahayag ang mga algorithm ng site, tulad ng bytes, mga hiwa ng bersyon, XOR o maramihang mga yugto.

### 1. Define isang tungkulin ng pangalan noong `loadJs`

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

### 2. Pangalan ng saklaw na tumutukoy sa tungkulin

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

Ang `handler` ay dapat na tanggap JavaScript identifier at ang isang tungkulin ay dapat na matagpuan sa `globalThis` . Ang isang buong JS source code ay hindi maaaring isulat sa `handler` .

Ang parehong `transform` bagay ay maaaring ibalik sa pamamagitan ng `discoverCover` , `searchCover` o `chapterCover` , nang hindi nangangailangan ng isa pang cover coups.

### `context` Parameter

| Mga Larangan | Mga Nilalaman |
| --- | --- |
| `context.url` | Kasalukuyang larawan ay absolute URL |
| `context.bytes` | Pahiran ng download na orihinal na byte |
| `context.response.status` | HTTP kodigo ng Kalagayan |
| `context.response.url` | Pangwakas na tugon URL |
| `context.response.headers` | Mas Mahalagang Sagot |
| `context.response.mimeType` | Sagot MIME , malamang `null` o hindi tumpak |
| `context.args` | JSON Argumento noong `transform.args` |

nagbabalik ang gawain:

- `Array<number>` , ang bawat bilang ay dapat 0.255;
- `Uint8Array`；
- Data URL , e.g. `data:image/webp;base64,...` ;
- `{bytes, mimeType}` o `{data, mimeType}` .

** Ang mga mungkahi ay nagbabalik `{bytes: Array.from(bytes), mimeType: "image/webp"}` .***

Hindi kailangang tawagin ang `httpByte` . Network request, request headers, binary transfers, bigong muling pag-iintry at caches sa pamamagitan ng application.

### Mga Sesyon at Matatag na mga kasunduan

- `handler` ay dapat bigyan ng kahulugan sa pamamahala `loadJs` , hindi lamang sa isang pansamantalang JS paghahanap o pagtuklas.
- Ang dinamikong pagsasaayos na kinakailangan para sa pagpoproseso ay dapat isulat sa `transform.args` , sa halip na umasa sa mga global variables na pansamantalang nakasulat sa yugto ng paghahanap/pagtuklas.
- Ang pangalan ng larawan na JS ay gumagamit ng isang photo eksklusibong sesyon, na hindi umuulit sa pagtuklas, paghahanap, mga detalye o text resolution sesyon; ang witch ng pahina ay hindi naglalabas ng isang gumaganang photo sesyon nang patiuna.
- Ang koleksiyon ay nakatitipid ng kumpleto URL , mga ulo at mga transpormasyon; ang lumang koleksiyon ay mababasa pa rin kapag URL .
- Muling inihanda ang sesyon upang tiyakin na ang humahawak lamang ng `loadJs` at ang matibay `transform.args` ay makukuha, at na ang pansamantalang pangglobong kalagayan ng naunang proseso ay hindi ginagarantiyahan.

## Error sa pagsasalin

### Pagtitinda ng "Second JS" string noong `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

dapat basahin ang `{url, transform}` mga bagay.

### Maling Pagkaunawa `httpByte` Muling Pag - unawa

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

Ito ay nangangahulugan na ang encrypted binary ay maling nai-publish bilang teksto. Structured larawan `transform` Ang binary tugon ay sapilitan, kaya pakisuyong pagtibayin:

- `contentType` ay `0` / `manga` ;
- `contentItems` aktuwal na bumabalik `{url, transform}` Sa halip na bunga ng tali ng bagay;
- Pahiran ng re-compiled/restarted, gamit ang mga bagong code na naglalaman ng binary requests.

## Sirain ang order ng mga rekomendasyon para sa AES

1. Nagliligtas ng orihinal na lihim na talaksang ibinalik ng server muna.
2. Decrypt na may parehong key/ ov/mode/packing sa kasangkapang desktop upang matiyak na ito ay maaaring maging may bisang PNG / JPEG /WebP.
3. `utf8` , `hex` o `base64` ayon sa key/iv real expression.
4. Tingnan kung ang mga kahilingan ng larawan ay nangangailangan ng Referer/User-Agent/Cookie.
5. Sa wakas tingnan ang `outputMime` . MIME na pagkakamali ay hindi karaniwang nagbabago ng decryption bytes, ngunit umaapekto sa decodement at caches.

<a name="manga-image-lines"></a>
## Mga linya at drowing ng Comic-photo

Bawat isa sa mga komiks `contentItems` ay katumbas pa rin ng isang pahina. Ang parehong pahina ay maitatala ang default na larawan sa ibabaw ng pahina.
`line` at nagbibigay ng iba pang mga linya sa `lines` . Walang default na larawan na idineklara para sa `line` ay ginagamit
`default` . Normal na larawan URL at nag-iisang mapagkukunang bagay ay patuloy na may bisa.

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

Ang mga mapagkukunang backup ay indibidwal na hiwalay ng URL . Ang default `headers` o `transform` ay susunod sa katumbas na pagsasaayos ng default map.
`"headers": {}` Nilinaw ang ulo ng kahilingan ng paghalili, `"transform": null` Malinaw ang larawan ng mana.
Ang parehong pahina ay gumagamit ng nag-iisang linya na ID. Ang mobile side ay nagbibigay ng "higit" sa itaas na kanang sulok ng pahinang binabasa.

Kung ang linya ay katumbas ng iba't ibang drowing, kung gayon maaari mong isaayos ang `mangaQualityLines` sa itaas ng mga tuntunin:

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

Ginagamit ng array ang yamang 's `line` na halaga, ayon sa pagkakasunud-sunod ng prioridad kada pahina ng mga kahilingan.Ang yaman para sa napiling slot ay nawawala o nawawala
Kapag nabigo ang lahat, ang pahina ay babalik sa default na larawan.Ang pagsasaayos lamang ng `lines` ang kinakailangan upang makapagbigay ng mga salamin para sa parehong larawan.
Ang mga downline download ay gumagamit ng default resource kada pahina.
