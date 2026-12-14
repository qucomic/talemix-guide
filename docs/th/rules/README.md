# คู่มือกฎ

[หน้าแรก](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

กฎคือวัตถุขนาด JSON ชิ้นมันไม่ได้บันทึกเนื้อหาแต่ได้บันทึกวิธีการหาเนื้อหาต่างๆไว้แทน: ที่อยู่, โหมดร้องขอ, โหนดรายการ, การคัดเลือกสนาม, การตัดหน้าและจําเป็นที่ JavaScript.

## สี่ขั้นตอนจากหน้าหนึ่งถึงเนื้อหา

| ระยะ | ช่องข้อมูลที่อยู่ | รายการช่องข้อมูล | ผลส่งออกของกุญแจ |
| --- | --- | --- | --- |
| ค้นหา | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| พบ | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| เล่นแบบสั้นๆ | `recommendUrl` | `recommendFeed.list` หรือ `discoverList` | ผลผลิต, ละคร, และแหล่งที่มาของการจําหน่ายจ่ายแจก |
| เนื้อหา | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| ข้อความ | `contentUrl` | ไม่แยกช่องข้อมูลรายการ | `contentItems` |

ผลของระยะก่อนหน้าจะถูกป้อนไปยังระยะหลัง:

- สืบค้น/ Discovery `*Result` โดยทั่วไปแล้วรายละเอียดของงานคือที่อยู่ `itemOpenMode: "directContent"` หรือที่อยู่ที่แสดงโดยโดยตรงหรือที่อยู่เชื่อมโยงทางสื่อ
- ระยะไดเรกทอรีสามารถใช้สําหรับที่อยู่นี้ได้ใน `chapterUrl`; ทิ้งช่องว่าง `chapterUrl` ต้องการมันโดยตรง
- `chapterResult` เป็นผลมาจากบทที่ตัดต่อโดยแต่ละช่องในบทและสามารถเป็นที่อยู่ ID หรือสายใยโครงสร้างที่ใช้โดย `contentUrl` (พ.ศ.
- `chapterPayload` ข้อมูลต้นฉบับที่ส่งกลับมาพร้อมกับการตอบสนองของไดเร็กทอรีสามารถดึงข้อมูลจากโหนดปัจจุบันของบทได้
- หาก `chapterPayload` ใช้ได้ TaleMix จะข้ามคำขอเนื้อหาและแยกวิเคราะห์ด้วย `contentItems` มิฉะนั้นจะใช้ `contentUrl` เพื่อขอเนื้อหา หรือใช้ `chapterResult` โดยตรงหากฟิลด์ดังกล่าวว่าง

## นิพจน์กฎ 3 ชนิด

### 1. กฎที่อยู่

ผลตอบแทน URL หรือข้ามหรือข้ามคําร้องขอในคํา `searchUrl`, `chapterUrl`, `contentUrl`.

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

สําหรับรายละเอียดเพิ่มเติม [ที่อยู่และกฎข้อเรียกร้อง](02-address-and-request.md)。

### กฎสําหรับการแยกธาตุออก

Recember หรือรายการ JSON โหนดในรายการเช่น `searchList`, `discoverList`, `chapterList`.

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. กฎการเก็บค่า

Retrieves text, access, HTML , URL , รายการ, หรือวัตถุที่มีโครงสร้างอยู่ในคํา `searchName` , `chapterResult` , `contentItems`.

```text
.title@text
a@href
#content@html
$.data.name
```

สําหรับรายละเอียดเพิ่มเติม [เลือกและค่าต่างๆ](03-selectors-and-values.md)。

## ผู้เลือกจะเป็นญาติกับผู้ประหารชีวิต

- `searchList` / `discoverList` / `chapterList` ตอบสนองการดําเนินงานโดยสมบูรณ์.
- `searchName`, `searchAuthor`, `searchResult`, ฯลฯปัจจุบันกําลังดําเนินการองค์ประกอบ `searchList`
- `discover*` สนามถูกประหารชีวิตเมื่อเทียบกับธาตุปัจจุบัน `discoverList`.
- `chapterName`, `chapterResult` , `chapterPayload`, `chapterLock`, ตรงข้ามกับการประหารธาตุในปัจจุบัน `chapterList`; `chapterResult` และ `chapterPayload`, เสร็จสิ้นอย่างน้อย 1 คน.
- `contentItems` ตอบโต้การประหารชีวิตที่สัมพันธ์กับข้อความ; ที่ที่มี `chapterPayload` ในความสัมพันธ์กับผลลัพธ์.
- เลือกค่า `@js:` ในสายโซ่หลังของตัวเลือกที่จะประมวลผลแยกกันสําหรับแต่ละค่าที่คืนค่าในระยะก่อนหน้า

## เส้นทางการเรียนรู้

- แค่เริ่มเขียนกฏขึ้นมา[พจนานุกรมของช่องข้อมูล](01-fields.md) → [เลือก](03-selectors-and-values.md) → [ตัวอย่างเต็ม](07-examples.md)。
- เพลง,พ็อดแคสท์, หรือหนังสือเพลง:[ทรัพยากรการเล่นเสียง](01-fields.md#audio-playback)。
- วิดีโอสั้น, การแสดงตัวอย่างหรือเล่นเต็มการเล่น:[ข้อเสนอแนะให้เล่นสั้นๆ](11-short-drama-recommendations.md)。
- POST ส่วนหัวหรือ GBK ต้องการ:[ที่อยู่และการร้องขอ](02-address-and-request.md)。
- การคํานวณ, การ ถอดรหัสหรือการประชุม API ครั้งจําต้องมี:[JavaScript กฎพ.ศ.](04-javascript.md)。
- การค้นหา/ กาตาโลเก/ ข้อความร่างมีหน้าต่อไปนี้:[วาระงานของหน้า](05-pagination-and-session.md)。
- หนังสือการ์ตูนจําเป็นต้องอ้างอิงหรือ AES ถอดรหัส:[ภาพและการเปลี่ยนแปลง](06-images-and-transforms.md)。
- มีเตียงวาดหลายหลังหรือรูปวาดที่แตกต่างกันในหน้าเดียวกัน[เส้นและเส้นการวาดการ์ตูน](06-images-and-transforms.md#manga-image-lines)。
- ลบรายการภารกิจที่เลือก[ข้อผิดพลาดและการแสวงหาบ่อยๆ](08-troubleshooting.md)。

## ให้คําแนะนําและทําได้

เอกสารนี้ใช้สองป้าย

- ~แนะนํา~: Clarity of the contriclogy bolic, e.g., โครงสร้างวัตถุ, วัตถุโครงสร้าง.
- ~ รุ่นเก่านั้นเข้ากันได้~: การเขียนคงไว้สําหรับการนําเข้ากฎข้อเดิม ESO / Ikan, e. `@headers{...}` image, `searchKey`, `searchPage`. กฎใหม่สามารถใช้ได้แต่ไม่สามารถแนะนําให้ขยายโพรโทคอลสตริงเหล่านี้ต่อไปได้


## ต้องการล็อกอินและเข้าใช้

แหล่งที่จะล็อกอิน: อ่าน [ปรับตั้งค่าการตรวจสอบสิทธิ์ให้พอดี](09-authentication.md). กฎใหม่นี้ใช้ `auth`; เว็บไซต์รหัสการตรวจสอบสิทธิ์สามารถใช้ `webview` + `cookieMode: "all"` เพื่อประกาศว่าปฏิบัติการใดต้องการการล็อกอินโดย `requiredFor`. ข้อพิสูจน์ที่แท้จริงคือให้มันเป็นอิสระบนด้านข้างของลูกค้าบทที่ `chapterLock` รักษาไวยากรณ์เดิม.


การปรับแต่งโดเมนการสํารองข้อมูลเห็น [backupHosts: จํากัดการร่วมและการตรวจสอบสิทธิ์พ.ศ.](10-backup-hosts.md)。
