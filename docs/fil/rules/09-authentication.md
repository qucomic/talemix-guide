# Pag-authenticate ng panuntunan v1

Ang protocol na ito ay ginagamit para sa account ng site, hindi lamang ang iKan account system. Ang isang kasalukuyang sesyon ay nai-save para sa bawat tuntunin; ang password ay defaulted at ito ay encrypted lamang pagkatapos na buksan ito ng user sa sarili nitong pagkukusa. Ang bagong sertipiko ay nakasulat sa Platform para sa Secure Storage, Rule JSON ay nagliligtas lamang sa pamamaraan ng serialation.

## Lokasyon ng Editor

Kapuwa ang mobile at desktop na dulo ay maaaring mag - edit ng buong bagay na kapani - paniwala sa "mga tuntunin ng Edit na login " , certifier configuration (mas matatag na ayos)JSON) " ; ang buton ng tulong upang ipaliwanag ang protocol field. `auth` ay awtomatikong ipapasok, maliban na lamang sa pamamagitan ng edit 'JSON ' at iwang walang laman o punan `{}` upang alisin ang kaayusan. JSON, ang non-object, hindi suportadong bersyon ng protocol at maling top istruktura ay hahadlang sa orihinal na tuntunin sa pagkakaligtas at pagpapanatili.

Tanging ang tunay na paraan lamang ang napupuno rito, nang walang aktuwal na password o Token; ang aktuwal na patotoo ay pinananatili nang hiwalay sa pamamagitan ng Access Rules.

## Minimum API login

