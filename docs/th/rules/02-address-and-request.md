# ที่อยู่และคำขอ

`searchUrl`. `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` และเป็นส่วนหนึ่งของหน้า. ภารกิจนี้ไม่ใช่แค่กลับมาเป็น URL, แต่ยังบรรยายวิธีการ, headers, และรหัส.

## ต้นแบบแบบธรรมดา URL

ที่อยู่ที่ง่ายที่สุดคือข้อความ:

```text
/search?q=$keyword&page=$page
```

ตัวแปรแม่แบบที่รองรับ:

| แนะนํา | ความเข้ากันได้ | หมายความว่า |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | ค้นหาคํา |
| `$page` | `${page}`、`{{page}}`、`searchPage` | หมายเลขหน้าปัจจุบันเริ่มด้วย 1 |
| `$pageSize` | `${pageSize}` | บริบทของหน้าโดยทั่วไปจะเป็น 20 |
| `$result` | `${result}` | เพิ่มผลการกระทู้, เช่น, รายละเอียดหรือบทที่อยู่ที่อยู่ |
| `$lastResult` | `${lastResult}` | ที่อยู่แม่แบบตรงกับผลลัพธ์ของข้อมูลต้นน้ํา |
| `$host` | `${host}`、`{{host}}` | กฎ `host` |
| `$baseUrl` | `${baseUrl}` | ที่อยู่หน้าปัจจุบัน |

จะแทนที่แม่แบบได้ครั้งเดียวหาก `keyword` เป็นข้อความ `$page` จะไม่มีการแทนที่ตัวแปรหมายเลขหน้า

### สัมพัทธ์ URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` จําแนกชื่อโดเมนในปัจจุบัน
- `../page/2.html`. parasted สัมพันธ์กับไดเร็กทอรีปัจจุบัน.
- `//cdn...` เป็นที่อยู่เชิงสัมพันธ์ของโปรโตคอลนี้และทรัพยากรภาพจะถูกรวมเข้าด้วยกันตาม HTTPS; ที่อยู่หน้ากระดาษชี้ถึงข้อความที่สมบูรณ์ของ `https://`.

## วัตถุที่ร้องขอมา

** แนะนําให้ใช้อีกครั้ง ** ถูกปรับให้กลับไปใช้ออบเจ็กต์เมื่อ POST, หัวจดหมายหรือโค้ดที่ต้องการ:

```javascript
@js:
(() => {
  return {
    url: "/api/search",
    method: "post",
    headers: {
      "Referer": host,
      "X-Requested-With": "XMLHttpRequest"
    },
    body: {
      keyword: keyword,
      page: page
    },
    requestEncoding: "utf-8",
    responseEncoding: "utf-8"
  };
})()
```

| คุณสมบัติ | ชนิด | หมายเหตุประกอบ |
| --- | --- | --- |
| `url` | ข้อความ | 2551 สามารถอ้างอิงได้ URL. |
| `method` | ข้อความ | ค่าปริยาย `GET` ซึ่งถูกเปลี่ยนเป็นอักษรตัวใหญ่ |
| `headers` | เรื่อง | ค่าของกุญแจจะถูกแปลงเป็นข้อความและชื่อหัวจดหมายจะถูกจัดการด้วยตัวพิมพ์เล็ก/ ใหญ่ |
| `body` | ฤดูใบไม้ผลิ/ ออบเจก/ รายการ/ JSON | ร้องขอร่างกายข้อความถูกส่งโดยข้อความค่าอื่นถูกใช้เป็น JSON ข้อมูล |
| `requestEncoding` | ข้อความ | URL / ร้องขอรหัส, สนับสนุน UTFAnd... GBK ซีรีส์ |
| `encoding` | ข้อความ | ~ รุ่นเก่าที่เข้ากันได้~: `requestEncoding` นามแฝงซึ่งไม่รวมการถอดรหัส |
| `responseEncoding` | ข้อความ | ตอบโต้ด้วยการถอดรหัสข้อความเช่น `gbk` |
| `skip` | ออด | `true` ระบุว่าคําขอปัจจุบันถูกมองข้ามไปอย่างมาก |

JavaScript ส่งกลับข้อความ URL หรือวัตถุไม่ได้ถูกแทนที่ด้วยแม่แบบ `$page`/`${keyword}` ข้อความแม่แบบควรจะถูกใช้โดยตรงใน JS เพื่อคํานวณ:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Static JSON วัตถุที่ร้องขอ

ไม่ต้องการ JavaScript หรือเขียนข้อความ JSON ในสนามที่อยู่:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

ข้อความในสแตกติก JSON จะถูกส่งกลับไปยังรายการที่แทนที่แม่แบบของผู้บริหาร; JS จะส่งกลับรายการ

## ยกเลิกการร้องขอ

ค่าผลลัพธ์ต่อไปนี้จะสร้าง "การร้องขอการกระโดด":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

