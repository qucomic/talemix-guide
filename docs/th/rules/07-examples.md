# ตัวอย่างกฎฉบับเต็ม

ต่อไปนี้เป็นตัวอย่างของแม่แบบที่มีโครงสร้างครบชุดซึ่งนําเข้าได้ JSON. `example.com` เป็นชื่อ โดเมนและตัวเลือกยังเป็นโครงสร้างการเสนอที่ต้องแก้ไขเพื่อรับข้อมูลจริงจากเว็บไซต์เป้าหมาย.

## ตัวอย่าง I: กฎนิยายที่น้อยที่สุด

```json
{
  "id": "guide-basic-novel",
  "name": "手册示例小说",
  "author": "Ikan",
  "host": "https://www.example.com",
  "contentType": 1,
  "enabled": true,
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword&page=$page",
  "searchNextUrl": "a.next@href",
  "searchList": ".book-list .book-item",
  "searchName": ".title>a@text",
  "searchCover": ".cover@src",
  "searchAuthor": ".author@text",
  "searchDescription": ".description@text",
  "searchResult": ".title>a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/list/$page\n分类::玄幻::/sort/1/$page\n排行::热门::/top/hot/$page",
  "discoverNextUrl": "a.next@href",
  "discoverList": ".book-list .book-item",
  "discoverName": ".title>a@text",
  "discoverCover": ".cover@src",
  "discoverAuthor": ".author@text",
  "discoverDescription": ".description@text",
  "discoverResult": ".title>a@href",
  "enableMultiRoads": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": "#content@text"
}
```

หมายเหตุ:

- `chapterUrl` ออกจากช่องว่าง, ไดเรกทอรีร้องขอรายละเอียดของหน้าที่มีที่ `searchResult` / `discoverResult`.
- `contentUrl` เหลือช่องว่าง `chapterResult` ร้องขอโดยตรงในข้อความ.
- `searchNextUrl` / `discoverNextUrl` รับลิงก์หน้าจริงจากการตอบสนองปัจจุบัน.

## ตัวอย่าง II: POST + GBK + JavaScript โนเวล

```json
{
  "id": "guide-gbk-js-novel",
  "name": "手册示例 GBK 小说",
  "host": "https://www.example.com",
  "contentType": "novel",
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "useCryptoJS": true,
  "loadJs": "function cleanTitle(value) { return String(value).replace(/\\s+/g, ' ').trim(); }\nfunction requestSign(value) { return CryptoJS.MD5(value).toString(); }",
  "enableSearch": true,
  "searchUrl": "@js:\n(() => {\n  const ts = String(Date.now());\n  return {\n    url: '/modules/article/search.php',\n    method: 'post',\n    headers: {\n      'Referer': host,\n      'X-Sign': requestSign(keyword + ts)\n    },\n    body: {searchkey: keyword, page: page, ts: ts},\n    requestEncoding: 'gbk',\n    responseEncoding: 'gbk'\n  };\n})()",
  "searchList": ".searchresult>p",
  "searchName": "a@text@js:cleanTitle(result)",
  "searchAuthor": ".author>a@text",
  "searchResult": ">a:nth-child(1)@href",
  "enableDiscover": false,
  "chapterList": "#chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentNextUrl": "@js:\n(() => {\n  const links = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return links ? links[1] : null;\n})()",
  "contentItems": "#content@html"
}
```

จุดสําคัญ:

- JS ที่อยู่วัตถุแยก `requestEncoding` จาก `responseEncoding` ในเวลาเดียวกัน
- `loadJs` ฟังก์ชันถูกฉีดเมื่อเซสชันเริ่มใช้ส่วนอื่นๆ JSs สามารถโทรได้โดยตรง
- `a@text@js:cleanTitle(result)` เป็นสายเจเอสซึ่งทําความสะอาดแต่ละชื่อแยก.
- `result` ของ `contentNextUrl` เป็นช่วงพักข้อความในปัจจุบันของ HTML.

## ตัวอย่างที่สาม: การ์ตูนทั่วไปและหัวแบบภาพถ่าย

```json
{
  "id": "guide-basic-manga",
  "name": "手册示例漫画",
  "host": "https://www.example.com",
  "contentType": 0,
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "enableSearch": true,
  "searchUrl": "/search?keyword=$keyword&page=$page",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "searchAuthor": ".author@text",
  "searchResult": "a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/manga/$page",
  "discoverList": ".manga-card",
  "discoverName": ".name@text",
  "discoverCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "discoverAuthor": ".author@text",
  "discoverResult": "a@href",
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterCover": "img.chapter-cover@src@js:({url: result, headers: {Referer: host}})",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1'\n  }\n})"
}
```

