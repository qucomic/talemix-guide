# Imej dan transformasi

`discoverCover`, `searchCover`, `chapterCover` komik dan komik `contentItems` Mereka bisa kembali ke gambar normal. URL atau ke sumber daya gambar terstruktur. Sumber daya terstruktur akan ditampilkan secara terpisah oleh " Alamat foto", " Independent header gambar" dan "Byte setelah mengunduh".

## No. Banyaknya medan dan hasil yang diterapkan

| Medan Boleh Tulis | Penggunaan Hasil Hasil Hasil Hasil |
| --- | --- |
| `discoverCover` | Foto pertama yang efektif sumber daya untuk menemukan pekerjaan saat ini |
| `searchCover` | Sumber foto pertama yang sah dari pencarian karya saat ini |
| `chapterCover` | Pertama - tama, gambar sumber yang sah untuk bab saat ini |
| Comics `contentItems` | Semua sumber foto, kembali sesuai aturan. |

Semua empat bidang mendukung lima bentuk berikut:

1. Napas normal URL;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Aturan rantai (mis., `img@src@js:...` ) akan dieksekusi secara terpisah untuk setiap hasil terpilih JavaScript ) Jadi salah satunya `result` It's single . URL . Bidang sampul akhirnya mengambil objek valid pertama, dan naskah buku komik menyimpan semua objek.

## Cover Kiri/ Kanan

Penambahan tambahan dukungan klien akan memungkinkan satu untuk kembali dengan `discoverCover` , `searchCover` , `chapterCover`
`{"compose": [左图, 右图]}` objek. susunannya tetap pada dua posisi, masing-masing menerima gambar URL ,
Termasuk kemerdekaan. `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`relatif relatif. URL hingar
Diagnosis dengan alamat respon saat ini. array normal masih menggunakan sampul asli semantik nilai, dan daftar komik tidak berubah.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

sintesis lokal Klien vocal adalah transparan PNG , dengan kiri-ke-kanan sama dengan dan sama dengan ditunjukkan dalam ruang dan penuh. Dipusatkan ketika pemuatan sisi tunggal gagal
Tunjukkan satu lagi, keduanya gagal dengan bagan biting asli. koleksi dan sejarah menyimpan deskripsi sumber daya lengkap dari keduanya.
Images digunakan secara terpisah untuk cache yang ada; download proses yang mendukung penutup offline disimpan ke sintesis PNG . Protokol perlu menyertakan
Sebuah klien baru yang dicapai oleh sampul grup tidak didukung oleh versi lama.

## Proses-proses processes

1. Bidang gambar ekstrak gambar dari node kerja saat ini, node bab atau respon teks URL .
2. Diagnosiskan halaman sambutan URL yang berhubungan dengan bidang saat ini.
3. Terapkan `headers` untuk mengunduh bait asli menggunakan objek gambar.
4. Unduhan-unduhan ungkur diproses secara eksplisit oleh **binary** dan tidak diberi kode untuk teks UTF -8/ GBK.
5. Ajudan Ajudan `transform` : Tidak Diperlakukan, Dasar64 Asli, Penduduk Asli AES atau Bernama JS.
6. Mendecoding dan menampilkan byte handler sebagai gambar.

Urutan ini penting. byte terenkripsi adalah biner acak. Jika anda didekode oleh GBK atau UTF -8 sebelum AES , akan ada `Bad GBK encoding 0x...` atau kerusakan data.

## Cache Hasil Process Process

Respons asli perlu diunduh dan Base64, AES atau diberi nama pengolahan JS dilakukan ketika gambar dengan `transform` ditampilkan untuk pertama kalinya.Bita akhir dari gambar sukses masuk ke dalam cache memori bersama dan cache disk foto, sehingga halaman, halaman pencarian, halaman terperinci, sampul bab dan halaman pembacaan buku komik dapat digunakan lagi, tanpa mengunduh kode lagi sebagai hasil dari switching page.

Kunci cache berisi ID aturan, waktu perubahan aturan, `loadJs` konten, dan sumber daya fotografi lengkap ( URL , header, transform dan args ). Perubahan pada aturan atau proses akan secara otomatis menggunakan kunci cache baru. Hasil dari pemrosesan yang gagal tidak akan dicache, dan klik pada retry akan diajukan kembali. Cache Gambar  " Clean" dan "Clean All Cache" dalam aplikasi akan membersihkan gambar akhir ini secara bersamaan.

## ♪ Normal ♪

