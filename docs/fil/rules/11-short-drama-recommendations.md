# Mga rekomendasyon ng maiikling drama

Ang mga maikling rekomendasyon sa paglalaro ay kumakapit sa mga tuntunin ng mobile video. hit `contentType: "video"` at pinapanatili `enableDiscover: true` (default value). kung ang mga maikling rekomendasyon lamang sa paglalaro ay inilalaan ng pinagkunan, `discoverUrl` ay maaaring alisin at `enableSearch` ang sarado.

## Masalimuot at may pagpapakahulugan

- `recommendUrl` ang unang rekomendasyon. supports normal URL , pahina break templates, bagay ng request at address rule `@js:` . Ang bagay ay maaaring italaga `method` , `headers` at `body` .
- Tanging `recommendUrl` ang patuloy na gumagamit ng `discover*` para sa pagkuha ng mga gawa, `discoverNextUrl` para sa pagkarga ng susunod na talaksan, at `chapter*` , `content*` para sa pagkakamit ng mga direktoryo at paglalaro ng mga mapagkukunan. Ang default katalogong portal ay hindi nakaayos `recommendUrl` .
- Kasabay nito, `recommendFeed` , ang maikling dula ay nagmumungkahi ng paggamit ng independiyenteng mapa.

| `recommendFeed` Bukid | Ang Papel |
| --- | --- |
| `list` | Kailangang punan ang talaan ng mga halaw na may kaugnayan sa buong iminumungkahing pagtugon. |
| `title` | Ang interface field na pangalan ay itinatakda ng pilidor. |
| `id` | Pinatatag ang akda. `url` . Ang dalawa ay nakaayos ng hindi bababa sa isa. |
| `url` | Mga detalye ng akda o katalogo API . Ang buong koleksiyon ay maaaring ma-access kung kinakailangan kaugnay ng `chapter*` . |
| `poster` | Piliin ang pabalat upang suportahan ang direksiyon, tingnan ang hanay o larawan ng mga bagay na mapagkukunan. |
| `media` | Ang maikling video o preview na maaaring tuwirang patugtugin. [Yaman ng Video](01-fields.md#video-resources)。 |
| `episodes` | Isang buong katalogo ng piling mga dula na naglalaman ng `list`, `title`, `id`, `url`, `media` Mga mapa. |
| `mediaRole` | Ang panlabas na patong `media` ay maaaring itakda sa `full` kapag ito ay ganap na nag-iisang video. Kahit na ang mga detalyadong address at mga patakaran ng directory ay inilaan, ang panlabas na mga mapagkukunan ng layer ay direktang nilalaro. |
| `nextRequest` | Ang opsyonal na mga tuntunin sa extension ay tumatanggap ng kasalukuyang tugon at lumilikha ng susunod na kahilingan. |

Ang tatlong addresss ay tumutugma sa iba't ibang yugto. Ang akda `url` ay makukuha para sa Cataligue `chapter*` , isang nag-iisang koleksiyon `url` para sa playback information `content*` , at `media` ay direktang makukuha mula sa manlalaro. Ang relatibong address ay batay sa kasalukuyang address na tumutugon sa kaukulang request.

## Nag - iisang video at mga Palabas

Ang sumusunod ay ang buong tuntuning naglalarawan. Ang adres na interface at ang pumipili ay kailangang palitan ng aktuwal na pinagmulan.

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

Tanging mga maikling video na nagpapatatag ng IDs at mga play address ay maaaring alisin `url` . Maaring idagdag ang buong video sa detalye pahina. `url` Mapa at Set `"mediaRole": "full"` , ang pahina ay patuloy na gumaganap lamang ng buong video.

## Buong set ng mga interface

`episodes.list` Ang buong listahan ng dula ay kinuha relatibo sa kasalukuyang gawain. Ang iba pang `episodes` na larangan ay hinango relatibo sa isang set. Hindi bababa sa `media` o `url` bawat set ay direktang nilalaro sa `media` . Sa isang solong set `url` , ang itaas na palapag `contentItems` ay isinaayos at nakaayos `contentUrl` ay kinakailangan upang makomberte ang kahilingan. Ito ay inirerekomenda na ang matatag na monoset `id` ay mapapahintulutan ang parehong set upang maibalik pagkatapos ng laro.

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

## Mga Detalye na Pahina ng Return Body o Buong Bahagi

Kung ang iminungkahing tugon ay naglalaman lamang ng mga preview o bahagi ng dula, ang kumpletong katalogo ay nakukuha na may akda `url` pati na ang umiiral na `chapter*` na larangan. Ang sumusunod na palagay ay na ang mga detalye API ay bumalik sa aktibong pagpasok na may `videos` , na ang bawat isa ay tumuturo sa isang set ng mga mensahe API .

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

`chapterUrl` Kapag nag-iwan ka ng espasyo upang hilingin ang trabaho `url` . Ang directory API ay kinakailangang baguhin gamit ang `chapterUrl` . Kapag wala kang preview, kinukuha ng kliyente ang directory at ginagampanan ang unang set. Kapag inayos mo ang preview, ang directory ay maaaring hiwalay na ikarga at muling i-retried, ang preview at ang aktuwal na piyesang pagsulong ay hiwalay na naitala. Ang directory ay nagpapakita lamang ng "bantayhan nang buong kopya" kapag mayroon kang isang aktibong piyesa, at ang "bantay" ay ipinapakita sa dalawa pang episodes.

<a name="recommendation-pagination"></a>
## Muling Isaalang - alang at Panimbang

- `recommendFeed.nextRequest` Tanging ang unang talaksan lamang ang hinihiling kapag umalis ka na sa kalawakan. ito ay maaaring kumuha ng susunod na buong set ng address at maaari rin itong gamitin `@js:` Read Current Response `result` _Ibang Organiser URLor na hiniling ng `null` . Ang parehong mapagkukunan ay nagreresulta sa unang kahilingan at ang extension confision ay maaaring saklaw. HTTP Ang pamamaraan at ang katawan ng kahilingan ay nakatakda sa pamamagitan ng pamamahala ng repriation.
- Kapag ang isang walang laman na talaksan o buong talaksan ay kinopya, maaari kang magpatuloy sa kahabaan ng mga kahilingan hangga't mayroon kang bagong mga kahilingan.
- Tingnan ang katatagan ng akdang ID, playbook ID at ang mga links sa aktuwal na tugon.Tanahin ang una, walang laman na mga talaksan, ulitin ang distansya, ang kumpletong piraso ng entry at ang directory sa demand. Offline verification ay nagpapatunay lamang sa kayarian ng alituntunin.
