# TaleMix

Basahin ang mga nobela at Manga, manood ng mga video.

[Gabay sa mga panuntunan](../fil/rules/README.md) · [Magbigay ng mga halimbawa](../../rule_example/all.json)

**Wika** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Pag-download at pag-install

Pumili ng magagamit na release para sa iyong gadyet.

- **Android** — Wala pang link ng download
- **iOS** — Wala pang link ng download

### Mga kahilingan sa Runtime

- Android 7.0 o mamaya ( API 24). Pagluklok ng APK sa labas ng isang tindahan ay maaaring mangailangan ng pagkakaloob ng pahintulot sa pagluklok sa app na nagbubukas ng file.
- iOS 13.0 o sa dakong huli ay ang naka-ayos na stainment target. Gamitin ang distribution link na nakatala para sa release kapag may makukuha.

## Mga screenshot

| Home | Maghanap | Maiikling drama |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Home"> | <img src="../../screenshots/search.png" width="200" alt="Maghanap"> | <img src="../../screenshots/shorts.png" width="200" alt="Maiikling drama"> |

| Kasaysayan | Mga kategorya | Pagbasa ng nobela |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="Kasaysayan"> | <img src="../../screenshots/classify.png" width="200" alt="Mga kategorya"> | <img src="../../screenshots/read.png" width="200" alt="Pagbasa ng nobela"> |

| Pagbasa ng manga | Video player | Mga download ko |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Pagbasa ng manga"> | <img src="../../screenshots/play.png" width="200" alt="Video player"> | <img src="../../screenshots/download.png" width="200" alt="Mga download ko"> |

## mga bahagi ng proyekto

- Basahin ang mga nobela at mangga, manood ng video at maiikling drama, at makinig sa musika o mga audiobook.
- Ang pagtuklas at paghahanap ng nilalaman sa pamamagitan ng mga alituntunin ay maaaring mag-parse ng mga detalye, talaan ng kabanata, at nilalaman.
- Configure pilitors, requests, patriation, at JavaScript processing noong JSON .
- Ang mga awtor ng alituntunin ay maaaring mag - ulat ng isang file o magsumite ng isang koleksiyon.
- Gumamit ng mga paborito, kasaysayan, mga downline download kung saan suportado, at 16 na interface na wika.

## Pagsisimula

Ang Open Discover upang browse ay nagpapahintulot sa mga sources, o gamitin ang Search upang mahanap ang isang pamagat. Open Settings upang baguhin ang interface language o pangasiwaan ang mga tuntunin at suskripsiyon.

## Independiyenteng paglalathala para sa mga awtor ng pamamahala

Ang mga awtor ng pamamahala ay maaaring magpanatili ng kanilang sariling mga mapagkukunan, kategorya, gawi sa paghahanap, pangalan, imahen, suskripsiyon, at opsyonal na mga promosyon. Ibahagi ang isang subskripsyon URL nang tuwiran o bilang isang QR code. TaleMix ay nagpapatakbo ng mga tuntunin at nagtatanghal ng mga resulta.

### Paglalathala ng work flow

1. Isulat at subukin ang iyong mga alituntunin. Isulat ang kanilang JSON sa isang pampublikong abot HTTPS address.
2. Upang magdagdag ng isang promosyon ng awtor, nagtakda ng `adUrl` sa isang hiwalay na HTTPS URL na nagbabalik sa ad JSON na bagay.
3. Noong TaleMix , idagdag ang suskrisyon URL upang mag-angkat ng mga alituntunin nito.
4. Pagkatapos baguhin ang mga tuntunin, sariwain ang suskrisyon noong TaleMix upang makuha ang bagong kaayusan.
5. Panatilihing independiyente ang ad data, at ang kliyente ay kumukuha ng mga pagbabago kapag kinuha muli nito ang anunsiyong datos.

> Ang suskrisyon at ad URLs ay hiwalay. Gamitin ang JSON endpoint para sa `adUrl` , sa halip na ang larawan mismo URL.

### Ang awtor na ad fields

