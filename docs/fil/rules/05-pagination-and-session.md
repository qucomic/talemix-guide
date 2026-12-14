# Pagination at mga session

Ang mga alituntunin ay may apat na iba't ibang pahina: isang search break, isang diskubre break, isang kabanatang tala ng nilalaman pahina at isang pahina break para sa pangunahing bahagi ng parehong kabanata. ang mga ito ay hindi eksaktong parehong uri ng input, trigger at stop kondisyon.

## Mga Pahina ng Paghahanap

### Mode I: `searchUrl` Kumuha ka ng sarili mong `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` Kung ang `searchUrl` ay naglalaman ng `$page` o `searchPage` , ang makina ay magsusuri ng `searchUrl` kapag ang gumagamit ay humiling ng susunod na pahina.

### Mode 2: Kunin ang susunod na pahina mula sa kasalukuyang pagtugon

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Tugunin ang kasalukuyang pahina kapag ito'y mukhang ang CSS / XPath / JSONPath Ang relatibong kawing ay ang pamamahala / JS. `baseUrl` bilang kasalukuyang pahina ng paghahanap:

```html
<a class="next" href="page-2.html">下一页</a>
```

Ang kasalukuyang pahina ay `https://example.com/search/index.html` at ang susunod na pahina ay `https://example.com/search/page-2.html` .

Kung ang Selektor ay magbabalik ng multiple values, ang makina ay gagamit lamang ng unang non-bound URL . Ang Selector ay dapat eksaktong tumama sa susunod na pahina at hindi tumama sa mga link tulad ng naunang pahina sa parehong oras.

Ang `@js:` ng `searchNextUrl` ay kabilang sa tuntunin ng pagkuha ng pahina. Ang susunod na pahina URL string ay dapat ibalik at ang hiniling na bagay ay hindi dapat ibalik.

### Mode tatlo: `searchNextUrl` ay ang template

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

Kapag hindi ito mukhang pilidor, gawin ito sa pamamagitan ng isang address template.

## Natuklasan pahina break

Ang pahinang nabasag ay nasumpungang kahawig ng pahina ng paghahanap:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` Walang Trabaho at Kasalukuyang Kategorya URL Si Ham `$page` / `searchPage` / `{{page}}` , muling i-evalute ang klasipikasyon sa susunod na pahina URL。
- Ang `discoverNextUrl` ay nakukuha mula sa kasalukuyang natagpuang tugon kapag ginawa ang pagpili.
- Ang isinaayos na unang pahinang kahilingan ay maaaring POST, at ang susunod na pahina ay maaari pa ring baguhin GET sa mga link mula sa pahina.
- Ang `@js:` ng `discoverNextUrl` ay dapat ibalik ang URL string at hindi ibalik ang hiniling na bagay.

## `@js:` Klaseng natagpuan

`discoverUrl` Kapag nagsimula sa `@js:` , ikaw ay unang papatay JS, pagkatapos ay gawin ang return value sa isang listahan ng mga kategorya, at pagkatapos ay lutasin ito sa pamamagitan ng lagacy `::` :

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

Payagan ang pagbabalik:

- Isang kuwerdas;
- (a) Listahan ng mga de kuwerdas/mga bagay;
- (a) Ipunin ang bagay na hinihiling (ang hinihiling na halaga ay ililigtas bilang isang kategorya);
- `null` na walang klasipikasyon.

Ang maling lumang akto ay hatiin ang pinagmulang kodigo sa pamamagitan ng `::` bago patayin ang JS. Ang kasalukuyang classifier ay unang nag-tsek ng `@@DiscoverRule:` , pagkatapos ay magsisimula sa `@js:` , at huling umaalis sa legacy string.

## Natagpuan ng bagong edisyon ang mga talon, `@@DiscoverRule:` .

Generate combination addresss na may multi-line filters:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

Ang ekspresyon ng direksiyon ng talon ay maaaring gamitin:

- `host` : Namamahalang pangalan ng nasasakupan;
- `rules` : `{name,key,option,value}` na kasalukuyang napili sa bawat linya;
- `values.筛选键` : Piga `key` upang basahin ang kasalukuyang napiling halaga ng linya, e. g.
  `values.area`、`values.year`；
- `params` : Listahan ng mga parameter tulad ng `key=value` .

Maaari mo ring ibalik ang isang string ng URL o isang tao na may hiling na `url` / `headers` . Ang cafall configuration ng JSON ay `rules` , na tumutugma rin sa alyas `list` .

Maaaring gamitin nang tuwiran ng application ang isang dynamic page number.
Batay sa kasalukuyang pahina, ang mga pahina ng GET URL at POST Ang katawan ay maaaring awtomatikong baligtarin:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

Ang sumusunod na pahina ay suportado:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Ang limitadong algorithms ay sumusuporta rin sa mga integers, brackets at `+ - * / %` at hindi nagpapatupad ng di-opisyal JavaScript .

Halimbawa, ang POST JSON Paros na nagsisimula sa 0 at ginagamit ang mga offset:

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` kapag iniwang blanko, ang kasalukuyang aplikasyon ay gagamitin habang ang kahilingan ng suklayo ay naglalaman ng isang pahinang baling ekspresyon
Kung babalik ang web site sa susunod na pag - uugnay - ugnay, tutugon ito, o sa susunod na pahina.
Ang mga algorithm ay hindi mailalarawan sa pahina bilang ekspresyon at pagkatapos ay napupuno sa `discoverNextUrl` ; ang mga ito ay mayroon pa ring mas mataas na prioridad kapag ang mga ito ay hindi bakante.

