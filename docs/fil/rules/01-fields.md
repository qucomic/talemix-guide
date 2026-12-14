# Sanggunian ng mga field

Ang pahinang ito ay nagtatala ng mga larangan ng kasalukuyang `Rule` modelo sa pamamagitan ng pagpapatupad phase. Ang isang walang laman na strando ay karaniwang nagpapahiwatig na ang kakayahan ay hindi nagagawa o na ang mas mataas na antas na default na halaga ay hindi ginagamit.

## Pangunahing mga larangan

| Mga Larangan | Uri | Ang Papel |
| --- | --- | --- |
| `id` | Pagpi - String | Ang tanging tuntunin na kailangang punan ay ang umiiral na pamamahala ay maaaring mangibabaw dahil sa parehong pag - aangkat ng ID. |
| `name` | Pagpi - String | Ang mga alituntunin ay nagpapakita ng pangalan, na dapat punan. |
| `author` | Pagpi - String | Namamahala na ang awtor. |
| `host` | Pagpi - String | Ang site root address ay isa rin sa mga base para sa kamag-anak URL . Ito ay inirerekomenda na matapos sa `https://...` . |
| `backupHosts` | Ang parehong source array array arrays, na may sukdulang 8. support co-detection, cache, bigo recheck at manufact fixation; walang awtomatikong pagbabahagi ng login mode. [Pangalan ng Likod](10-backup-hosts.md)。 |
| `icon` | Pagpi - String | Pamahalaan icon URL , na maaaring maging kaugnay na direksiyon. |
| `group` | Pagpi - String | Magpangkat - pangkat sa pamamahala. |
| `contentType` | Int/strip | Ang uri ng nilalaman ay ipinapakita sa mesa sa ibaba. |
| `enabled` | Bool | Kung baga ang tuntunin ay nagagawa, default `true` . |
| `createTime` | Int | Gumawa ng oras ng metadata. |
| `modifiedTime` | Int | Pinaiksi ang panahon ng metadata. |
| `sort` | Int | Ang default order para sa unang pag-aangkat ay sumusunod sa lumang semantika: mientras mas malaki ang halaga, mas mataas ito. Ang kasunod na order ay binabago ng gumagamit sa itaas ng pahina ng pamamahala o sa pamamagitan ng draft. Ang pag-uulit ng pag-angkat at subscription update ay hindi labis na nagsusulat ng lokal na order. |
| `viewStyle` | Int | Ang default display style para sa unang pag-angkat. Pagkatapos na baguhin ng gumagamit ang application, ang paulit-ulit na pag-angkat at subscription updates ay hindi labis na nagsusulat sa lokal na pili. |
| `postScript` | Pagpi - String | Remarks/compatible metadata; hindi kasalukuyang pinatay bilang back-script para sa master resolution proseso. |
| `subscriptionId` | Pagpi - String | Ang internasyunal na halaga ng correlation ng suskrisyon kung saan ang tuntunin ay nauukol. |
| `editProtection` | Paksa | Ang tuntunin ay nag - aayos ng protektadong impormasyon, na ginagawa sa pamamagitan ng aplikasyon at hindi inirerekomenda para sa sulat - kamay na pagsulat. |
| `itemOpenMode` | Pagpi - String | `detail` (default) ang pumapasok sa mga detalye; `directContent` ang nagbubukas sa mambabasa o manlalaro nang direkta mula sa paghahanap o pagkakatuklas at pag-wala sa directory. |

### `contentType`

| Mga Numero | Pagpi - String | Mga Nilalaman |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Comic Pictures |
| `1` | `novel` / `文字` | Novel. |
| `2` | `video` / `视频` | Video |
| `3` | `audio` / `音频` | Audio |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | Pinaghalong nilalaman |

## Pangglobong kahilingan laban sa JavaScript

