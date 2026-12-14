# Penyelesaian masalah

Kesalahan aturan harus diperiksa pada tahap implementasi, daripada berulang kali dipilih kembali ketika \"gagal untuk memuat\" diamati. Rantai data biasanya:

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## Tes ke lima pertama.

1. `host` ♪ murni murni ♪ URLBukan link Markdown.
2. Permintaan alamat akhirnya mencapai halaman yang diharapkan dan diarahkan kembali ke login, autentifikasi atau 404 halaman.
3. 238 `*List` Apakah atau tidak untuk mencari nodal.
4. Di dalam node tunggal, `*Name` dan `*Result` tidak kosong. Mesin akan membuang nama atau item dari URL yang kosong.
5. Apakah famili URL harus relatif terhadap halaman saat ini, daripada string sederhana dieja `host` .

## Klasifikasi klasifikasi Klasifikasi klasifikasi WES atau `${theme.name}`

Alasannya biasanya `discoverUrl` untuk tidak masuk ke dalam penegakan JS terlebih dahulu, atau aturan tidak benar-benar dimulai dengan `@js:`.

Inspeksi:

- Apakah hanya ada celah sebelum `@js:` ;
- Apakah itu salah ditulis sebagai `@js` / `@JS ` / full-angle imprint;
- → JS akhirnya mengembalikan `频道::分类::URL` string atau daftar;
- Apakah tidak didefinisikan `theme` digunakan secara salah dalam sebuah string.

Urutan klasifikasi saat ini adalah: `@@DiscoverRule:` → pada awal `@js:` → warisan `::` .

## `FormatException: Unexpected character ... (async() => {`

Ini berarti bahwa JavaScript kode sumber dikirim ke JSON pemecah alih-alih JS waktu berjalan.

Penyebab umum:

- Fields tidak mendukung JS tetapi hanya merilis kode sumber JS;
- Harus ditulis pada tahun `@js:` tanpa prefiks.
- Penelepon lagi stringes/menyelesaikan objek ke mana JS kembali.

## `Converting object to an encodable object failed: Instance of 'Element'`

Artinya HTML , `Element` objek dikirim langsung ke batas JSON . Menyeberangi batas JS harus melewati senar, susunan atau JSON objek tanpa objek Dart/ HTML DOM.

Penggunaan prioritas:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

OR atau sebelum JS `@text` / `@html` / `@outerHtml` / `@href` Dia mengubah sebuah node menjadi string.

## `ReferenceError: 'xxx' is not defined`

Cek domain JS pertama:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Alih deklarasi variabel diluar dari `if`Jika sebuah fungsi tidak ada, periksa bahwa `loadJs` İspan berhasil diinisialisasi dan bahwa nama fungsi konsisten.

## `TypeError: not a function`

Penyebab umum:

- Lupakan `await css(...)` , panggilan janji `.join()` / `.map()` ;
- Tidak diketahui `loadJs` fungsi;
- Diadon mempertimbangkan susunan yang dikembalikan oleh `httpByte` sebagai objek dari `{bytes}` ;
- 79 `result` dari rantai JS adalah string tunggal, untuk yang hanya berbasis array fungsi bisnis disebut.

## `SyntaxError: unexpected token '<'`

Umum:

```javascript
JSON.parse(result)
```

Namun, `result` Sebenarnya halaman/masuk yang salah di awal `<!DOCTYPE html>`Permintaan pemeriksaan . URL, HTTP, Cookie, Referer, User-Agent dan `fetchMode`.

## HTTP Ada di alamatnya. `%40js%3A...`.

Ini berarti bahwa seluruh paragraf `@js:` digunakan sebagai senar URL dan diberi kode URL.

Inspeksi:

- JS ditulis dalam bidang alamat (misalnya) `contentNextUrl` ) alih-alih bidang atribut normal;
- Apakah itu benar-benar dimulai dengan `@js:`;
- Apakah Anda ingin menggunakan versi mesin aturan baru yang sudah mendukung alamat JS.

## Daftar tersebut tidak cocok, tetapi versi lama tidak.

Misalnya:

```text
.newbook_list&&.articlegeneral
```

dukungan saat ini untuk `&&` digabungkan. jika tidak ada hasil:

1. Veadon Periksa apakah respon saat ini benar-benar mengandung kedua node ini.
2. Periksa apakah Anda mendapatkan halaman desktop dan aturannya adalah pemilih versi mobile, atau sebaliknya.
3. Periksa User-Agent, Cookie dan final URL.
4. Secara terpisah diuji `.newbook_list` dan `.articlegeneral`.

## Ada node daftar, tetapi halaman masih mengatakan tidak ada konten

Daftar karya-karya membutuhkan `name` dan `result` untuk efektif pada waktu yang sama; pasal ini membutuhkan `chapterName` , dan `chapterResult` atau `chapterPayload` memiliki setidaknya satu validitas.

Tes tunggal:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

Daftarnya sama.

## `chapterUrl` Tidak ada bab yang tersisa.

`chapterUrl` Jika Anda meninggalkan ruang, biasanya Anda akan mewarisi rincian pekerjaan Anda.