### Balakot ng Grupo - Grupo

Kapag ang mga unang-level channel, tulad ng mga pelikula, palabas sa TV, animations, atbp., ay kailangang suriin ng independiyente, ang mga ito ay sa itaas na palapag.
Para sa `rules` basahin `groups` . Bawat subgroup ay may sariling `rules` :

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

Ang pagsasama-sama ng mga ekspresyon ay maaaring gamitin bilang karagdagan sa `host` , `rules` , `params` :

- `group.id` : Pagkakatatag ng kasalukuyang antas I channel;
- `group.name` : Ang kasalukuyang antas ng channel na I ay nagtatanghal ang pangalan;
- `group.path` : Daang Channel sa halimbawa;
- `group.自定义字段` : Mga estruktura o mga larangan ng bilang sa mga kumpol ng mga bagay maliban sa `rules` / `list` .

Kapag ang site ay gumagamit ng mga fixed position parameter sa halip na mga query parameter, ang napiling halaga ay mapipili ng `values.筛选键`
_Ibang Organiser

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Pahiran upang ipakita ang channel isa sa unang hanay, tanging ang filter line ng kasalukuyang channel, at panatilihin ang bawat isa nang hiwalay
Channel huling napiling kombinasyon. Ang orihinal na solong grupo na `rules` sa itaas na antas ay patuloy na tumutugma.

## Iminumungkahi ng maikling dula ang pagbabago.