`searchCover`, `discoverCover`, `chapterCover` และ `contentItems` ใช้รูปแบบเดียวกัน `{url, headers}`.ครอบคลุมทรัพยากรที่ใช้งานครั้งแรก; `contentItems` ใช้ทั้งหมด `data-src` และส่งกลับในแต่ละ URL เป็นวัตถุอิสระ.

## ตัวอย่างสี่: ชนพื้นเมือง AES - CBC คาร์ทูน

```json
{
  "id": "guide-aes-manga",
  "name": "手册示例 AES 漫画",
  "host": "https://www.example.com",
  "contentType": "manga",
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": ".cover@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})",
  "searchResult": "a@href",
  "enableDiscover": false,
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-r-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 ...'\n  },\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    keyEncoding: 'utf8',\n    ivEncoding: 'utf8',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})"
}
```

ด้วยวิธีนี้:

- ปรับใช้การดาวน์โหลดภาพถ่ายของคุณเอง;
- เพื่อตอบโต้การประมวลผลแบบไบนารี
- AES–CBC / PKCS7; พ.ศ.
- JS ไม่ส่งข้อความลับจํานวนมากทั้ง `CryptoJS` ไม่ผ่าน
- วัตถุขนาด AES ชิ้นเดียวกันนี้ สามารถใช้ได้ทั้งบนปกและในภาพการ์ตูน

## ตัวอย่างที่ห้า: การเปลี่ยนชื่อ JS ไบต์

```json
{
  "id": "guide-custom-image-manga",
  "name": "手册示例自定义图片处理",
  "host": "https://www.example.com",
  "contentType": 0,
  "loadJs": "function decodeImage(context) {\n  const bytes = new Uint8Array(context.bytes);\n  const key = context.args.xorKey;\n  for (let i = 0; i < bytes.length; i++) {\n    bytes[i] = bytes[i] ^ key;\n  }\n  return {bytes: Array.from(bytes), mimeType: 'image/webp'};\n}",
  "enableSearch": false,
  "enableDiscover": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'js',\n    handler: 'decodeImage',\n    args: {xorKey: 23}\n  }\n})"
}
```

`decodeImage` แทนที่เว็บไซต์ที่มีการแปลงจริงโดย

ชื่อหน้าปก JS ยังอ้างอิงโดยตรงถึงผู้ดูแลคนเดียวกันเช่น:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: {Referer: host},
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {xorKey: 23}
  }
})
```

`decodeImage` จะต้องถูกกําหนดใน `loadJs`. เมื่อการเก็บรวบรวมถูกฟื้นฟู `loadJs` จะถูกประมวลผลอีกครั้งแต่ตัวแปรทั่วโลกที่สร้างขึ้นบนพื้นฐานชั่วคราวระหว่างขั้นตอนการค้นหาจะไม่ได้รับการฟื้นฟูดังนั้นพารามิเตอร์ที่จําเป็นจะต้องวางใน `args`.

## ตัวอย่างที่ 6: การค้นพบน้ําตกที่ไหลลงมา

เนื้อหาในช่องข้อมูล `discoverUrl`:

```javascript
@js:
({
  url: `${host}/booklist?${params.join("&")}`,
  headers: {Referer: host}
})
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
        {"option": "玄幻", "value": "1"},
        {"option": "都市", "value": "2"}
      ]
    },
    {
      "name": "状态",
      "key": "status",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "连载", "value": "1"},
        {"option": "完结", "value": "2"}
      ]
    }
  ]
}
```

เมื่อใช้ใน JSON, การหยุดบรรทัดและเครื่องหมายดับเบิลไลม์ต้องระบุตําแหน่งอย่างถูกต้อง; ด้านบนสามารถวางโดยตรงในเครื่องมือแก้ไขกฎหลายบรรทัดที่ใช้ได้

## ความเปรียบต่างกับลําดับการเขียนแบบซับซ้อน

1. เขียนเพียง `host + searchUrl + searchList + searchName + searchResult` ยืนยันว่ารายชื่อดังกล่าวประสบความสําเร็จ
2. เพิ่มหน้าปก, ผู้เขียน, สถานะและโปรไฟล์
3. เขียน 3 ชุด `chapterList + chapterName + chapterResult`.
4. เขียน `contentItems` เพื่อรับประกันความสําเร็จของร่างกายหนึ่งหน้า
5. เพิ่มหน้าสุดท้าย, POST, GBK, JS, WebView หรือการเปลี่ยนแปลงภาพ

นี่ทําให้ง่ายขึ้นที่จะตัดสินว่าคําขอ, รายการ, หรือกฎสนามเป็นคําถามเกี่ยวกับความผิดพลาดในแต่ละครั้งที่มีการนําเอาตัวแปรใหม่มาใช้.
