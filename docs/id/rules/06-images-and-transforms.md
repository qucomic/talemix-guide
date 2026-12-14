# Gambar dan transformasi

`discoverCover`, `searchCover`, `chapterCover`, komik, `contentItems` gunakan set foto protokol sumber daya yang sama. Mereka dapat kembali ke gambar normal URL atau ke sumber daya gambar terstruktur. Sumber daya terstruktur akan ditampilkan secara terpisah oleh "Alamat Foto", "header independen dari gambar" dan "Bytes setelah mengunduh".

## Cacah ruas dan hasil yang diterapkan

| Ruas | Penggunaan Hasil |
| --- | --- |
| `discoverCover` | Sumber daya foto efektif pertama untuk menemukan pekerjaan saat ini |
| `searchCover` | Sumber daya foto pertama yang valid dari pencarian untuk pekerjaan saat ini |
| `chapterCover` | Sumber daya gambar pertama yang valid untuk bab saat ini |
| Comics `contentItems` | Semua foto sumber daya, kembali dalam urutan sesuai aturan |

Semua empat bidang didukung lima bentuk berikut:

1. String normal URL;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Aturan rantai (misalnya, `img@src@js:...`) akan dieksekusi secara terpisah untuk setiap hasil yang dipilih JavaScript ♪ So one of them `result` It 's single. URL. Bagian sampul akhirnya mengambil objek pertama yang valid, dan teks komik menyimpan semua benda.

## Penutup Kiri / Kanan

Menambahkan dukungan tambahan klien akan memungkinkan satu untuk kembali dengan `discoverCover`, `searchCover`, `chapterCover`
Benda `{"compose": [左图, 右图]}`. array ini tetap pada dua posisi, masing-masing menerima gambar URL,
Termasuk kemerdekaan `headers` / `transform`,.............................. 79111 / 79144...... termasuk kemerdekaan kemerdekaan kemerdekaan...... 797144.................................... relatif `null`. URL...
Parsing dengan alamat respon saat ini. Larik normal masih menggunakan semantik sampul asli dari nilai, dan daftar komik tidak berubah.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

Sintesis lokal klien adalah PNG transparan, dengan kiri ke kanan sama dengan dan sama dengan ditampilkan dalam ruang dan penuh. Ditentang ketika pemuatan tunggal-sisi gagal
Tampilkan yang lain, keduanya gagal dengan grafik menggigit asli. Koleksi dan sejarah menyimpan lengkap deskripsi sumber daya dari keduanya.
Gambar digunakan secara terpisah untuk cache yang ada; mengunduh proses yang mendukung sampul luring disimpan untuk mensintesis PNG. Protokol perlu menyertakan
Klien baru yang dicapai oleh sampul grup tidak didukung oleh versi lama.

## Proses

1. Bidang gambar mengekstrak gambar dari titik kerja saat ini, titik bab atau respon teks URL.
2. Aligns halaman respon URL yang sesuai ke ruas saat ini.
3. Terapkan `headers` untuk mengunduh byte asli menggunakan sebuah objek gambar.
4. Unduhan secara eksplisit diproses oleh * * binary * * dan tidak dikodekan untuk UTF -8 / GBK teks.
5. Enforcement `transform`: Untreated, Native Base64, Native AES atau Named JS.
6. Decoding dan menampilkan byte handler sebagai gambar.

Perintah ini penting. Bita terenkripsi adalah biner acak. Jika Anda diterjemahkan oleh GBK atau UTF -8 sebelum AES, akan ada `Bad GBK encoding 0x...` atau kerusakan data.

## Cache Hasil Proses

Respon asli perlu diunduh dan Base64, AES atau bernama JS pemrosesan dilakukan ketika sebuah gambar dengan `transform` ditampilkan untuk pertama kalinya. Bita terakhir dari sebuah gambar sukses masuk ke singgahan memori bersama dan singgahan disk foto, sehingga halaman, halaman pencarian, halaman rinci, sampul bab dan buku komik dapat digunakan lagi, tanpa mengunduh kode lagi sebagai hasil dari switching pages.

Kunci cache berisi ID aturan, aturan mengubah waktu, `loadJs` konten, dan lengkap sumber daya fotografi (URL, header, transformasi dan argumen). Perubahan ke aturan atau proses secara otomatis akan menggunakan kunci cache baru. Hasil dari pemrosesan gagal tidak akan dicairkan, dan klik pada cache terakhir akan direrequest. "Clean Picture Cache" dan "Clean All Cache" dalam aplikasi akan membersihkan cache terakhir ini secara bersamaan.

## Normal

```json
"contentItems": ".content-img@src"
```

CSS Hasil akhir dari `contentItems` adalah daftar gambar ketika Anda kembali lebih dari `src`.

Penyamaran dengan cara yang sama:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Header Permintaan Kemerdekaan Foto

* * Direkomendasikan: Structured objek * *

```javascript
.manga-img@src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  }
})
```

