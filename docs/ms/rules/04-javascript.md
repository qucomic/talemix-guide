# JavaScript

LUDI JavaScript digunakan untuk perhitungan, alamat dinamis, tanda tangan, integer data dan bait gubahan yang tidak dapat diekspresikan oleh pemilih. Ujung mobile saat ini menggunakan skrip aturan berjalan QuickJS.

## Asas

```javascript
@js:
(() => {
  return result.trim();
})()
```

Kode langkah:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

Peraturan JS dapat dikembalikan:

- `string` / `number` / `boolean`
- `null`
- Objek Object JSON
- Bahasa Array (termasuk nilai di atas)
- Janji, termasuk hasil `async` IIFE

Medan alamat (termasuk alamat `recommendUrl` Dan `recommendFeed.nextRequest` JS) hanya menerima URL string, objek yang diminta, atau `null`Ditemukan bahwa `discoverUrl` JS dapat mengembalikan string, daftar, atau objek yang diminta. `contentItems` 2) mengembalikan gambar URL Gambar alternatif tempat tidur pada halaman yang sama berada di `lines` susunan objek di halaman yang sama dan disajikan secara penuh.[Gambar dan garis gambar berfoto Komik](06-images-and-transforms.md#manga-image-lines)Video `contentItems` dapat kembali URL atau[Objek sumber daya video dan susunannya](01-fields.md#video-resources)。

## Variabel Global Tetap Berbahaya

Pembolehubah berikut diperbarui sebelum setiap implementasi:

| Variabel | Arti |
| --- | --- |
| `result` | Masukan saat ini. aturan alamat biasanya merupakan hasil hulu; aturan take-up adalah respon saat ini atau nilai rantai saat ini. |
| `lastResult` | Sebagai contoh, teks tubuh dapat dianalisis untuk melestarikan entri bab. |
| `baseUrl` | Alamat penuh halaman terkini. |
| `host` | Peraturan `host`. |
| `page` | Halaman nomor terkini, dimulai dengan 1. |
| `pageSize` | Ukuran halaman terkini dalam konteks. |
| `cookie` | Cookie Context (dalam bahasa Inggris). |
| `keyword` | Kata-kata pencarian; tahap non-pencarian biasanya adalah senar kosong. |

Catatan:

- JS `keyword` , `page` , `result` , bukan `$keyword` , `$page` , `$result` .
- Jangan self-cover reservasi ini sebagai keadaan global permanen, dan mereka akan diperbarui sebelum implementasi berikutnya.
- Jenis orang yang `result` bergantung pada lokasi eksekusi, yang mungkin string, JSONJika perlu, tatasusunan atau susunan byte. `Array.isArray(result)` OR atau ORANG `typeof result` Pertama.

## rantaian JS dan Kemerdekaan JS

### Dirantai JS: Eksekusi nilai-sesuai-nilai

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS Pertama mendapatkan foto URL Daftar , JS mengeksekusi masing-masing URL Satu kali, setiap kali `result` Kau hanya satu string.

### JS Independenis: Daftar Permintaan Diri

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

Pada titik ini, JS hanya mengeksekusi sekali, `result` adalah seluruh respon halaman saat ini.

### JS terus berjalan setelah

Versi lama dari aturan memungkinkan untuk penambahan JSONPath , CSS atau XPath setelah JS. Versi baru juga mempertahankan implementasi multi-tahap ini:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Ini bukan `@json:` sebagai JavaScript . mesin akan mulai dengan JS di depan, maka nilai kembali.
Tahap berikutnya `result` . JS oleh karena itu harus mengembalikan string, objek atau daftar bahwa penerus dapat membaca.

## Pemilih Ichabel API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | ♪ Back ♪ |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Ini APIs walky dan harus `await` . Error:

```javascript
const title = css(result, ".title@text").join("");
```

Secara benar:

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

* API untuk nilai pengembalian terperinci [Alamat dan Permintaan](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` Ini dilakukan sekali dalam inisialisasi sesi penegakan aturan, cocok untuk fungsi publik:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Bidang - bidang lain disebut secara langsung:

```javascript
@js:normalizeTitle(result)
```

Aku setuju.

- defines`loadJs` hanya mendefinisikan fungsi dan konstanta yang diperlukan dan tidak mengirim permintaan yang berkaitan dengan halaman saat ini pada tahap inisialisasi.
- Variabel global terkongsi hanya terlihat dalam aturan arus/session yang terlihat sama, dan aturan yang berbeda tidak berbagi objek global JS.
- Pencarian, penemuan dan rincian pekerjaan masing-masing memiliki sesi yang dikelola; katalog pekerjaan dan badan kerja berbagi aliran kerja yang sama.
- Sesi ini dirilis setelah keberangkatan dari proses yang bersangkutan dan tidak dapat dianggap sebagai basis data permanen.

## CryptoJS

Ada dua pilihan yang tersedia:

```json
"useCryptoJS": true
```

Penggunaan `CryptoJS` secara langsung dalam peraturan.

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Standar AES - CBC / ECB untuk dekripsi gambar komik, tidak menyarankan transmisi manual sejumlah besar byte melintasi jembatan di JS, silakan gunakan [Penjelmaan Gambar Asli AES](06-images-and-transforms.md#aes-images)。

## Pemproses Gambar JS Bernama

Ini adalah perjanjian perubahan byte byte byte khusus untuk gambar, bukan pemilih biasa JS. Menentukan fungsi bernama dalam `loadJs` :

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

Parameter `contentItems` mengembalikan nama dan parameter fungsi saja:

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

Aku akan menemuimu di akhir kesepakatan. [Penjelmaan Imej JavaScript](06-images-and-transforms.md#named-javascript-image-transforms)。

## Kekangan keamanan dan sumber daya

- Lulusan JS standar dilaksanakan sekitar 5 detik lembur. Lari akan dihentikan setelah waktu berlalu dan tidak akan melanjutkan berjalan di latar belakang.
- Ada batas atas pada jumlah memori, tumpukan, jembatan dan panggilan Promise yang tidak lengkap.
- Kemampuan membaca sistem tidak disediakan.
- Pengimporan modul eksternal yang relatif, absolut, `file:` , HTTP / HTTPS dan dinamis dilarang.
- Jangan bergantung pada timer atau keluar dari janji yang ada di belakang panggung.

## Kesalahan JS Biasa

### `ReferenceError: content is not defined`

Variabel hanya valid dalam blok di mana mereka dinyatakan:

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

Biasanya:

- Tidak ada `await css(...)`;
- Fungsi panggilan mikola tidak didefinisikan dalam `loadJs` ;
- Mari kita pertimbangkan bita yang dikembalikan oleh `httpByte` sebagai objek dari `{bytes: ...}`.

### `Unexpected token '<'`

Kode sumber JS biasanya tidak `<` , tetapi respon HTML ditransmisikan ke `JSON.parse` . Periksa terlebih dahulu apakah HTTP dalam keadaan, apa respon adalah dan apakah halaman tervalidasi/terlog-in dialihkan.
