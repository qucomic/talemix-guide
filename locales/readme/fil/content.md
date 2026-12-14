### Mga kahilingan sa Runtime

- Android 7.0 o mamaya ( API 24). Pagluklok ng APK sa labas ng isang tindahan ay maaaring mangailangan ng pagkakaloob ng pahintulot sa pagluklok sa app na nagbubukas ng file.
- iOS 13.0 o sa dakong huli ay ang naka-ayos na stainment target. Gamitin ang distribution link na nakatala para sa release kapag may makukuha.

## mga bahagi ng proyekto

- Basahin ang mga nobela at mangga, manood ng video at maiikling drama, at makinig sa musika o mga audiobook.
- Ang pagtuklas at paghahanap ng nilalaman sa pamamagitan ng mga alituntunin ay maaaring mag-parse ng mga detalye, talaan ng kabanata, at nilalaman.
- Configure pilitors, requests, patriation, at JavaScript processing noong JSON .
- Ang mga awtor ng alituntunin ay maaaring mag - ulat ng isang file o magsumite ng isang koleksiyon.
- Gumamit ng mga paborito, kasaysayan, mga downline download kung saan suportado, at 16 na interface na wika.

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

## Pag - unlad ng pamamahala

Magsimula sa kumpletong manwal at sa indise ng kabanata nito. Topics isama ang mga field, request, pilitors, JavaScript , pagiyon, imahe, realityation, backup hosts, at short-drama rekomendasyon. Gamitin ang mga downloadable sampol upang matutuhan ang transport format.

## Ang pagsulat ng mga tuntunin sa pamamagitan ng ahenteng AI

Ang isang agent ay maaaring magbasa ng staintisons rule-writing skill upang i-draft at tingnan ang JSON tuntunin. Kung ang agent ay hindi awtomatikong mag-aaklas ng mga kasanayan, hilingin na basahin nito nang malinaw ang skill file.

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
