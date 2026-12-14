# Manwal ng mga panuntunan

[Home](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

Ang tuntunin ay isang JSON na bagay. ito ay hindi nagliligtas ng nilalaman, ngunit sa halip ay nagliligtas ng pamamaraan ng pagkuha ng nilalaman: address, request mode, list nodes, field selection, pahina break links at kinakailangan JavaScript .

## Apat na yugto mula sa pahina hanggang sa nilalaman

| Labag | Pangungusap na mga Larangan | Talaan ng mga Larangan | Susing Ilabas |
| --- | --- | --- | --- |
| Paghahanap | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Natagpuan | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Maikling rekomendasyon sa paglalaro. | `recommendUrl` | `recommendFeed.list` o `discoverList` | Mga produksiyon, drama at mga mapagkukunan ng pamamahagi |
| Mga Nilalaman | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Teksto | `contentUrl` | Walang hiwalay na larangan ng listahan | `contentItems` |

Ang mga resulta ng naunang yugto ay ang input sa huling yugto:

- Search/tuklasin ang `*Result` Karaniwang ang mga detalye ng akda ay ang mga address. `itemOpenMode: "directContent"` , o isang direktang kabanatang address o media link.
- Ang yugto ng directory ay maaaring gamitin para sa address na ito sa `chapterUrl` ; mag-iwan ng blanko `chapterUrl` request nito nang direkta.
- `chapterResult` ay resulta ng isang kabanata na disektibo ng bawat kabanata node at maaaring maging isang address, isang ID o isang naka-ayos na strando para sa paggamit ng `contentUrl` .
- `chapterPayload` Ang orihinal na datos ng teksto na bumalik na may tugong directory ay maaaring makuha mula sa kasalukuyang kabanatang node.
- Kung valid ang `chapterPayload`, lalaktawan ng TaleMix ang content request at ipa-parse ito gamit ang `contentItems`. Kung hindi, gagamitin nito ang `contentUrl` o direktang gagamit ng `chapterResult` kung blangko ang field na iyon.

## Tatlong uri ng pananalita sa pamamahala

### Sabihin ang mga tuntunin

ay nakapagbabalik URL , o mga lagtawan o mga dual request sa mga salitang `searchUrl` , `chapterUrl` , `contentUrl` .

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

Para sa higit pang detalye. [Mag - usap at humiling ng mga tuntunin](02-address-and-request.md)。

### Mga Alituntunin Para sa Pag - alam ng mga elemento

Nagbabalik ang mga elemento o isang talaan ng JSON node sa talaan ng mga larangan tulad ng `searchList` , `discoverList` , `chapterList` .

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Mga tuntunin sa pag-aalsa

Nagbabalik ng teksto, mga katangian, HTML , URL , talaan o naka-ayos na bagay sa mga salitang `searchName` , `chapterResult` , `contentItems` .

```text
.title@text
a@href
#content@html
$.data.name
```

Para sa higit pang detalye. [Pagpili & & & Mga Pamantayan](03-selectors-and-values.md)。

## Ang Pamimili ay may kaugnayan sa kung sino ang nagsasagawa nito.

- `searchList` / `discoverList` / `chapterList` ang tumugon sa pagpapatupad sa kabuuan.
- `searchName` , `searchAuthor` , `searchResult` , atbp., ay kasalukuyang nagtatanghal `searchList` elemento.
- `discover*` mga larangan ang nilalapat na may kaugnayan sa kasalukuyang `discoverList` na elemento.
- `chapterName` , `chapterResult` , `chapterPayload` , `chapterLock` , bilang salungat sa kasalukuyang `chapterList` na pagpatay ng elemento; `chapterResult` at `chapterPayload` , sa paano man isang natapos.
- `contentItems` ay tumutugon sa pagpatay kaugnay ng teksto; kung saan ay `chapterPayload` , kaugnay ng mga resulta.
- Pumili ng halaga ng `@js:` sa likurang kadena ng pilipino na hiwalay na bibitayin para sa bawat halaga na ibinalik sa naunang yugto.

## Pagkatuto ng ruta

- Basta simulan mong isulat ang mga tuntunin:[Diksiyunaryo sa Larangan](01-fields.md) → [Pagpili](03-selectors-and-values.md) → [Buong Halimbawa](07-examples.md)。
- Ang awit, podcast, o audio book:[Ang Audio Paglalaro ng Resource](01-fields.md#audio-playback)。
- Maikling video, patiuna o ganap na paglalaro:[Ang maikling rekomendasyon sa paglalaro.](11-short-drama-recommendations.md)。
- POST , header o GBK ang kailangan:[Mga Pangungusap at Kahilingan](02-address-and-request.md)。
- Ang mga kalkulasyon, decrypts o API na asamblea ay kinakailangan:[JavaScript Pamamahala](04-javascript.md)。
- Ang tekstong panghanap/catalogue/katawan ay may sumusunod na pahina:[Pahina Session ng Break](05-pagination-and-session.md)。
- Ang mga larawan ng Comic ay kailangang tumukoy o AES decrypt:[Mga Larawan at Pagbabago](06-images-and-transforms.md)。
- Maraming drowing o iba't ibang drowing sa iisang pahina:[Mga linya at drowing ng Comic-photo](06-images-and-transforms.md#manga-image-lines)。
- _Ibang Organiser[Madalas na mga Pagkakamali at Paghahanap](08-troubleshooting.md)。

## Inirerekomenda at Pinagtugma

Ang dokumento ay gumagamit ng dalawang etiketa:

- ** Iminungkahi**: Klaridad ng kasalukuyang makina ng pamamahala ng typolohiya, e.g., inayos na bagay, inayos na bagay.
- ** Ang lumang bersyon ay tumutugma **: Ang sulat na pinanatili para sa pag-angkat ng lumang tuntunin ESO /Ikan, e. g. `@headers{...}` image suffix, `searchKey` , `searchPage` . Ang bagong tuntunin ay maaaring gamitin, ngunit hindi inirerekomenda na patuloy na palawakin ang mga strandong protocol na ito.


## Login at mga kahilingan sa pag - access

Pinagkukunan ng login: Basahin [Tiyakin ang pagiging totoo](09-authentication.md). Ang bagong tuntunin ay gumagamit ng `auth` ; ang realityation code web site ay maaaring gumamit ng `webview` + `cookieMode: "all"` upang ipahayag kung aling mga operasyon ang nangangailangan ng login sa `requiredFor` . Ang aktuwal na patunay ay panatilihin ito nang independiyente sa panig ng kliyente, ang kabanata `chapterLock` ay nagpapanatili ng orihinal na cosex.


Nakakita ng Pagsang - ayon ang Likod [backupHosts : mga pagbabawal sa co-location at awtentation](10-backup-hosts.md)。
