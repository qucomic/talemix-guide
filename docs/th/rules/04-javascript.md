# JavaScript

JavaScript ใช้สําหรับการคํานวณ, ที่อยู่แบบไม่ตายตัว, ลายเซ็น, จํานวนเต็มข้อมูลและค่าที่ตั้งที่กําหนดเองซึ่งไม่สามารถแสดงได้โดยตัวเลือกส่วนปลายมือถือที่ใช้อยู่จะใช้สคริปต์ควบคุมการทํางาน QuickJS

## พื้นฐาน

```javascript
@js:
(() => {
  return result.trim();
})()
```

รหัสขั้นตอน:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

กฎของ JS สามารถคืนได้:

- `string` / `number` / `boolean`
- `null`
- JSON วัตถุ
- Array (ไม่รวมค่าด้านบน)
- คําสัญญารวมทั้งผล `async` IIFE

ช่องข้อมูลที่อยู่ (รวมที่อยู่ด้วย) `recommendUrl` ถึง `recommendFeed.nextRequest` JS) ยอมรับเท่านั้น URL สาย, สิ่งของที่ต้องการ, หรือ `null`พบว่า `discoverUrl` เจเอสสามารถส่งข้อความ, รายการ, หรือสิ่งของที่ต้องการคืนมา. `contentItems` คืนค่าเป็นรูปภาพ URL หรือโครงสร้างวัตถุโดยหน้าเตียงวาดสลับบนหน้าเดียวกันอยู่ใน `lines` จัดเรียงของวัตถุในหน้าเดียวกันและนําเสนอในเต็ม[เส้นและเส้นการวาดการ์ตูน](06-images-and-transforms.md#manga-image-lines). . วิดีโอ `contentItems` สามารถคืน URL หรือ[วัตถุทรัพยากรและอาร์เรย์ของวิดีโอ](01-fields.md#video-resources)。

## รักษาตัวแปรทั่วไป

ตัวแปรต่อไปนี้จะถูกปรับให้ทันสมัยก่อนการใช้แต่ละแบบ:

| ตัวแปร | หมายความว่า |
| --- | --- |
| `result` | ค่าที่ป้อนเข้าไปในปัจจุบันปกติจะเป็นค่าผลจากข้อมูลกํากับที่ขึ้นต้น, กฎการรับข้อมูลคือค่าลูกโซ่ปัจจุบันหรือค่าลูกโซ่ปัจจุบัน |
| `lastResult` | ตัวอย่างเช่นอาจมีการวิเคราะห์ข้อความในร่างกายเพื่อรักษาการอ่านบทนั้นไว้. |
| `baseUrl` | ที่อยู่เต็มหน้าปัจจุบัน |
| `host` | กฎ `host` |
| `page` | หมายเลขหน้าปัจจุบันเริ่มต้นที่ 1 |
| `pageSize` | ขนาดของหน้าปัจจุบันในบริบท |
| `cookie` | กําหนดบริบทของคุกกี้ |
| `keyword` | ค้นหาคํา; เวทีที่ไม่ใช่การค้นหามักจะเป็นข้อความเปล่า |

หมายเหตุ:

- JS `keyword`, `page`, `result`, ไม่ใช่ `$keyword`, `$page`, `$result`.
- อย่าขึ้นทะเบียนเขตสงวนนี้เป็นรัฐถาวรของทั้งโลกและจะถูกปรับปรุงให้ทันสมัยก่อนที่จะมีการดําเนินการครั้งต่อไป
- ประเภท `result` ขึ้นอยู่กับที่ตั้งของการประหารชีวิตซึ่งอาจจะเป็นสตริง JSON, อาร์เรย์หรือ byteอาร์เรย์ถ้าคุณต้องการใช้ `Array.isArray(result)` หรือ `typeof result` ก่อน

## เฉินเจเอสและเอกราชเจเอส

### ประมวลผลค่าค่าค่า

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS ครั้งแรกได้รับภาพรายการ URL, JS ดําเนินการในแต่ละ URL ครั้งในแต่ละครั้ง `result` เป็นสายเดียว.

### University JS: รายชื่อผู้ค้นหาด้วยตนเอง

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

ณจุดนี้เจเอสดําเนินการเพียงหนึ่งครั้ง `result` เป็นการตอบสนองทั้งหน้าปัจจุบัน

### JS ยังวิเคราะห์ต่อหลังจาก

รุ่นเก่าของกฎอนุญาตให้มีการเพิ่มเติม JSONPath, CSS หรือ XPath หลังจาก JS. รุ่นใหม่ยังรักษาระเบียบหลายหน้านี้:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

นี่ไม่ใช่ `@json:` เป็น JavaScript เครื่องยนต์จะเริ่มต้นที่ JS ด้านหน้าจากนั้นมูลค่าผลตอบแทน
ถัดไป `result`. JS จึงต้องคืนข้อความ, ออบเจ็กต์หรือรายการที่ผู้สืบทอดสามารถอ่านได้

## เลือก API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | กลับ |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

APIs เหล่านี้เดินและต้องเป็น `await` ความผิดพลาด:

```javascript
const title = css(result, ".title@text").join("");
```

ถูกต้อง:

```javascript
const title = (await css(result, ".title@text")).join("");
```

## HTTP API

```javascript
const text = await http.get("/api/data");
const text2 = await http.post("/api/search", {q: keyword}, {Referer: host});
const response = await http.request({
  url: "/api/data",
  method: "GET",
  headers: {Referer: host},
  encoding: "gbk"
});
const bytes = await httpByte("/binary/file", {Referer: host});
```

API สําหรับรายละเอียดที่ส่งค่ากลับมา [ที่อยู่และการร้องขอ](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` ดําเนินการครั้งเดียวในการเริ่มต้นของวาระการบังคับใช้กฎ, เหมาะสมสําหรับงานสาธารณะ:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

สนามอื่นๆถูกเรียกโดยตรงว่า:

```javascript
@js:normalizeTitle(result)
```

ได้ตกลง:

- `loadJs` นิยามเฉพาะฟังก์ชั่นและค่าคงที่ที่จําเป็นและไม่ส่งคําขอที่เกี่ยวข้องกับหน้าปัจจุบันที่เวทีเริ่มต้น.
- ตัวแปรที่มีร่วมกันทั่วโลก มองเห็นได้ในกฎที่มองเห็นได้เท่านั้น กระแสน้ํา/คลื่นเสียงเดียวกันและกฎที่แตกต่างกัน
- การค้นหา, การค้นพบและรายละเอียดของงานแต่ละครั้งมีการจัดการ; หมวดหมู่ของงานและร่างกายของงานมีกระแสงานเดียวกัน.
- วาระงานถูกปล่อยหลังจากออกจากโพรเซสที่สอดคล้องกันแล้วและไม่สามารถพิจารณาฐานข้อมูลถาวรได้

## CryptoJS

มีสองตัวเลือก:

```json
"useCryptoJS": true
```

หรือใช้ `CryptoJS` โดยตรงในกฎ การใช้งานทั่วไป:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Standard AES - CBC / ECB เพื่อถอดรหัสภาพการ์ตูนไม่แนะนําให้มีการส่งภาพโดยคู่มือจํานวนมากมายข้ามสะพานใน JS โปรดใช้ [การแปลงภาพดั้งเดิม AES](06-images-and-transforms.md#aes-images)。

## ตัวประมวลผลภาพ JS ที่มีชื่อ

นี่คือข้อตกลงการเปลี่ยนแปลงของข้อมูลพิเศษสําหรับรูปภาพไม่ใช่ JS ทั่วไปกําหนดฟังก์ชันที่มีชื่อในปี `loadJs`:

```javascript
function decodeImage(context) {
  const bytes = new Uint8Array(context.bytes);
  // 按站点算法修改 bytes
  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

`contentItems` จะคืนค่ากลับมาเป็นชื่อและพารามิเตอร์เท่านั้น:

```javascript
img@data-src@js:({
  url: result,
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {version: 1}
  }
})
```

เจอกันตอนจบของข้อตกลงนะ [ชื่อ JavaScript การแปลงภาพ](06-images-and-transforms.md#named-javascript-image-transforms)。

## ข้อจํากัดด้านความปลอดภัยและทรัพยากร

- โพรเซส JSS โดยปริยายแล้วจะทํางานเกินเวลาประมาณ 5 วินาทีการประมวลผลจะถูกยุติการทํางานหลังจากเวลานั้นผ่านไปและจะไม่สามารถทํางานได้ต่อไปในพื้นหลัง
- มีขีดจํากัดสูงในเรื่องจํานวนความจํา, สแต็ก, สะพาน, และคําสัญญาที่ไม่ได้ทําให้สําเร็จ.
- ไม่มีความสามารถในการอ่านระบบ
- การนําเข้าของญาติ, แน่นอน `file:`, HTTP / HTTPS ห้ามใช้โมดูลภายนอกแบบไม่ตายตัว
- ไม่ต้องใช้ตัวจับเวลาหรือออกจากงานหลังเวลาจริง

## Proup Language

### `ReferenceError: content is not defined`

ตัวแปรจะใช้ได้เฉพาะในบล็อกที่มันประกาศ:

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

```javascript
// 正确
let content;
if (title) {
  content = await css(result, "a@href");
} else {
  content = await css(result, "html");
}
return content;
```

### `TypeError: not a function`

ปกติ:

- `await css(...)`; พ.ศ.
- ฟังก์ชัน Calls ไม่นิยามใน `loadJs`;
- พิจารณาว่าไบเตสกลับมาโดย `httpByte` เป็นวัตถุของ `{bytes: ...}`.

### `Unexpected token '<'`

The JS source code is not `<` ตามปกติแต่การตอบสนอง HTML ถูกส่งต่อไปยัง `JSON.parse`. ตรวจดูก่อนว่า HTTP อยู่ในสถานะใดบ้าง, การตอบรับคืออะไร, และการตรวจสอบว่าหน้าตรวจความถูกต้อง/ logging-in ถูกเปลี่ยนทิศทางหรือไม่