- `searchResult` / `discoverResult` Nama palsu tidak menunjuk ke tabel halaman isi;
- `chapterList` Hanya struktur halaman yang salah;
- Pasal API atau URL lainnya pada waktu itu `chapterUrl` diperlukan;
- Halaman dibutuhkan WebView rendering atau sesi login.

## Halaman direktori selalu dimuat

Direktori akan terus berlanjut selama `chapterNextUrl` mengembalikan yang baru belum dikunjungi URL . Jika sebuah template `$page` murni digunakan, server mengembalikan halaman duplikat untuk bilangan super-besar, URL telah berbeda dan mesin tidak dapat dinilai lebih dari URL .

Cadangkan link nyata dari halaman ke halaman berikut:

```json
"chapterNextUrl": ".next@href"
```

Halaman terakhir tidak berhenti secara alami di `.next`.

## `paginationCycle`

Metode ini + URL + tubuh persis sama dengan halaman yang diminta. Periksa apakah `$page` sebenarnya terlibat dalam URL / perhitungan badan, atau apakah pemilih halaman berikutnya salah mengenai tautan halaman saat ini.

## Permintaan permintaan waktu habis, halaman rincian kembali lebih sukses

Kehabisan waktu adalah permintaan yang gagal, bukan kesalahan gramatikal berbasis aturan. Mengklik di seluruh halaman dan rincian harus menggunakan sesi aturan yang sama dan dapat dicoba lagi penyedia isi bab.

Pengarang peraturan harus tetap memeriksa:

- (b) Apakah situs tersebut terbatas dalam kecepatan;
- Apakah Referer/Cookie/User-Agent dipertahankan dalam permintaan cross-chapter;
- Tak ada siklus menunggu atau tak terbatas selama lebih dari lima detik.

## Spektrum Cina

Diskrepansi terjadi selama response decodering fase, tidak terkait dengan CSS / XPath .

Pemrosesan pesanan:

1. Periksa karakter HTTP `Content-Type`.
2. Periksa pula HTML `<meta charset="gbk">` atau XML Encoding.
3. Secara eksplisit tulis `responseEncoding: "gbk"` dalam permintaan terstruktur.
4. Jika kata pencarian juga GBK, tulis `requestEncoding: "gbk"`.

Jangan hanya menulis legasi `encoding: "gbk"` tetapi anggap bahwa tanggapan harus didekode oleh GBK ; itu adalah alias kode permintaan.

## Muatan Pertunjukan Gambar Sipil Gagal

Tiga tingkat pemeriksaan:

1. Fekstrak URL: `contentItems` Kembali dengan benar URL atau `{url,...}`.
2. Permintaan foto: Apakah Referer, User-Agent, Cookie, HTTP diperlukan atau tidak.
3. Pemrosesan/ Decoding: Apakah byte normal benar-benar gambar; Apakah AES kunci/ iv/ Mode/ padding benar; Apakah nama JS mengembalikan byte yang valid dan MIME .

### `Bad GBK encoding 0x...`

Ini bukan kesalahan gramatikal dari AES , tetapi teks rahasia masuk ke dalam teks decode sebelum dekripsi. Setelah menggunakan terstruktur `{url, transform}` , pemecah gambar meminta respon biner. Lihat pemeriksaan penuh. [Permintaan gambar dan perubahan](06-images-and-transforms.md)。

### AES tidak dapat ditampilkan setelah

- Kunci UTF -8 teks atau hex/base64?
- Kunci dikode 16/24/32 bytes?
- CBC AVE adalah 16 byte?
- Stasiun PKCS7 atau tidak?
- Apakah teks rahasia mengandung kepala/prefiks tersendiri yang perlu dihapus? Jika perlu ditangani sebelum definisi didefinisikan, seharusnya dinamakan JS.

## ** WebView Tidak didukung POST / badan

Ini adalah batasan yang jelas, bukan masalah jaringan. `fetchMode: webview` hanya mendukung GET navigasi. Jika pencarian harus POST , itu membutuhkan:

- Merebut seluruh aturan dengan `fetchMode: http` dan memenuhi situs melalui HTTP Cookie/request header; atau
- Situs Use GET untuk mencari akses.

Jangan gunakan `@webview:` untuk mencoba menukar alamat tunggal, awalan tidak didukung.

## Bagaimana cara menilai apakah itu aturan atau stasiun?

- ISBN URL yang sama tidak dapat diakses di bawah User-Agent/Cookie saat ini: alamat situs web/network/certification pertama.
- Permintaan itu berhasil dan tanggapan itu menjadi sasaran, tetapi `*List` kosong: pemilihan adalah pertanyaan.
- `*List` Muak mempunyai unsur, tetapi semua barang telah dibuang: `*Name` OR atau ORANG `*Result`.
- Seluruh bagian dari alamat adalah JS atau `%40js` : fasa penilaian alamat bermasalah.
- Jalur saham JS stock points to `analyzer.js` : Lihat nomor baris JS, field, Promise and return type.
- Gambar URL dapat diakses tetapi gambar yang didekode gagal: periksa apakah dienkripsi, HTML gagal-aman respon rantai atau MIME error.