| Mga Larangan | Ang Papel |
| --- | --- |
| `userAgent` | Ang tuntuning ito HTTP ay humihiling User-Agent. Mapupunan mo ang normal na strando ng UA; maaari mo ring punan ang JSON object string kapag ikaw ay tumutugma sa lumang pamamahala bilang global request header para sa lahat ng mga kahilingan para sa tuntunin, na sakop ng parehong pangalan ng hiniling na bagay `headers` . |
| `cookies` | Kasuwato lamang ng dating mga tuntunin; ang aktuwal na Cookie ay nakatitipid sa pamamahala ng kliyente at ang normal na pag - aayos ng mga pahina at pagbabahagi ng mga tuntunin ay hindi na ginagamit. |
| `auth` | Harmonized realityation configuration; ang mga web login address ay nakaayos sa `webview` portal sa `entries`. Tingnan ang higit pa para sa mga detalye. [Pagsang - ayon sa Katotohanan](09-authentication.md)。 |
| `loginUrl` | Lumang larangan, tanging ang pag-angkat lamang ang tumutugma; awtomatikong itinalaga sa `auth.entries` at ang bagong pamamahala ay hindi na nalilikha. |
| `fetchMode` | `http` o `webview` . `webview` ay gumagamit ng isang browser na sesyon upang makuha ang salin na HTML , na nagpapanatili ng realityation/Cookie. |
| `useCryptoJS` | Oo. `true` Time preload ang mga nilalaman CryptoJS . Ang common accoutable field ay lumilitaw `CryptoJS` Ito ay palaging awtomatiko, ngunit ang mga bagong tuntunin ay depende dito. CryptoJS Ito ay dapat malinaw na bigyan kahulugan bilang `true` 。 |
| `loadJs` | Isang JS na binibitay minsan kapag sinimulan ang isang sesyon ng pamamahala upang bigyang kahulugan ang isang tungkuling pampubliko at hindi nagbabago. |