Ibaba `auth` Object ay maaaring ilagay sa normal iKan rule. Halimbawa ay gumagamit ng halimbawa.com, kung saan ang aktuwal na address ay kailangang isaayos ayon sa target site.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` Ngayon Tanging Suporta `1`, ang ibang mga bersyon ay malinaw na nag-uulat ng mga pagkakamali. Ang entry ay `api`、`manual`、`webview`; Maraming magagamit na access point ang pinipili ng gumagamit.API Hindi kailangan ang login `loginUrl`，`fields` Ito ay... `name` Ang login request ay nagsasama - sama sa table field pagkatapos na makalkula ang dynamic header JSON Ang kompyuter na pagsumite; nakikitang content-Type ay nagpapanatili ng mga orihinal na halaga at pinupuno lamang ng default type kapag nawawala (ang ilang mga site ay nag-sektop ng kasong charset);`encoding: "form"` Pagbabago UTF-8 Form code, mag-ingat ng mga pagsipi,`&`, Tsino, atbp.`request` Gamitin ang umiiral URL /  object /  request / /  request / /  request / / /  request / /  request / /  request / /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request /  request / `@js:` Pangungusap, suporta `loadJs` at CryptoJS. Huwag magbaybay ng password string sa JS.

## Pagtulo at pre-requesing

Ang nakuhang bagay ay sinusuportahan ng isang panloob na sertipiko ng pagkakakilanlan, `name` at ang default para sa `required` ay `true` . `persist: false` ay nagpapakita na ito ay ginagamit lamang para sa prosesong ito; ang default para sa regular na pag-alis ng login ay permanente at ang pre-request ay ad hoc.

| `source` | Kumbinsiya | Pinagmumulan |
| --- | --- | --- |
| `body` | `path` | JSON ang tumugon sa kahilingan ng kliyente na patunayan ang kaniyang kasalanan |
| `header` | `key` , opsyonal `path` | Client realityation reaction header, ang pangalan ay hindi kaso sensitibo; `path` parsing header JSON |
| `cookie` | `key` | API Tumugon sa Set-Cookie, o nakontrol WebView sa kasalukuyang pinapayagang pinagkunang Cookie |
| `localStorage` | `key` , opsyonal `path` | Kontrolado ang WebView Kasalukuyang ipinahintulot na mapagkukunan |
| `sessionStorage` | `key` , opsyonal `path` | Kontrolado ang WebView Kasalukuyang ipinahintulot na mapagkukunan |
| `manual` | `name` Iba't Ibang Larangan | Inilarawan ang Katutubong Interface Manual |

`path` Support point path (%1) `data.token` at JSONPath ( `$.data.token` . Ang halaga ng imbakan ay JSON Unang binasa mula sa string `key` Muli. `path` Basahin ang internasyunal na field. Dapat kang maging patunay na ikaw ay walang laman at hindi ka pinapayagang mag-tala.

Ang antas sa itaas na `prepare` ay isang sukdulang limang sequentipal na kahilingan: ang bawat isa ay naglalaman ng `request` , opsyonal `success` at `extract` . Ang pre-requested Cookie ay nagliligtas sa kaukulang sesyon ng alituntunin at ang hinangong probisyonal na halaga ng CSRF ay maaaring bakunahan sa ulo o katawan ng susunod na kahilingan sa pamamagitan ng `{{csrfToken}}` . Ang reperensiya ay pinapalitan ng kliyente sa dulo ng script at hindi inilalaan bilang isang JS global variable. Ang entryation ay palaging may limitasyon sa oras.

`manual` Mabigat na deklarasyon `fields` at `extract`Halimbawa, isa `name: "accessToken"` . Ang password-type input box at ang entry ng katas na may parehong pangalan.`webview` Mabigat na deklarasyon `url`Tumpak `origins` na may entry ng pagkuha; ang gumagamit ay nag - i - click ng "Matapos na Login " upang mapabilis ang pagkuha.WebView Basahin ang aklat para maiwasan ang pagtalon sa mga di - ipinahayag na pinagmulan, at iba't ibang tuntunin ang gumamit ng mga pansamantalang sesyon para sa browser.iOS/macOS Mula sa Kasalukuyang Pribado WebView Hindi makapagbubukas ng mensahe HttpOnly; Android/Windows kasalukuyang binabasa lamang ang kasalukuyang pahina sa Cookie, hindi makukuha HttpOnly. Ang kliyente ay hindi bumabalik sa global Cookie reposition.Ang panlabas na browser ng sistema at ang ikatlong-party web page ay walang bayad.XHR Ang text, scan, at realityation code ng website ay maaaring i-serialize ng gumagamit sa web site. API Ang hamong multi-steep ay nasa labas ng saklaw ng kasalukuyang panahon.

## Pagpili ng rehistro at password ng account

Configure ang opsyon `registration` noong `auth` , hiwalay mula sa login `entries` :

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

Kapag isinaayos nang may bisa, ang login page ay nagtatanghal ng isang "rehistrong account number" ; ito ay nakatago kapag hindi nakaayos. URL ay dapat isang absolute HTTPS address sa loob ng pinahihintulutang source; `origins` ay naglalaman ng mga protocol, domain na mga pangalan at portsyento nang tumpak, at hindi maaaring punan sa anumang landas. Ang isang nakikitang listahan ng mga mapagkukunan ay kailangan kapag cross-source verification ay kinakailangan. Ang kliyente ay gumagamit ng isang independiyenteng WebView , na nagtatakda ng mga pahinang nabigasyon, na nagbabawal sa mga bintana at hindi nag-inkorinkorin ang mga umiiral na mga dokumento; hindi naka-tagpuntospwersaplisensiya ang log sources, hindi awtomatikong reg incord. Ang pag-off ay hindi awtomatikong reg pag-forcepwerd. Ang isang logpoin ay hindi naka-forception, at ang reception ay hindi reception ay hindi awtomatiko ay hindi reception. Ang isang log incomposition ay hindi awtomatikong reception. Ang isang log incomposition ay hindi reception.

API Ang orihinal na anyo ay nagbibigay ng dalawang client-end switchs nang hindi idinaragdag ang mga crupe fields: Tandaan ang default opening ng account at password default closeing. Pagkatapos lamang ng login ay matagumpay na mailigtas ang cicked field; ang password ay nakatago at hindi awtomatikong isinumite sa susunod na panahon lamang. Ang mga pagbabago sa switch ay maaaring agad na mag-alis sa naligtas na field at hindi makuha ang naka-exporting input. ang mga halaga ng Field ay ginagamit nang independiyente. `login-forms` Matatag na imbakan ng mga espasyong pagpapangalan, ihiwalay ang login entry mula sa login entry at talian ang login target; hindi lumilitaw sa mga tuntunin, mga talaksang pangluwas, mga iskrip o troso.Ang pag-alis ng login at pag-alis ng mga tuntunin ay naglilinis ng lahat ng mga anyo ng memorya ng tuntunin. Ang web page, manual na pasukan ng Token ay hindi nagpapakita ng dalawang switchs.

Ang password default agreement ay tanggap pa rin, at ang tanging bagong eksepsiyon ay ang pagkukusa ng gumagamit na buksan ang Remember Password; ang page file ay magbabago sa switch. Ang tulong ng authoration rule editor syncle ang mga larangang ito. Pagkatapos magkarga ng updateed code, muling-enter ang login page upang i-fire ang bagong porma.

## Gamitin at Panariwain ang mga sertipiko

`inject` Para sa bawat espesipikong kahilingan, `header` , `template` , HTTPS `origins` at opsyonal `pathPrefix` . Ang orihinal na halaga ay `{{accessToken}}` , Ang Bearer ay gumagamit ng `Bearer {{accessToken}}` , ang Cookie ay maaaring gumamit ng `header: "cookie"` at ang template `sid={{sessionId}}; csrf={{csrfToken}}` . Multiple sertipiko ay maaaring pagsamahin sa isang template. lamang na ipinadala sa loob ng ipinahayag na protocol, domain na pangalan, port at path range ay pinapayagan, at ang CDN ay i-i-conducrenorationsours.

Ang pagkakasunud-sunod ng pagpatay ay "Derate aktwal na mga kahilingan at dynamic lagda > . Client inscriptions ang patunay na ipapadala.Ang dynamic head ay tumatangging magpadala kapag ang realityation head ay pareho sa realityation head, upang maiwasan ang di-umanong stack. ang regular na nilalaman/authentication. HTTP ay hindi awtomatikong nag-redirect (kasama ang co-sources) kapag humihiling na dalhin ang realityation head, ang mga tuntunin ay dapat magbigay ng pangwakas na HTTPS address; non-authenticated cross-source jump ay nag-aalis ng ulo ng orihinal na kahilingan. search, pagtuklas, directory, teksto ng katawan at larawan ay gumagamit ng mga UACP channel; ang layunin ng larawan ay magdedeklara lamang sa independiyenteng ulo na ang larawan ay talagang kailangan at hindi makopya API Bigyan siya ng pahintulot.

`check` binubuo ng `request`, `success`; ito ay naliligtas lamang sa pamamagitan ng pagsubok pagkatapos makuha ang isang sertipiko. HTTP `status` o bilang isang tagatugon `path` + `equals` / `nonEmpty`. HTTP lagi nang bigo ang non-2x. `expired` ay gumagamit ng parehong format ng kondisyon at itinuturing na hindi tanggap lamang kung ito ay malinaw na magkatambal; huwag bigyan ng kahulugan ang lahat ng 403 o parsing error bilang hindi login.

Mapagpipilian `refresh` Kasama rin ang `request`、`success`、`extract`. Ang parehong tuntunin ay ibinahagi sa isang hiling para sa isang nakagiginhawa at yumaong tugon ng Token na may mga updated na sertipiko. GET/HEAD；POST Ang mga side-productions ng login, pagbili, atbp. ay hindi awtomatikong renovate. `retryRequest`, ito ay isang tuntuning request address na re-halaga;`result` Ito ang orihinal na kahilingan. `{url, method, headers, body}`, ang oras/nonce/signature ay dapat muling likhain. Ang tumatawag ay hinihiling na bumalik kapag ang muling-signing entry ay hindi inilaan. Ang refreshing ay hindi recombination; ang network error ay hindi direktang nag-aalis ng dokumento.

Orihinal na video online access realityation sa pamamagitan ng CIRL: Ang manlalaro ay tumatanggap lamang ng ala-suwerteng mga direksiyon ng kapasidad at hindi tumatanggap ng proof ng istasyon. Ang direct-link media forwards Range/If-Range, HEAD At ang impormasyon tungkol sa kalagayan sa pamamagitan ng agos; HLS mga talaan ng mga dalubhasa, sublist, maliliit na bahagi, panimulang mga yaman at susi URL ay muling isinusulat sa agent upang malutas ang relatibong landas sa pamamagitan ng pangwakas na adres ng listahan. Ang bawat aktuwal na yaman at ang bawat re-direction ay re-forced ayon sa isang maliwanag na source range; HTTPS Ang mga paghamak ay ipinagkakait sa iba't ibang pinagmumulan ng impormasyon, at ang channel ay hindi sumusulat sa media ng Token URL, i - download muli ang mga paglalarawan o mga indise ng cache, at isara ang ahente kapag sinira ng manlalaro, binubuksan ang pinagmumulan o hindi inisyal. HLS List cap 2 MiB, ang bawat sesyon ng pagsasahimpapawid ay may pinakamaraming 16384 na yaman; walang suporta para sa karagdagang protocol ng manlalaro DRM.

Tuwiang-link download, HLS List/score/key download at online play ng proxy communicial forces toolticalation tube lines. Ang Streaming forces ay batay lamang sa isang malinaw na mapagkukunan HTTP,`expired.status` na magpaginhawa at huwag basahin ang binary text habang naghuhusga; ang pagkabigo sa paggamit ng teksto ay hindi nagdudulot ng kaginhawahan sa channel na ito. GET/HEAD, na nagiginhawahan at paulit-ulit na nilalarong muli, at Range; POST Dynamic lagda ay nasa ilalim pa rin ng mga tuntunin na nagbibigay ng lohika ng mga kahilingan na maaaring ibalik at hindi maaaring itatak sa pinuno ng media.

`logout` Configures remote exit requests. exit unang nag-aalis ng mga lokal na sertipiko, katumbas ng mga cookies at web-pahinang sesyon, nagkansela ng login/nakapagpapaginhawang likod, at sumusubok na lumabas sa isang malayong dulo; ang pagkabigo ay nagmumungkahi na ang mga remote na sesyon ay maaaring hindi na muling mapawalang bisa.Ang pag-alis ng mga alituntunin ay naglilinis din ng ebidensiya.Ang secure story storage ay maaaring magpatuloy muli sa mga sesyon pagkatapos ng restart.

## Dating mga alituntunin at pagluluwas

Ang matanda `cookies` ay maaari pa ring i-transport at gamitin para sa mga lumang tuntunin, at ang mga magtutugmang field ay pinananatili sa pamamagitan ng mga code ng database. Cookie mula sa bagong web login ay naliligtas sa isang independiyenteng sekwensiya ng seguridad at hindi na nakasulat sa mga tuntunin. Gamitin ang isang nakikitang withdrawal mark pagkatapos ng paglabas upang maiwasan ang lumang preset na Cookie mula sa awtomatikong re-aktivated. Ang user-orienteng mga tuntunin ay nagluwas ng default deleksiyon ng lumang preset na Cookie. `cookies`, kaya ang kabahaging file ay hindi nagdadala ng lumang login; ang panloob na code ng database ay malinaw na nagpapanatili sa mga lumang field upang maiwasan ang isang tahimik na pagkawala ng orihinal na katayuan ng account.Ang bagong Token, ang dynamic Cookie at ang password na pinili ng gumagamit na tandaan ay hindi iniluluwas mula sa mga tuntunin.

Huwag irekord ang orihinal na realityation reaction, request body, cookie, realityation o manufacturing proof sa log. Ang realityation ay nabigong ipahiwatig ang paggamit ng kontroladong impormasyon at hindi ipinakita ang orihinal na service-end text ng posibleng echino password/Token.

### Ipinahayag na kailangan ang login

Ang `auth.requiredFor` ay isang opsyonal na hanay ng strando. Halimbawa, limitahan ang paghahanap sa:

```json
{"version": 1, "requiredFor": ["search"]}
```

Mga suporta `discover` (pagtuklas), `search` (paghahanap), `detail` (details), `chapter` (catalogue), `content` (teoriya ng katawan) at `all` (lahat). Multiple operations Maaaring pagsamahin. Ang distinksiyon o walang laman na mga hanay ay nagpapatuloy sa lumang pag-uugali at hindi aktibong maharang. Ang mga detalye ay kasalukuyang nakakarga sa pamamagitan ng directory requests, kaya ang mga kahilingan ng directory ay na matugunan ang parehong detalye at mga kahilingan ng kabanata. Ang Kabanata `lock` ay hindi nagdaragdag ng VIP sa representasyon.

Configure sabay-sabay `auth.entries` Ortanda. `loginUrl` Bilang isang entry point para sa login. Ang lumang web page login ay maaari lamang ideklara `auth.version` 、 `requiredFor` at opsyonal `registration` , Cookie patuloy na iligtas ng independiyente ng kliyente.Ang client na mga pahiwatig upang i-update ang mga tuntunin kapag ang login ay hinihiling ngunit ang access ay nawawala.

Sinusuri ng kliyente ang mga lokal na dokumentong login bago ang kahilingan; "doon login" ay ipinapakita kapag walang patunay, at " login" ay ipinapakita kapag may malinaw na pag-alis. Kapag ang login ay matagumpay, bumalik sa orihinal na pahina at subukan muli, at ang pagkansela ay hindi nag-udyok ng isang retry. Multiurce search ay nagpapahiwatig lamang ng apektadong pinagmulan, at ang iba pang mga resulta ay patuloy na magpapakita. ang mga ito ay hindi impluwensyahan 403 o higit pa. VIP Walang bisa ang lock upang i-in; nakaayos `expired` Ginagamit pa rin ang kondisyon upang kilalanin na walang bisa ang sesyon.


### Di - binuong web login hanggang auth

Ang bagong tuntunin ay hindi na nagsasaayos ng nangungunang antas `loginUrl` . Ang mapagkakatiwalaang code site ay gumagamit ng buong sesyon ng Cookie:

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` at `extract` Cross-commercing; hindi pagpuno sa aktwal na Cookie. HTTPS Web-pahinang mga pagtalon ay maaaring panatilihin; cross-sources o mga functions ay hindi pinapayagan na magdala ng login sesyon. Normal na pangalan ay Cookie/ localStorage Ang pamamaraan ng paghinto ay nananatiling pareho.

