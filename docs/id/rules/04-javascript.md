# JavaScript

JavaScript digunakan untuk perhitungan, alamat dinamis, tanda tangan, integer data dan byte gubahan yang tidak dapat diungkapkan oleh pemilih. Ponsel saat ini menggunakan QuickJS aturan script.

## Dasar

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
- Objek JSON
- Array (termasuk nilai di atas)
- Janji, termasuk hasil `async` IIFE

Ruas alamat (termasuk alamat dari `recommendUrl` dan `recommendFeed.nextRequest` JS) hanya menerima URL string, objek yang diminta, atau `null`Itu ditemukan bahwa `discoverUrl` JS dapat mengembalikan string, daftar, atau objek yang diminta. Comic `contentItems` mengembalikan gambar URL atau objek terstruktur oleh halaman. alternatif menggambar tempat tidur di halaman yang sama adalah di `lines` array objek pada halaman yang sama dan disajikan secara penuh.[Baris foto dan gambar](06-images-and-transforms.md#manga-image-lines)Video `contentItems` dapat kembali URL atau[Objek sumber daya video dan array mereka](01-fields.md#video-resources)。

## Simpan Variabel Global

Variabel berikut dimutakhirkan sebelum setiap implementasi:

| Variabel | Artinya |
| --- | --- |
| `result` | Masukan saat ini. Aturan alamat biasanya adalah hasil upstream; aturan taking-up adalah jawaban atau nilai rantai saat ini. |
| `lastResult` | Hasil dari fase upstream. Sebagai contoh, teks tubuh dapat dianalisis untuk melestarikan entri bab. |
| `baseUrl` | Alamat lengkap halaman saat ini. |
| `host` | Aturan `host`. |
| `page` | Nomor halaman saat ini, dimulai dengan 1. |
| `pageSize` | Ukuran halaman saat ini dalam konteks. |
| `cookie` | Aturan Cookie context. |
| `keyword` | Cari kata; tahap pencarian non- biasanya string kosong. |

Catatan:

- JS `keyword`, `page`, `result`, bukan `$keyword`, `$page`, `$result`.
- Jangan mencakup sendiri-pemesanan ini sebagai keadaan global permanen, dan mereka akan diperbarui sebelum implementasi berikutnya.
- Tipe `result` tergantung pada lokasi eksekusi, yang mungkin string, JSON, array atau byte array. Jika Anda perlu menggunakan `Array.isArray(result)` atau `typeof result` pertama.

## Rantai JS dan Kemerdekaan JS

### JS Terrantai: Pengeksekusi Valueby- value

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS Pertama dapatkan foto URL daftar, JS eksekusi masing-masing URL sekali, setiap kali `result` adalah string tunggal.

### JS Independen: Daftar Akuisisi-Self

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

Pada titik ini, JS hanya mengeksekusi sekali, `result` adalah seluruh respon halaman saat ini.

### JS terus mengurai setelah

Versi lama dari aturan tersebut memungkinkan penambahan JSONPath, CSS atau XPath setelah JS. Versi baru ini juga mempertahankan implementasi multi- tahap:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Ini bukan `@json:` sebagai JavaScript mesin akan mulai dengan JS di depan, maka nilai kembali.
Tahap berikutnya `result`JS harus mengembalikan string, objek atau daftar yang dapat dibaca penerus.

## Pemilih API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Mundur |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Ini APIs adalah walky dan harus `await`.

```javascript
const title = css(result, ".title@text").join("");
```

Benar:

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

API untuk nilai pengembalian rinci [Alamat dan Permintaan](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` dilakukan sekali dalam inisialisasi dari sesi penegakan aturan, cocok untuk fungsi publik:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Bidang lain dipanggil secara langsung:

```javascript
@js:normalizeTitle(result)
```

Telah setuju:

- `loadJs` hanya mendefinisikan fungsi dan konstanta yang diperlukan dan tidak mengirim permintaan yang berhubungan dengan halaman saat ini pada tahap inisialisasi.
- Variabel global bersama hanya terlihat dalam aturan stream / sesi yang terlihat sama, dan aturan yang berbeda tidak berbagi objek global JS.
- Pencarian, menemukan dan rincian pekerjaan masing-masing memiliki sesi yang dikelola; katalog pekerjaan dan tubuh pekerjaan berbagi aliran kerja yang sama.
- Sesi ini dirilis setelah keberangkatan dari proses yang berhubungan dan tidak dapat dipertimbangkan sebagai basis data permanen.

## CryptoJS

Dua opsi tersedia:

```json
"useCryptoJS": true
```

atau gunakan `CryptoJS` secara langsung dalam aturan. Penggunaan umum:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Standar AES - CBC / ECB untuk gambar komik dekripsi, tidak merekomendasikan transmisi manual dari sejumlah besar byte melintasi jembatan di JS, silakan gunakan [Transformasi Gambar AES Asli](06-images-and-transforms.md#aes-images)。

## Prosesor Gambar JS dinamai

Ini adalah spesial byte mengubah perjanjian byte untuk gambar, bukan sebuah selectioner biasa JS. Defines sebuah fungsi bernama dalam `loadJs`:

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

`contentItems` kembali nama fungsi dan parameter saja:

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

Aku akan menemuimu di akhir kesepakatan. [Nama Transformasi Gambar JavaScript](06-images-and-transforms.md#named-javascript-image-transforms)。

## Batas keamanan dan sumber daya

- Eksekusi JS bawaan sekitar 5 detik dari lembur. Jalankan akan diakhiri setelah waktu berlalu dan tidak akan melanjutkan berjalan di latar belakang.
- Ada batas atas pada jumlah memori, tumpukan, jembatan dan panggilan Promise belum selesai.
- Tak ada kemampuan membaca sistem yang tersedia.
- Impor relatif, mutlak, `file:`, HTTP / HTTPS dan modul eksternal dinamis dilarang.
- Jangan bergantung pada timer atau keluar dari saat Promise di belakang panggung tugas.

## Galat JS Biasa

### `ReferenceError: content is not defined`

Variabel hanya valid dalam blok dimana mereka dideklarasikan:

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
- Fungsi panggilan tidak didefinisikan dalam `loadJs`;
- Pertimbangkan byte yang dikembalikan oleh `httpByte` sebagai objek dari `{bytes: ...}`.

### `Unexpected token '<'`

Kode sumber JS tidak biasanya `<`, tetapi respon HTML ditransmisikan ke `JSON.parse`. Periksa dulu apakah HTTP dalam suatu kondisi, apa respon dan apakah halaman tervalidasi / log-dalam halaman diarahkan.