Rantai JS dieksekusi secara terpisah untuk masing-masing `src`, pada saat itu `result` adalah URL tunggal.

Format objek:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

* * Kompabilitas versi lama: `@headers` string suffix * *

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

Aturan baru tidak merekomendasikan perjanjian string lagi, karena objek lebih mudah untuk memvalidasi dan memperluas.

Objek yang sama dapat digunakan langsung di sampul. Sebagai contoh, mencari sampul memerlukan Refererer independen:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Decoding Base64 Asli (Disarankan)

Jika responden kembali dari alamat foto bukan foto biner tapi tidak
`data:image/...;base64,` awalan Base64 teks, gunakan asli `base64`
Mengkonversi. Ini mendekode secara langsung pada tingkat Dart, tidak dimulai QJS dan tidak melewati seluruh gambar di jembatan JS:

```javascript
$.id@js:
({
  url: `https://c2.2thewash.com/comic/${result}/cover.jpg`,
  headers: {
    "Referer": host
  },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

Teks kartun ditulis dengan cara yang sama:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: { "Referer": host },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

`base64` akan mengabaikan karakter kosong dalam teks respon dan menerima seluruh data Base64
URL. `outputMime` mungkin dihilangkan, di mana titik aplikasi akan memberikan prioritas kepada MIME dari data URL, diikuti oleh format pengenalan byte dekode foto.

Jangan tulis `decodeBase64Image` nama untuk sumber daya ini lagi. Nama JS cocok untuk algoritma byte gubahan, yang hanya Base64 decodes dengan itu akan menghasilkan serialisasi yang jelas dan biaya memori.

<a name="aes-images"></a>
## Asli AES Dekripsi (disarankan)

Standar AES - CBC / ECB tidak memerlukan CryptoJS dan `httpByte`.

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  },
  transform: {
    type: "aes",
    mode: "cbc",
    key: "mysecret789",
    iv: "mysecret789",
    keyEncoding: "utf8",
    ivEncoding: "utf8",
    padding: "pkcs7",
    outputMime: "image/webp"
  }
})
```

### Parameter AES

| Parameter | Ijinkan Nilai | Anotasi |
| --- | --- | --- |
| `type` | `aes` | akan mengisi |
| `mode` | `cbc` / `ecb` | Baku `cbc` |
| `key` | String | Untuk diisi, diterjemahkan harus 16, 24 atau 32 bytes |
| `iv` | String | CBC harus diisi dan diterjemahkan ke 16 bytes; ECB mungkin diabaikan |
| `keyEncoding` | `utf8` / `hex` / `base64` | Baku `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Ikuti standar `keyEncoding` |
| `padding` | `pkcs7` / `none` | Baku `pkcs7` |
| `outputMime` | String MIME | Disarankan untuk menulis eksplisit `image/webp`, `image/jpeg` atau `image/png` |

Catatan:

- Panjang teks harus kelipatan dari ukuran blok AES (16 bytes).
- `pkcs7` validasi dan menghapus akhir dari pedding; keep / iv error sering ditampilkan sebagai pedding tidak valid atau declassified dan bukan sebuah gambar.
- Jangan ubah string rahasia dulu, dan jangan biarkan JS mengembalikan teks.

### Seluruh JS generasi daftar gambar objek

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-r-src");
  return urls.map(url => ({
    url,
    headers: { Referer: host },
    transform: {
      type: "aes",
      mode: "cbc",
      key: "mysecret789",
      iv: "mysecret789",
      padding: "pkcs7",
      outputMime: "image/webp"
    }
  }));
})()
```

<a name="named-javascript-image-transforms"></a>
## Nama Transformasi Gambar JavaScript

Gunakan hanya ketika asli AES tidak dapat digunakan untuk mengekspresikan algoritma situs, seperti bytes, irisan versi, XOR atau beberapa tahap.

### Jelaskan fungsi nama dalam `loadJs`

```javascript
function decodeMangaImage(context) {
  const bytes = new Uint8Array(context.bytes);
  const key = context.args.xorKey;

  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = bytes[i] ^ key;
  }

  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

### 2. Nama fungsi referensi kolom gambar

```javascript
.content-img@data-src@js:
({
  url: result,
  headers: { Referer: host },
  transform: {
    type: "js",
    handler: "decodeMangaImage",
    args: { xorKey: 23 }
  }
})
```

`handler` harus valid JavaScript identifier dan sebuah fungsi harus ditemukan di `globalThis`Seluruh kode sumber JS tidak dapat ditulis ke `handler`.

Objek yang sama `transform` dapat dikembalikan oleh `discoverCover`, `searchCover` atau `chapterCover`, tanpa perlu untuk sintaks penutup lain.

### Parameter `context`

