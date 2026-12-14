# Gabay sa mga panuntunan

[Home](README.md) · **Wika** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

Isang tuntunin ang naglalarawan kung paano nasusumpungan at binabasa ni TaleMix ang nilalaman mula sa isang pinagmumulan.Ang giyang ito ay sumasaklaw sa pangunahing mga larangan, sinusubok ang daloy ng trabaho, at ang karaniwang mga kaso ng kabiguan.

## Pag - aangkat at pagsubok

Gamitin ang Import upang piliin ang isang JSON file. Maaari mo ring i-steam ang JSON sa pag-aangkat na dialog. I-port ang halimbawang bungkos, gawin ang tuntunin na gusto mo, at subukan ito sa Rule debucting bago isaayos ito.

Ang isang talaksang JSON ay maaaring maglaman ng isang bagay na tuntunin o isang hanay ng mga bagay na alituntunin. Bigyan ang bawat tuntunin ng isang natatanging tagatukoy at isang madaling basahing pangalan. Subukin ang paghahanap at pagtuklas nang independiyente, pagkatapos ay tingnan ang mga kabanata at nilalaman sa pagkakasunud-sunod na iyon.

## Umaagos ang mga larangan ng pamamahala at nilalaman

Gumamit ng matatag na identifier, pangalan ng display, source URL, at isang content type. Entable search at diskubre nang hiwalay. Ang mga pangalan sa larangan sa ibaba ay literal na JSON keys.

Ang paghahanap at pagtuklas ay gumagawa ng isang pamagat at isang resultang direksiyon.Binubuksan ng adres ang detalyadong pahina sa pamamagitan ng default.

Kung walang laman ang chapter request field, magagamit ng makina ang napiling work address. Kung walang laman ang content request field, maaring gamitin ng makina ang napiling kabanata address. Para sa isang playable na item, ang direct-content mode ay maaring makawala sa listahan ng kabanata.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Mga Pangungusap at mga Kahilingan

Ang isang address ay maaaring maging absoluto o may kaugnayan sa pinagmulan.Ang makina ay nagpapasya sa relatibong resulta sa konteksto ng tugon na gumagawa nito.Lihay ng mga queries na may keyword at page variables. Magdagdag ng entry sa pagtuklas at tumiyak na ang pagpili nito ay nagbubukas sa inaasahang URL.

Gumamit ng isang request na bagay kapag ang isang endpoint ay nangangailangan ng pamamaraang HTTP, headers, o isang katawan na lampas pa sa isang payak na URL. Panatilihing hiwalay ang kahilingan at tugon kapag hinihiling sa kanila ng isang mas matandang mapagkukunan. Check the final URL and status in Rule debuging.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Mga pumipili at mga pamantayan

Gumamit ng CSS upang itugma ang mga talaan ng HTML at mga nakuhang teksto o katangian.Ang mga pilidor ng field ay tumatakbo laban sa bawat resultang node, kaya ang isang pilidor na nagreresulta sa isang buong pahina ay maaaring walang magawang anuman sa loob ng isang bagay. ang XPath at JSONPath ay suportado rin para sa angkop na mga uri ng pagtugon.

Tingnan ang pamagat na iyon at ang resultang mga pilidor ay nagbabalik ng mga halaga para sa parehong bagay.Ang teksto, mga link, at mga imahe ay may iba't ibang mga hinangor. para sa mga tugon ng JSON, siyasatin ang tunay na istruktura bago isulat ang isang landas.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## Pagproseso ng JavaScript

Gamitin ang JavaScript kapag ang isang request o isang hinangong halaga ay nangangailangan ng pagbabago na hindi maipahayag ng mga pilidor. Subukin muna ang pilidor, pagkatapos ay idagdag ang pinakamaliit na transpormasyon na kailangan. Ibalik ang halaga ng uri na inaasahan ng tumatanggap na field.

Ang kabahaging mga katulong ay maaaring ipahayag sa session script. Panatilihing malinaw ang kanilang mga input at itago ang mga kredensiyal mula sa mga script at halimbawa.Ang isang field transforming ay maaaring makatanggap ng kasalukuyang hinangong halaga.

```text
loadJs
.title@text@js:String(result).trim()
```

## Pagpapawalang - Sala at mga sesyon

Ang mga susunod na-pahinang field ay dapat bumalik ng isang aktuwal na susunod na address mula sa kasalukuyang tugon. Tumigil kapag walang laman ang address. Subukin ang unang dalawang pahina at ang huling pahina na kumuha ng mga kopyang resulta, isang paulit-ulit na direksyon, o isang link na bumabalik sa unang pahina.