Tanging `recommendUrl` lamang ang nakaayos upang magpatuloy na may `discoverNextUrl` , na maaaring gamitin ang entry break template kapag ito ay walang laman. Kapag nakaayos `recommendFeed` , ang susunod na kahilingan ay nalilikha sa pamamagitan ng isang independiyente `nextRequest` at ang unang kahilingan lamang ay ginagawa kapag ito ay walang laman. [Iminumungkahi ng maikling dula ang pagbabago.](11-short-drama-recommendations.md#recommendation-pagination)。

## Kabanata Cataligue Pahinang Paghihiwalay

```json
"chapterNextUrl": ".right>a@href"
```

Direktoryong proseso ng pagkarga:

1. Pahina 1.
2. Pag - aalsa at pagdaragdag ng kasalukuyang pahina kabanata karaka - raka.
3. Pansinin sa UI ang talaan ng mga pahinang may karga at kasalukuyang mga seksiyon.
4. Gumamit ng `chapterNextUrl` upang hanapin ang susunod na pahina mula sa kasalukuyang pahina.
5. Hangga't ang susunod na pahina ay hindi walang laman at hindi pa dinadalaw, magpapatuloy ito.

** Ang talaan ng mga kabanata ay walang takdang hangganan na 20 pahina**.Ito ay humihinto sa siklo sa pamamagitan ng pagbisita sa URL koleksiyon at ito ay mabigat sa kabanata URL .

Kung ang bawat pahina ng site at sa pagitan ng mga pahina ay bumalik sa pamamagitan ng "huling kabanata bago" , na binuo:

```json
"chapterSourceOrder": "desc"
```

Ang aplikasyon ay magpapanatili ng pagkakasunud-sunod ng pinagmulan sa pagkarga at kukumbertehin ang buong directory sa bagong pamantayang pagsasaayos ng pagbasa pagkatapos magkarga.
`@css:...@[-1:0]` Reverts isang pagpipilian lamang sa isang pahina at hindi nagpapahayag ng isang kumpletong cross-pahina reordering ng directory.

Ang `chapterNextUrl` ay maaari ring maging isang address template:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

Subalit kung ang site ay nagbabalik ng mga kopya ng anumang numero ng pahina sa ibang URL sa huling pahina, ang purong `$page` template ay hindi awtomatikong nakaaalam kung kailan ito nagtatapos.

Kapag `chapterNextUrl` ay CSS , XPath , JSONPath o `@js:` , ito ay tumutugon sa kasalukuyang tala ng nilalaman page; ang relatibong link ay parsed sa kasalukuyang directory page address sa `baseUrl` . Tanging ang unang non-internal URL ay ginagamit kapag ang multiple na halaga ay ibinalik.

## Bahagi ng teksto

Website para sa mga “chapter na hinati sa 1_2.html, 1_3.html”:

Ang normal na pahina ay nagpapahintulot sa iyo na basahin ang susunod na pahina nang tuwiran mula CSS :

```json
"contentNextUrl": "a.next@href"
```

JavaScript ang kailangang hatulan ayon sa kaugnay na teksto o kayarian ng pahina:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS , XPath , JSONPath at `@js:` ay lahat tumutugon sa kasalukuyang teksto break. Ang mga kaugnay na link ay binabasa gamit ang kasalukuyang page break address `baseUrl` ; kung ang multiple values ay ibinalik, ang unang non-internal URL ay ginagamit. Dito ang JS `result` ay HTML , `baseUrl` ay ang kasalukuyang page break at ang `page` ay ang bilang ng pahina na hihilingin.

Kasalukuyang mga kalagayan ng proteksiyon:

- `contentNextUrl` Stops kapag nagbabalik `null` / walang laman na string;
- Ang susunod na pahina URL ay humihinto sa parehong oras ng kasalukuyang pahina URL ;
- Bagong pahina `contentItems` upang huminto kapag ito ay walang laman;
- ** Ang kasalukuyang pinakamataas na bilang ng mga pahinang 20 ay mababasa sa pangunahing bahagi ng kabanata ring iyon.** Ito ang sukdulang limitasyon ng proteksiyon para sa pangunahing bahagi ng kabanata, hindi ang takdang pahina para sa kabanatang directory.

## Pahina Pag - alpas Dahil sa Pagkabagot

Ang Search and Discovery Stream ay nagtatala ng hiniling na lagda, na kinabibilangan ng pamamaraan, URL at body. Kung ang susunod na pahina ay gumagawa ng magkatulad na mga kahilingan, `paginationCycle` ang iuulat sa halip ng isang walang hangganang retry.

Ang directory page ay humihinto sa siklo sa pag-access sa URL . Ang pahina break ay dapat talagang lumikha ng susunod na page address.

## `result` at `lastResult`

Simulain ng Pag - unawa:

- **Adddress rule**: `result` ay karaniwang resulta ng isang nakaraang phase URL .
- ** Ang parsing rule*: `result` ay ang nag-iisang halaga ng kasalukuyang tugon, ang kasalukuyang listahan node o ang tuktok ng kadena.
- `lastResult` Ang proseso ng retain pasalungat sa agos ay nagbubunga upang ang kasalukuyang mga tuntunin kahit na kung `result` Palitan ito HTML/ Subnode, abot - ilog na mga direksiyon ang makukuha pa.

Halimbawa, ang mga pahina ng kabanata ay maaaring maglaman ng kapwang "basahin kaagad" na nilalaman at ang susunod na antas ng kawing, at ang `contentItems` ay maaaring pumili ng kasalukuyang `result` o `lastResult` mula sa pahina.

## HS Sesion Range

- `loadJs` ay isinasagawa minsan sa unang sesyon.
- Bago ipatupad ang bawat pamamahala, ang pangglobong pagbabago ay babaguhin.
- Ang isang directory ng mga gawa ay maaaring ikarga at ang katawan ay maaaring ikarga upang ibahagi ang nakikitang mga sesyon ng workflow, kaya ang mga global variable na itinakda ng JS ay magagamit ng kasunod na JS.
- Ang iba't ibang mga alituntunin at sabay - sabay na mga proseso ay hindi magkatulad sa pangglobong mga bagay.
- Ang sesyon ay masisira kapag umalis ka na sa katumbas na proseso. Huwag mag-tipid ng permanenteng impormasyong login sa pamamagitan ng JS global variable. Ang sesyon ng login ay dapat pangasiwaan sa pamamagitan ng Cookie sesyon.