`fetchMode: webview` Sa kasalukuyan GET na paglalayag lamang ang sinusuportahan, at POST / PUT na may katawan ay hindi suportado. [WebView Mode](02-address-and-request.md#webview-mode)。

## Paghahanap sa mga Larangan

| Mga Larangan | Ang Papel |
| --- | --- |
| `enableSearch` | Kung baga magagawa ang paghahanap, default `true` . |
| `searchUrl` | Paghahanap ng mga tuntunin sa address sa unang pahina, karaniwang `keyword` at `page` . |
| `searchNextUrl` | Maaari itong maging link selector sa pahina o address template. |
| `searchList` | Kumuha ng listahan ng mga work node mula sa tugon ng paghahanap. |
| `searchName` | Pangalan ng trabaho, kinakailangan. |
| `searchResult` | Kailangan ang page address ng trabaho, na maaari ring maging isang kabanatang pahayag o isang media link sa direktang mode. |
| `searchTags` | Listahan ng mga bus. |
| `searchCover` | Maghahanap para sa pabalat. Makababalik ka ng normal URL , `URL + headers` bagay, orihinal AES , o isang JS image source. |
| `searchAuthor` | May - akda. |
| `searchStatus` | Estado ng serialation/terminasyon atbp. |
| `searchChapter` | Ang pinakabagong pangalan ng kabanata. |
| `searchDescription` | Introduksiyon. |

## Natagpuang mga Larangan

Ang mga alituntunin sa pagkuha ng mga halaga para sa `discover*` ay tumutugma sa parehong pangalan `search*` larangan.

| Mga Larangan | Ang Papel |
| --- | --- |
| `enableDiscover` | Kung mahahanap, default `true` . |
| `discoverUrl` | Ang mga tuntuning klasipikasyon at address ay natagpuan upang suportahan ang pagpili ng grupo ng pamana `::` , `@js:` , `@@DiscoverRule:` at ang pagpili ng grupo ng `@@DiscoverRule:` + `groups` . |
| `recommendUrl` | Pumili ng maikling dula upang irekomenda ang unang kahilingan at tanggapin URL , ang bagay ng kahilingan o JS. Priority ay ibinibigay sa default class entry. |
| `recommendFeed` | Sa alternatibong paraan, makapagmumungkahi ka ng resolusyon, mapa ng mga gawa, preview, buong set, at mga configuration passing lamang ang gagamitin para sa `discover*` . Tingnan ang higit pa. [Ang maikling rekomendasyon sa paglalaro.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Hanapin ang susunod na pahina ng Link Selektor o address template. |
| `discoverList` | Listahan ng mga gawang node. |
| `discoverName` | Pangalan ng trabaho, kinakailangan. |
| `discoverResult` | Kailangan ang page address ng trabaho, na maaari ring maging isang kabanatang pahayag o isang media link sa direktang mode. |
| `discoverTags` | Listahan ng mga bus. |
| `discoverCover` | Hanapin ang pabalat. Gamitin ang parehong photo source protocol bilang `searchCover` . |
| `discoverAuthor` | May - akda. |
| `discoverStatus` | Katayuan. |
| `discoverChapter` | Ang pinakabagong pangalan ng kabanata. |
| `discoverDescription` | Introduksiyon. |

### Para sa `discoverUrl`, format ng mga dokumento

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

Ang format ng dalawang parapo `频道::URL` ay makukuha rin, kung saan sa punto na ang pangalan ng klase ay hindi naging "Lahat" . Multiple lines ay sira o hiwalay sa pamamagitan ng legacy `&&` .

## Direktor na mga Larangan

| Mga Larangan | Ang Papel |
| --- | --- |
| `enableMultiRoads` | Kung baga magagawa o hindi ang isang multiline directory. |
| `chapterUrl` | Ang direksiyon ng pahina ng directory. |
| `chapterNextUrl` | Ang susunod na pahina ng directory pilitor o address template. |
| `chapterList` | kabanata node List. |
| `chapterSourceOrder` | Ang orihinal na pagkakasunud-sunod ng buong site directory: `asc` (default, luma na sa bago) o `desc` (bago sa luma). Pahiran upang makomberte sa tamang pagbasa nang nakakarga ang directory. |
| `chapterName` | Pangalan ng kabanata, kailangan. |
| `chapterResult` | kabanata resulta. Maaari mong ibalik ang address, ID o inayos na string para sa `contentUrl` ; hindi bababa sa isa na may `chapterPayload` . |
| `chapterPayload` | Ang kabanata ay nakapaloob na datos. Gamitin ang tugon ng directory sa isang sitwasyon na naglalaman na ng katawan, photo list o play information; at `chapterResult` sa kahit isa. |
| `chapterLock` | kabanatang naka-lock sa status string. |
| `chapterRoads` | Listahan ng Multi-line node. |
| `chapterRoadName` | Kasalukuyang pangalan ng linya. |
| `chapterCover` | Ang pabalat ng kabanata. ang parehong photo source protocol ay ginagamit upang hanapin/tuklasin ang pabalat, at upang mahanap ang komiks. |
| `chapterTime` | Ang mga govern/compatible field; ang kasalukuyang master directory map ay hindi nakakakonsumo ng ganoong halaga. |

Kapag nagbukas ka ng multiple lines, nakukuha mo ang bawat linya una na may `chapterRoads` , at pagkatapos ay nagpapatupad ka ng `chapterRoadName` at kabanata tuntunin sa loob ng kasalukuyang linya.

`chapterSourceOrder` Inilarawan ang source order ng buong directory (kabilang ang lahat ng pahina).
`@css:...@[-1:0]` Palitan ito: Ang operasyong ito ay nagreresulta lamang sa mga node na nakuha ng kasalukuyang unang pilidor at sa breakout directory ay nagiging "bawat pahina sa baligtad at sa pagitan ng mga pahina sa parehong pagkakasunud-sunod" .

## Positibong Segmento sa Teksto

| Mga Larangan | Ang Papel |
| --- | --- |
| `contentUrl` | Ang teksto ay humihiling ng address. Tanging kung `chapterPayload` ay walang lehitimong resulta; ang blanko ay direktang ginagamit ng `chapterResult` . Returns `null` o `{skip:true}` ay maaring makawala sa kahilingan. |
| `contentNextUrl` | Ang susunod na direksiyon sa katawan ay para sa kaso kung saan ang kabanata ring iyon ay nahahati sa maraming pahina. |
| `contentItems` | Ibinalik ni Novel ang listahan ng teksto, ang komiks ay nagbabalik ng mga larawan sa pahina URL /photo na mga bagay, tingnan ang[Mga linya at drowing ng Comic-photo](06-images-and-transforms.md#manga-image-lines), ibinabalik ng video ang address ng laro, ang bagay na pinagkukunan ng impormasyon ng video o ang uri ng likas na yaman, tingnan ang[Ang mga yaman at malinaw na mga gamit sa video](#video-resources); Mga Audition[Ang Audio Paglalaro ng Resource](#audio-playback)。 |
| `mangaQualityLines` | Ang mga alternatibong komiks ay maaaring i-publish. Ang unang prioridad ay ibinibigay sa pamamagitan ng paggamit ng `smooth` at `clear` , ayon sa pagkakasunod, upang sipiin ang mga maayos na larawan `line` ID. |

Ang teksto input ay tinitiyak sa sumusunod na pagkakasunud-sunod:

1. `chapterPayload` Mabisang resulta: I-kip ang kahilingan ng teksto bilang `result` ng `contentItems` ;
2. Kung hindi ay `contentUrl` non-walang-sala: paglalapat ng teksto request;
3. Kung hindi, `chapterResult` , panatilihing magkaayon ang mga lumang tuntunin.

<a name="audio-playback"></a>
## Ang Audio Paglalaro ng Resource

Sa mobile side, maaari kang tumugtog ng mga kanta, podcast at sound books na may `contentType: "audio"` . Single audio sets `itemOpenMode: "directContent"` . Kapag `contentUrl` at `contentItems` ay iniwang walang laman, ang talaang resultang address o `chapterResult` ay direktang ginagamit bilang media address. Multisets gamitin ang default `detail` mode at lumikha ng listahan sa mga umiiral na kabanata field.

`contentItems` bumalik URL string o `{url, headers}` bagay, e.g. `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}`, kung kailangan mong basahin ang audio mula sa isang pahina o interface. HTTP (S) Ang bawat set ng tirahan ay ipinakikita sa pamamagitan ng default. `line`, e.g. `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]`, ang mobile end ay nagbibigay ng sound switch.Ang bagay na mapagkukunan ay maaari ring bumalik `cover` (cover URL) at `lyrics` (LRC o simpleng teksto).

- `line` ang tunog na pangalan, na napupuno ng audio na aktuwal na ibinalik mula sa site. Ang video 's `qualityHeight` ay ginagamit para sa pixel resolution at hindi nakikilahok sa audio sound selection.
- `headers` ang pinuno ng kahilingan ng media. `cover` ay maaaring gamitin upang i-record ang teksto ng liriko `lyrics` .
- Ang mga player cache at offline download ay pinangangasiwaan sa pamamagitan ng mobile end, at ang tuntunin ay hindi nangangailangan ng deklarasyon ng kaukulang field. Ang desktop end ay kasalukuyang nagbibigay lamang ng audio entry tips.

## Pinabayaang mga Larangan

Tungkol sa dating mga alituntunin `enableUpload`, `searchItems`, `discoverItems` at
`chapterItems` ang tahimik na ipagwawalang-bahala kapag inangkat, at ang mga susing ito ay hindi isasama kapag ang mga bagong alituntunin ay iluluwas.
Pakisuyong gamitin ang talaan ng mga naglalarawang node para sa `searchList` , `discoverList` at `chapterList` , ayon sa pagkakasunod.

Mga halimbawa sa pag - iinline:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

Ang variable para sa text phase ay napagkasunduan: `result` ay resulta ng `chapterPayload` , `lastResult` ay
`chapterResult` , `baseUrl` ang direksiyon ng talahanayan ng mga nilalaman na pinagmulan ng kabanata. `chapterPayload` ay nagbibigay lamang ng decryption input.
Walang pamumuno `contentItems` ang matatakpan o muling maisusulat.

Kapag `chapterResult` ay walang laman at `chapterPayload` ay may halaga, i-play ang Payload matatag strandong bilang
Komplikasyon ng mga resulta ng kabanata, kaya ang text phase `lastResult` Maaari mo ring basahin ang strando. iminumungkahi na ang packageload ay karagdagang pa rin kapag ito ay malaki na
Naglalaan ng maikli, matatag at `chapterResult` lamang upang mapadali ang pagbabasa ng mga rekord at indise ng mga cache.

<a name="video-resources"></a>
### Ang mga yaman at malinaw na mga gamit sa video

`contentItems` ng mga tuntunin ng video ( `contentType: 2` ) ay maaaring bumalik URL , `URL@headers{...}` , video resource na mga bagay na may `url` , o mga hanay ng mga halaga na ito. Ang relatibong address ay analyssed sa pamamagitan ng makina alinsunod sa kasalukuyang pinagmulan ng katawan. Ang mga tuntunin para sa pagbabalik ng isa lamang address ay maaaring sundin.

Kapag may multiple play address sa parehong set sa parehong linya, hayaang `contentItems` . Halimbawa: JavaScript Expression, kumpletong tuntunin JSON Medium `contentItems` Ang halaga ay isang strando.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- Ang `qualityHeight` ay ang positibong integorya ng bawat video resource sa pixels.Ang kliyente ay nagtatanghal `720` , `1080` bilang `720P` , `1080P` . Gamitin ang resolusyon na aktuwal na inilaan ng site.
- Ang una sa mga array ay ang default play address. Ang mas matandang kliyente na sumusuporta na sa video source array ay babasahin ang una, ayon dito ay maaari mong isaayos ang isang mas maayos na default address.
- Ang bawat address ay nagdadala ng sarili nito. `headers` 、 `format` 、 `variant` o `transform` . Kung makukuha `variant` , ang parehong media bersyon ng parehong set ay dapat i-sign na may matatag na tanda URL Ang pagtatanda ay patuloy na gagamitin din kapag na-apruba.
- Ang Multi-lines ay maaaring gamitin upang lumipat sa isang stand-alone playbook directory. iba't-ibang resolusyon ng parehong set ay ibinalik mula `contentItems` , at ang mga seksiyon, linya at rule top-level fields ay maaaring sumunod sa configuration.
- Maaaring ibalik ang isahang direksiyon ng HLS Master at maaaring basahin ng manlalaro ang internasyunal na track. Kung may hiwalay na mga direksiyon ang multiple slot, gamitin ang source array. Maaari mong piliin muna ang address slot, at ang napiling address ay HLS Master bago pumili ng internasyunal na track.

### Yaman ng Larawan

`searchCover` , `discoverCover` , `chapterCover` at komiks `contentItems` ay nagsalo ng mga pangunahing format ng imahe, lahat suporta:

- Heneral URL ;
- `{url, headers}` Pinuno ng independiyenteng kahilingan;
- `{url, headers, transform: {type: "aes", ...}}` Katutubo AES ;
- `{url, headers, transform: {type: "js", handler, args}}` Hinango noong JS.

Ang saklaw ng pabalat ay kumukuha lamang ng unang makatwirang mapagkukunan ng larawan sa resulta ng tuntunin; ang komiks `contentItems` ay nag-iingat ng lahat ng mga mapagkukunan ng larawan at mga pagkakasunud-sunod. tingnan ang buong format. [Hinihiling ng Larawan, AES Disrypt at Napangalanang JS](06-images-and-transforms.md)。

## Mga punto ng pagkakasunud - sunod sa bukid

- Ang `chapterUrl == ""` ay hindi mali: ang directory ay hindi tumutupad sa mga detalye ng akda.
- Ang `contentUrl == ""` ay hindi mali: ang teksto ay lubusang nagmamana ng pahayag sa kabanata.
- `result` ng mga tuntunin ng address ay tumutukoy sa direksiyong pasalungat sa agos ng kasalukuyang proseso; `result` ng mga alituntunin ng take-off ay tumutukoy sa kasalukuyang tugon o ang kasalukuyang napiling halaga.