| Larangan | Paglalarawan |
| --- | --- |
| `version` | Kinakailangang integer, kasalukuyang `1` . |
| `ads` | Ibig sabihin, walang awtor na nag - aanunsiyo. |
| `id` | Kailangang walang - katuturang tagatukoy, pambihira sa pagtugon. |
| `placement` | Gamitin ang `category_masonry` , `detail_card` , `reader_chapter_end` , o `video_preroll` . |
| `imageUrl` / `targetUrl` | Ang mga anunsiyo ng larawan ay gumagamit ng absolute HTTPS URLs . |
| `videoUrl` | Kailangan para sa pre-roll. HTTPS MP4 Ang Clips ay naglalaro sa loob ng halos 15 segundo, maaaring ihinto pagkaraan ng 5 segundo, at pagkatapos ng 10 segundo kung ang playback ay hindi pa nagsisimula. |
| `posterUrl` | Optional absolute HTTPS imahe ipinakita habang ang pre-rol na mga karga. |
| `title` | Kailangan para sa detalye at mga patalastas ng kabanata-end, opsyonal para sa pre-roll, hindi ginagamit sa mga baldosa ng kategorya. |
| `description` / `buttonText` | Mga opsyonal na teksto para sa detalye at mga anunsiyo ng kabanata-end. |
| `openMode` | Ang Optional. `in_app` ay nagbubukas noong TaleMix , habang `external` ay nagreresulta sa sistema. Defaults to `in_app` . |

Ang mga inirerekomendang ratio ng imahe ay 5:7 para sa mga kategorya at 1:1 para sa mga detalye at mga patalastas ng kabanata-end. iba't ibang mga ratio ay center-cropped. Ang bawat placement ay nagbabasa ng hanggang sa limang may bisang mga entidad. Ang kabilang dito ad JSON ay gumagamit ng halimbawa URLs upang ipakita ang format.

## Magbigay ng mga halimbawa

Ang mga halimbawang ito ay gumagamit ng orihinal na demo nilalaman ng demo na may permanenteng resulta ng paghahanap, kaya maaari mong suriin ang buong daloy nang walang account.

[Lahat ng apat na halimbawa](../../rule_example/all.json) · [Mga nobela](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Mga video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json) · [Ang awtor na ad fields JSON](../../rule_example/rule_ads.json)

Ang mga nakabigkis na alituntunin ay pumupuntirya sa lokal na demo server. Kapag may host sa lugar na ito, itakda ang base publiko na URL sa oras ng pagtatayo upang lumikha ng mga file ng pag-aangkat na nakaturo sa iyong mga hosted integrated.

## Pag - unlad ng pamamahala

Magsimula sa kumpletong manwal at sa indise ng kabanata nito. Topics isama ang mga field, request, pilitors, JavaScript , pagiyon, imahe, realityation, backup hosts, at short-drama rekomendasyon. Gamitin ang mga downloadable sampol upang matutuhan ang transport format.

[Gabay sa mga panuntunan](../fil/rules/README.md)

- [Sanggunian ng mga field](../fil/rules/01-fields.md)
- [Mga address at request](../fil/rules/02-address-and-request.md)
- [Mga selector at value](../fil/rules/03-selectors-and-values.md)
- [JavaScript](../fil/rules/04-javascript.md)
- [Pagination at mga session](../fil/rules/05-pagination-and-session.md)
- [Mga larawan at transform](../fil/rules/06-images-and-transforms.md)
- [Kumpletong halimbawa ng panuntunan](../fil/rules/07-examples.md)
- [Pag-troubleshoot](../fil/rules/08-troubleshooting.md)
- [Pag-authenticate ng panuntunan v1](../fil/rules/09-authentication.md)
- [Mga backup host (backupHosts)](../fil/rules/10-backup-hosts.md)
- [Mga rekomendasyon ng maiikling drama](../fil/rules/11-short-drama-recommendations.md)

## Ang pagsulat ng mga tuntunin sa pamamagitan ng ahenteng AI

Ang isang agent ay maaaring magbasa ng staintisons rule-writing skill upang i-draft at tingnan ang JSON tuntunin. Kung ang agent ay hindi awtomatikong mag-aaklas ng mga kasanayan, hilingin na basahin nito nang malinaw ang skill file.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Mabilis na Halimbawa

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

Itakbo ang author sa isang ordinaryong JSON rule object, pagkatapos ay tiyakin ang mga aktuwal na resulta sa loob ng TaleMix .

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Mga salitang ginamit

Ang TaleMix ay namamahala ng mga tuntunin at nagtatanghal ng mga nilalamang nakuha mula sa kanilang mga pinagkunan at mga anunsiyong demo na naglalarawan sa format.Ang mga may akda ng pamamahala ay responsable sa mga pinagkunan, promosyon, at mga pagsasaayos na kanilang inilalathala.

## Pagpapakain

Kapag nag-uulat ng problema, isama ang ap version, platform, device model, at mga hakbang upang maparami ito. Para sa isang problema sa tuntunin, isama ang bigong yugto at kaunting tuntunin na may anumang mga kredensiyal na inalis.

## Tungkol sa kinalalagyang ito

Ang imbakang ito ay naglalaman ng TaleMix release link, screenshot, dokumentasyon, at mga halimbawa.