```json
"contentItems": ".content-img@src"
```

CSS Hasil akhir dari `contentItems` Aku punya daftar foto saat kau kembali lebih dari `src`.

Penutup adalah dengan cara yang sama:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Pengepala Permintaan Kemerdekaan Foto

** Disarankan: Objek struktur**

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

Rantaian Odin JS dieksekusi secara terpisah untuk masing-masing `src`, pada saat itu `result` Tidak ada satupun. URL.

Format Objek:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** Versi lama keserasian: `@headers` Akhiran string**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

Hukum baru tidak menyarankan perjanjian string lagi, karena objek lebih mudah untuk memvalidasi dan memperluas.

Objek yang sama dapat digunakan secara langsung pada sampul. Sebagai contoh, pencarian sampul membutuhkan sebuah Referer independen:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Pengodean Dasar64 Penduduk Asli (Recommended)

Jika responden kembali dari alamat foto bukan biner foto tapi tidak
Teks Base64 awalan `data:image/...;base64,`, gunakan yang asli `base64`
Konversi. ia langsung terurai di tingkat Dart, tidak mulai QJS dan tidak melewati seluruh gambar di jembatan JS:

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

79 `base64` akan mengabaikan karakter kosong dalam teks respon dan menerima data Base64 penuh
URL. `outputMime` Mungkin diabaikan, pada saat mana aplikasi akan memberikan prioritas ke MIME Nama dari data URL, diikuti dengan format pengenalan byte foto terdekode.

Jangan tulis `decodeBase64Image` nama untuk sumber ini lagi. Nama JS cocok untuk algoritma byte gubahan, yang hanya Base64 decodes dengan itu akan menghasilkan serialisasi yang jelas dan biaya memori.

<a name="aes-images"></a>
## Coklat asli AES (disarankan)

Standar AES - CBC / ECB Tidak diperlukan untuk tidak memerlukan CryptoJS Dan `httpByte`Kembali:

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

| Parameter fecth= yang tidak diketahui mengabaikan | Nilai Nilai-Nilai | Anotasi |
| --- | --- | --- |
| `type` | `aes` | Kebuluran akan penuh |
| `mode` | `cbc` / `ecb` | Default `cbc` |
| `key` | ♪ ♪ ♪ String | Untuk diisi, didekode harus 16, 24 atau 32 bytes |
| `iv` | ♪ ♪ ♪ String | CBC harus diisi dan didekode ke 16 bytes; ECB Mungkin akan diabaikan |
| `keyEncoding` | `utf8` / `hex` / `base64` | Default `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Default diboikot pada `keyEncoding` |
| `padding` | `pkcs7` / `none` | Default `pkcs7` |
| `outputMime` | Rentetan MIME | Disarankan untuk penulisan eksplisit `image/webp` , `image/jpeg` atau `image/png` |

Catatan:

- Panjang teks harus berupa kelipatan ukuran blok AES (16 byte).
- Maze `pkcs7` mengesahkan dan menghapus akhir pemadatan; menjaga/iv error sering kali ditunjukkan sebagai peding adalah tidak valid atau terdeklasifikasi dan bukan gambar.
- Jangan ubah benang rahasia terlebih dahulu, dan jangan biarkan JS kembali teks.

### Daftar seluruh generasi JS Daftar gambar objek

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
## Penjelmaan Imej JavaScript

Use hanya ketika native AES tidak dapat digunakan untuk mengekspresikan algoritme situs, seperti bita, irisan versi, XOR atau tahap ganda.

### 1. Definisikan fungsi nama dalam `loadJs`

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

### 2. Nama fungsi referensi lapangan gambar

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

298-`handler` harus pengenalpastian JavaScript yang sah dan sebuah fungsi harus ditemukan pada `globalThis` . Seluruh kode sumber JS tidak dapat ditulis ke `handler` .

Objek `transform` yang sama dapat dikembalikan oleh `discoverCover` , `searchCover` atau `chapterCover` , tanpa perlu sintaks penutup lain.

### Parameter `context`

| Medan Boleh Tulis | Kandungan |
| --- | --- |
| `context.url` | Gambaran saat ini adalah mutlak URL |
| `context.bytes` | Terapkan fileload original bytes |
| `context.response.status` | HTTP Kode status zodiak |
| `context.response.url` | Tanggapan akhir yang sahih URL |
| `context.response.headers` | Objek Head Header Pengirim |
| `context.response.mimeType` | Sambutan AYAH MIME , mungkin `null` atau tidak akurat |
| `context.args` | JSON Argumen dalam `transform.args` |

Fungsi fungsi fungsi fungsi:

- `Array<number>`, setiap nomor harus 0,255;
- `Uint8Array`；
- Data URL, mis. `data:image/webp;base64,...` ;
- `{bytes, mimeType}` OR atau ORANG `{data, mimeType}`.

** Sarankan mengembalikan `{bytes: Array.from(bytes), mimeType: "image/webp"}`**

Pemroses gambar nama tanpa nama tidak perlu memanggil `httpByte` . Permintaan jaringan, header permintaan, transfer biner, gagal mencoba ulang dan cache diproses oleh aplikasi.

### Sesi dan perjanjian keawetan

- 238 `handler` harus didefinisikan dalam aturan `loadJs` , tidak hanya dalam pencarian atau penemuan JS sementara.
- Konfigurasi dinamis yang diperlukan untuk pemrosesan harus ditulis ke `transform.args` , daripada mengandalkan variabel global yang sementara ditulis pada tahap pencarian/penemuan.
- Nama Gambar JS menggunakan sesi eksklusif foto, yang tidak mengulangi penemuan, pencarian, rincian atau sesi resolusi teks; saklar halaman tidak merilis sesi foto kerja di muka.
- Koleksi koleksi disimpan lengkap URL, kepala dan jelmaan; koleksi lama masih dapat dibaca hanya ketika URL .
- Ia menciptakan ulang sesi untuk memastikan bahwa hanya pemegang `loadJs` dan tahan lama `transform.args` yang tersedia, dan bahwa keadaan global sementara proses sebelumnya tidak dijamin.

## Kesalahan crossword Error

### Ejaan  " Second JS" string in `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