Matanda Na `loginUrl` awtomatikong inuri bilang `auth.entries` sa pag-angkat, pagbasa at pag-aayos ng database; hindi-walang laman `entries` Ang Cookie ay maaaring patuloy na gamitin nang tuwiran sa pahina login sa dating ligtas na imbakan. Ang dating tuntunin ay hindi nagbabago sa unang gamit ng presets Cookie upang ilipat ang ligtas na imbakan, at ang panloob na katugmang impormasyon ay maaaring patuloy na gamitin upang huwag mawala ang pandarayuhan; ibinibigay ang karapatan sa paglabas ng tag at hindi kailanman pumasok sa pampublikong pagluluwas. Ang page ng edit ay nagpapakita lamang ng auth, wala nang iba pang independiyenteng login. URL o Iluto ang mga input box.


### Pampublikong Depault para sa Login Form API

Ang `auth.entries[].fields[].defaultValue` ay isang opsyonal na strando na ginagamit lamang para sa panimulang pag-iisyu ng mga anyong login para sa API :

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

Ang nabanggit na mga bahagi ng mesa sa portal ay nangangailangan pa rin ng aktuwal na mga tuntunin na dapat isaayos. Ang default account password ay impormasyon na hayagang ibinabahagi sa mga tuntunin at ginagamit lamang para sa mga salaysay na nais ibigay ng awtor; `secret` na balat lamang ang mga kahon ng input at hindi naglalagay ng impormasyon sa nilalaman ng mga tuntunin.

Ang nasagip na mga personal na anyo o mga switch ng memorya ay naglalagay ng priyoridad: ang password ay pinananatiling walang laman kapag ang account number ay nai-iligtas, at ang pinagsaluhang password ay hindi hinahalo; hindi muling-enter ni pinupunan ang default na halaga pagkatapos na ang memorya ay sarado.Ang mga pagbabago, bakante, o ang mga pagbabago sa mga pag-uuri sa kasalukuyang pahina ay nag-udyok lamang ng reaksyon.Ang mga awtor ay hindi nagdadagdag o nagbabago ng defaultValue hindi nagpapawalang bisa sa mga umiiral na anyong personal o mga dokumentong pang-tunay.Ang mga pagpapahalaga ay hindi makukuha lamang para sa paggamit ng UII, at ang mga serbisyong pang-impormasyon ay nagbibigay ng mga entidad na pinatutunayan lamang sa pamamagitan ng paggamit na ito.