กฎ `""` ไม่ได้หมายความว่าการคืนข้อมูล `null` เป๊ะ: ช่องว่างทั่วไปหมายถึงที่อยู่ปริยายโดยใช้โพรเซสซึ่งกฎที่มองเห็นได้ `null` หมายถึงไม่มีการส่งคําขอ

## GBK ร้องขอและตอบโต้

```javascript
@js:
({
  url: `/search.php?key=${keyword}`,
  method: "post",
  body: { searchkey: keyword },
  requestEncoding: "gbk",
  responseEncoding: "gbk"
})
```

- `requestEncoding: "gbk"` สําหรับพารามิเตอร์จีน URL และอุปทาน
- GBK ร่างกายวัตถุจะส่งโดย `application/x-www-form-urlencoded; charset=gbk`.
- `responseEncoding: "gbk"` ใช้เพื่อตอบสนองต่อการถอดรหัสโปรแกรมที่ไม่ได้เติมลงไปหมายถึง HTTP Charet, HTML/XML charcets, UTF - 8 transferential, การพยายามครั้งสุดท้าย GBK.
- ~ รุ่นเก่า `encoding: "gbk"` เพียงทําแผนที่รหัสร้องขอ~ ~. ถ้าตอบโต้ต้องเท่ากับ GBK, write `responseEncoding` อย่างชัดเจน.

<a name="webview-mode"></a>
## โหมด WebView

กฎระดับบนสุด:

```json
"fetchMode": "webview"
```

โหมดนี้ใช้วาระงานของเบราว์เซอร์แบบใช้ภาพเพื่อโหลดหน้าแล้วกลับไปใช้การแปลค่า HTMLThat ของสิ่งที่ต้องการ JavaScript, การเติมสี, การล็อกอินคุกกี้หรือ Site values GET หน้า

การเย็บกระดาษ:

- เท่านั้น GET รองรับการนําร่อง
- ไม่สามารถเชื่อมต่อไปยังเซิร์ฟเวอร์ IMAP %s ในแบบนิรภัย:
- ไม่ได้แอบกลับไปที่ HTTP เมื่อ WebView ไม่สามารถแสดง POST ได้เนื่องจากมันจะเสียวาระของเบราว์เซอร์ที่มีการตรวจสอบแล้ว
- อย่าเขียน `@webview:`. การประเมินที่อยู่ปัจจุบันปฏิเสธคํานําหน้า `@webview:`, `@web:`, `@http:` และ `@hetu:`.

## วาระการใช้งานสําหรับคุกกี้

- HTTP ตอบสนอง `Set-Cookie` จะเข้าสู่วาระการปกครอง.
- คุกกี้แยกด้วยกฏ, ชื่อโดเมน, พาธและความปลอดภัยและไม่ส่งชื่อโดเมนที่ไม่เกี่ยวข้อง
- WebView วาระงานเก็บคุกกี้และสถานะการตรวจสอบสิทธิ์ของเบราว์เซอร์ไว้
- `http.*` ใน JS นอกจากนี้ยังผ่านระดับการร้องขอที่ควบคุมเดียวกันและไม่ใช่เครือข่ายที่ไม่ได้ทํางานอิสระ

<a name="javascript-requests"></a>
## ร้องขอจาก JS Central

```javascript
const text = await http.get("/api/list");
const posted = await http.post("/api/search", { q: keyword }, {
  "X-Requested-With": "XMLHttpRequest"
});
const response = await http.request({
  url: "/api/detail",
  method: "GET",
  headers: { "Referer": host },
  encoding: "gbk"
});
```

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` ตอบกลับข้อความตอบ.
- `http.request(options)` จะได้ค่า `{status, url, headers, body, bytes}`.
- `httpByte(url, headers)` จะได้ค่า tembers. กฎมาตรฐานไม่ได้ใช้มันในการประมวลผลภาพควรใช้การถอดรหัสภาพด้วย [การแปลงภาพแบบโครงสร้าง](06-images-and-transforms.md)。

## มีข้อผิดพลาดทั่วไป

- `url` United: `var url = https://...` ไม่ใช่ JS ตามกฎหมายและควรเขียน `var url = "https://..."`.
- ทําให้สัญลักษณ์เชื่อมต่อ URL: `[https://a.com](https://a.com)` ใช้ไม่ได้ `host`; เหลือเพียง `https://a.com`.
- ใน JS `$keyword`: JS ตัวแปร `keyword`, `$keyword` เป็นเพียงต้นแบบที่อยู่ทั่วไป
- รหัสที่อยู่. `@js:` แหล่งที่มา URL: นี้มักแสดงว่าสนามไม่ได้ป้อนค่าที่อยู่ในขั้นตอนการประเมินหรือตัวเลือกหน้าได้ถูกเขียนผิดไปยังสนามที่อยู่