Obyek-obyek itu harus dibaca `{url, transform}`.

### Salah Paham Nilai Pengembalian `httpByte`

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

Ini berarti bahwa biner terenkripsi salah didekode sebagai teks. gambar terstruktur `transform` Respon biner adalah wajib, jadi tolong konfirmasi:

- `contentType` Ini adalah... `0` / `manga`;
- `contentItems` Sebenarnya, 0. 5 mengembalikan `{url, transform}` Sebaliknya dari hasil dari stringing dari objek;
- Terapkan re-kompiled/restarted, menggunakan kode baru yang berisi permintaan binari.

## Mengeluarkan perintah rekomendasi untuk AES

1. Simpan berkas rahasia asli yang dikembalikan oleh server terlebih dahulu.
2. Menghapuskan enkripsi dengan kunci/ iv/mode/padding yang sama dalam alat desktop untuk mengkonfirmasi bahwa dapat valid PNG / JPEG / WebP.
3. `utf8`, `hex` OR atau ORANG `base64` Menurut ungkapan kunci/iv nyata.
4. Periksa jika permintaan foto memerlukan Referer/User-Agent/Cookie.
5. Akhirnya cek `outputMime` . MIME error tidak biasanya mengubah byte penyahsulitan, tetapi mempengaruhi decodement dan cache.

<a name="manga-image-lines"></a>
## Gambar dan garis gambar berfoto Komik

Setiap komik `contentItems` masih sesuai dengan satu halaman.Hal halaman yang sama dapat merekam gambar baku di atas halaman.
`line` dan menyediakan baris lain dalam `lines`Tidak ada gambar baku yang dinyatakan untuk `line` digunakan
`default`Gambar normal URL Objek sumber daya tunggal terus berlaku.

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

Sumber daya cadangan yang dianalisis secara terpisah sebesar URL . Baku `headers` atau `transform` akan mengikuti konfigurasi yang sesuai dari peta baku.
`"headers": {}` Jelas kepala dari permintaan berturut-turut, `"transform": null` Bersihkan gambar warisan.
Halaman yang sama menggunakan ID baris tunggal. Sisi mobile menyediakan "more" di sudut kanan atas halaman bacaan.

Jika garis tidak sesuai dengan gambar yang berbeda, maka Anda dapat mengkonfigurasi `mangaQualityLines` pada bagian atas aturan:

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

Array waidon menggunakan nilai `line` sumber, dalam urutan prioritas per halaman permintaan. Sumber untuk slot yang dipilih hilang atau
Saat semua gagal, halaman kembali ke gambar default. Hanya konfigurasi `lines` yang diperlukan untuk memberikan cermin untuk gambar yang sama.
unduhan offline menggunakan sumber daya baku per halaman.