| Ruas | Isi |
| --- | --- |
| `context.url` | Gambar saat ini mutlak URL |
| `context.bytes` | Terapkan byte asli yang diunduh |
| `context.response.status` | Kode Status HTTP |
| `context.response.url` | Respon akhir URL |
| `context.response.headers` | Objek Header Balasan |
| `context.response.mimeType` | Response MIME, mungkin `null` atau tidak akurat |
| `context.args` | JSON Argumen di `transform.args` |

fungsi kembali:

- `Array<number>`, masing-masing angka harus 0.255;
- `Uint8Array`；
- Data URL, mis. `data:image/webp;base64,...`;
- `{bytes, mimeType}` atau `{data, mimeType}`.

Rekomendasi kembali `{bytes: Array.from(bytes), mimeType: "image/webp"}`.

Processor citra nama tidak perlu memanggil `httpByte`. Permintaan jaringan, header permintaan, transfer biner, gagal mencoba ulang dan cache diproses oleh aplikasi.

### Sesi dan perjanjian ketahanan.

- `handler` harus didefinisikan dalam aturan `loadJs`, tidak hanya dalam pencarian JS sementara atau penemuan.
- Konfigurasi dinamis yang diperlukan untuk memproses harus ditulis ke `transform.args`, daripada mengandalkan variabel global yang sementara ditulis pada tahap pencarian / penemuan.
- Nama gambar JS memakai sesi eksklusif foto, yang tidak mengulangi penemuan, pencarian, rincian, atau sesi resolusi teks; switch halaman tidak merilis sesi foto kerja di muka.
- Koleksi menyimpan lengkap URL, kepala dan transformasi; koleksi lama masih dapat dibaca hanya ketika URL.
- Merekrut sesi untuk memastikan bahwa hanya handler dari `loadJs` dan yang tahan lama `transform.args` tersedia, dan bahwa keadaan global sementara dari proses sebelumnya tidak dijamin.

## TTS Galat

### Ejaan string "Kedua JS" dalam `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

harus membaca `{url, transform}` objek.

### Salah paham nilai pengembalian `httpByte`

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

Ini berarti bahwa biner terenkripsi salah diterjemahkan sebagai teks. Gambar struktur `transform` Respon biner adalah wajib, jadi silakan konfirmasi:

- `contentType` adalah `0` / `manga`;
- `contentItems` sebenarnya kembali `{url, transform}` bukan hasil dari tali objek;
- Terapkan re-compiled / restarted, menggunakan kode baru yang berisi permintaan binari.

## Debug urutan rekomendasi untuk AES

1. Menyimpan file rahasia asli dikembalikan oleh server terlebih dahulu.
2. Dekripsi dengan kunci / iv / mode / padding yang sama dalam alat desktop untuk mengkonfirmasi bahwa ini dapat valid PNG/JPEG/ WebP.
3. `utf8`, `hex` atau `base64` menurut kunci / iv ekspresi nyata.
4. Periksa apakah permintaan foto membutuhkan Referer / Pengguna - Agen / Cookie.
5. Akhirnya memeriksa `outputMime`. MIME error biasanya tidak mengubah byte dekripsi, tetapi mempengaruhi decodement dan cache.

<a name="manga-image-lines"></a>
## Baris foto dan gambar

Setiap komik `contentItems` masih sesuai dengan satu halaman. Halaman yang sama dapat merekam gambar baku di atas halaman.
`line` dan menyediakan baris lain dalam `lines`. Tidak ada gambar baku yang dideklarasikan untuk `line` yang digunakan
`default`. Foto normal URL dan objek sumber daya tunggal terus berlaku.

```json
{
  "url": "https://cdn1.example.org/photos/123/01.jpg",
  "line": "cdn1",
  "headers": {"Referer": "https://example.org/"},
  "lines": [
    {"line": "cdn2", "url": "https://cdn2.example.org/photos/123/01.jpg"},
    {"line": "cdn3", "url": "https://cdn3.example.org/photos/123/01.jpg"},
    {"line": "cdn4", "url": "https://cdn4.example.org/photos/123/01.jpg"}
  ]
}
```

Sumber daya cadangan dianalisis secara terpisah oleh URL. Baku `headers` atau `transform` akan mengikuti konfigurasi yang sesuai dari peta baku.
`"headers": {}` Bersihkan kepala permintaan suksesi, `"transform": null` Bersihkan gambar warisan.
Halaman yang sama menggunakan ID baris tunggal. Sisi ponsel menyediakan "lebih" di sudut kanan atas halaman bacaan.

Jika garis tidak sesuai dengan gambar yang berbeda, maka Anda dapat mengkonfigurasi `mangaQualityLines` di bagian atas aturan:

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

Array menggunakan nilai sumber daya 's `line`, dalam urutan prioritas per halaman permintaan. Sumber daya untuk slot yang dipilih hilang atau
Ketika semua gagal, halaman kembali ke gambar baku. Hanya konfigurasi `lines` yang diperlukan untuk menyediakan cermin untuk gambar yang sama.
Download Offline memakai sumber daya baku per halaman.