Ituloy ang sesyon-dependent na mga hakbang sa parehong tuntunin daloy. Kung ang isang resulta ay gumagana lamang pagkatapos muling buksan ang isang browser, tingnan kung ang mga kahilingan ay nangangailangan ng parehong sesyon ng tuntunin at kung ang pinagkunan ay nangangailangan ng sign-in.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Novels, Manga, video at audio

Ang isang novel rule ay nagbabalik ng mababasang teksto.Ang isang pamamahala ng Manga ay nagbabalik ng imahe URLs o mga bagay na mapagkukunan ng larawan.Ang mambabasa ay nagpapanatili sa kaayusan na ibalik sa pamamagitan ng tuntunin, kaya tingnan ang ayos ng pahina bago magdagdag ng mga pagbabagong-anyo o imahe.

Maaaring ibalik ng Video at audio rules ang isang playable media URL o isang suportadong mapagkukunang bagay. isang web page na nagreresulta sa isang manlalaro at ang isang playable media file ay iba't ibang output. silipin ang media request, format, at anumang kinakailangang headers sa player.

Ang isang mapagkukunan ng larawan ay maaaring magtakda ng isang URL at mga headers. Magdagdag ng isang pagbabago ng imahe lamang kapag ito ay kinakailangan ng pinagkunan at ang kliyente ay sumusuporta sa pagbabagong iyon. simulan sa isang gumaganang payak na tuntunin ng imahe bago makagawa ng karagdagang pagpoproseso.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## Pagtiyak sa Lugar

Ang isang tuntunin ay maaaring ilarawan ang isang siteixis sign-in method. Ang realityation object ay nagbibigay-kahulugan sa paraan at kung saan ito kumakapit. Ang end user ay pumapasok sa mga kredensiyal sa pamamagitan ng appides rule sign-in streak.

Itago ang mga password, session cookies, at i-access ang mga tokens mula sa parehong JSON. Gamitin ang mga mapagkakatiwalaang pinagmulan ng HTTPS para sa mga tiyak na request at subukin ang sign-in na daloy laban sa isang serbisyo na inyong pinangangasiwaan.

```text
auth.version
auth.entries
auth.inject
```

## Mga backup host

Maglagay lamang ng backup host kapag ito ay nagsisilbi sa parehong source structure. Verify ang mga URL nito, pilitors, at mga tugon ng media nang hiwalay.Papanatiliin ang sign-in at pinagmulan na mga restriksiyon na saklaw sa mga endpoints ang mga ito ay dinisenyo para sa.

```text
backupHosts
```

## Maikling-drama na mga rekomendasyon

Ang mga rekomendasyon ng short-drama ay gumagamit ng tuntuning video. Itakda ang pahayag na rekomendasyon at gawan ng mapa ang mga pagkain. Ang isang dedikadong pagkain ay maaaring mag-reserba ng mga preview, mga listahan ng episode, at isang aksesorya; ang isang mas simpleng tuntunin ay maaaring muling magamit ang mga larangan ng pagtuklas kapag ang kanilang output ay tumutugma sa pagkain.

```text
recommendUrl
recommendFeed
```

## Pagputok ng Problema

Suriin ang kahilingan ng URL at katayuan sa buhay, pagkatapos ay tiyakin ang listahan ng mapagpipilian, ang mga larangang pinag - aaralan, at ang panghuling napiling nilalaman.

Para sa walang saysay na mga resulta, silipin kung ibinalik ng server ang isang login page, isang error page, o iba pang reaksyon format. Ang isang matagumpay na katayuan ng HTTP ay hindi gumagarantiya sa tugon ay naglalaman ng nilalaman.

Kapag ibinabahagi ang isang ulat ng bug, isama ang ap version, content type, bigong entablado, at kaunting tuntunin o reaktadong tugon. Alisin ang mga pribadong address at kredensiyal.

## I-download ang mga halimbawa

Ang sampol na mga tuntuning ito ay gumagamit ng CSS pilitors at mga simpleng HTML counctures. Basahin ang JSON para sa bawat uri ng nilalaman, o mag-angkat ng pinagsamang bungkos.

[Lahat ng apat na halimbawa](../../rule_example/all.json) · [Mga nobela](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Mga video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json)

Ang mga nakabigkis na alituntunin ay pumupuntirya sa lokal na demo server. Kapag may host sa lugar na ito, itakda ang base publiko na URL sa oras ng pagtatayo upang lumikha ng mga file ng pag-aangkat na nakaturo sa iyong mga hosted integrated.
