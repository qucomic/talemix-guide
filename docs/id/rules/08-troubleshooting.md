# Pemecahan masalah

Galat dari aturan mesti diperiksa pada tahap implementasi, daripada dipilih berulang kali ketika memungkinkan kegagalan memuat Singapura diamati. Sebuah rantai data biasanya:

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## Lima tes dulu.

1. `host` murni URL, bukan link Markdown.
2. Permintaan alamat pada akhirnya mencapai halaman yang diharapkan dan diarahkan ke log masuk, otentikasi atau 404 halaman.
3. `*List` Apakah atau tidak menemukan node.
4. Dalam satu titik, `*Name` dan `*Result` tidak kosong. Mesin akan mengabaikan nama atau item dari URL yang kosong.
5. Apakah relatif URL harus relatif terhadap halaman saat ini, daripada string sederhana dieja `host`.

## Klasifikasi yang ditemukan menampilkan kode sumber JS atau `${theme.name}`

Alasannya adalah biasanya `discoverUrl` tidak masuk penegakan JS pertama, atau aturan tidak benar-benar dimulai dengan `@js:`.

Inspeksi:

- Apakah hanya ada celah sebelum `@js:`;
- Apakah itu salah ditulis sebagai `@js` / `@JS ` / full-angle imprint;
- JS akhirnya mengembalikan string atau daftar `频道::分类::URL`;
- Apakah tidak terdefinisi `theme` sedang digunakan salah dalam string.

Urutan klasifikasi saat ini adalah: `@@DiscoverRule:` (`@js:`) pada awal mula warisan `::`.

## `FormatException: Unexpected character ... (async() => {`

Ini berarti bahwa kode sumber JavaScript dikirim ke server JSON bukannya JS waktu berjalan.

Penyebab umum:

- Fields tidak mendukung JS tapi hanya merilis kode sumber JS;
- Ini harus ditulis dalam `@js:` tanpa awalan.
- Penelepon lagi tali-tali / menyelesaikan objek tempat JS kembali.

## `Converting object to an encodable object failed: Instance of 'Element'`

Berarti bahwa HTML, `Element` objek dikirim langsung ke batas JSON melintasi batas JS harus melewati string, array atau JSON objek tanpa Dart / HTML DOM objek.

Penggunaan prioritas:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

atau sebelum JS `@text` / `@html` / `@outerHtml` / `@href` Ternyata node ke dalam string.

## `ReferenceError: 'xxx' is not defined`

Periksa domain JS pertama:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Pindahkan deklarasi variabel diluar dari `if`. Jika sebuah fungsi tidak ada, periksa bahwa `loadJs` berhasil diinisialisasi dan bahwa nama fungsi konsisten.

## `TypeError: not a function`

Penyebab umum:

- Lupakan `await css(...)`, hubungi Promise `.join()` / `.map()`;
- Sebut fungsi `loadJs` yang tidak terdefinisi;
- Pertimbangkan array kembali oleh `httpByte` sebagai objek dari `{bytes}`;
- `result` dari rantai JS adalah sebuah string tunggal, yang hanya berdasarkan array-fungsi bisnis disebut.

## `SyntaxError: unexpected token '<'`

Umumnya:

```javascript
JSON.parse(result)
```

Namun, `result` sebenarnya adalah halaman halaman / entri yang salah pada awal `<!DOCTYPE html>`. Memeriksa permintaan URL, HTTP, Cookie, Referer, Agen Pengguna, dan `fetchMode`.

## HTTP 404 itu ada di alamat `%40js%3A...`.

Ini berarti bahwa seluruh paragraf `@js:` digunakan sebagai string URL dan dikodekan URL.

Inspeksi:

- JS ditulis dalam daerah alamat (misalnya) `contentNextUrl`) daripada daerah atribut normal;
- Apakah itu benar-benar dimulai dengan `@js:`;
- Apakah menggunakan versi mesin aturan baru yang telah mendukung alamat JS.

## Daftar tidak cocok, tapi versi lama tidak.

Sebagai contoh:

```text
.newbook_list&&.articlegeneral
```

Dukungan saat ini untuk `&&` dikombinasikan. Jika tidak ada hasil:

1. Memeriksa apakah respon saat ini benar-benar berisi kedua node ini.
2. Periksa apakah Anda mendapat halaman desktop dan aturannya adalah pemilih versi mobile, atau sebaliknya.
3. Periksa User- Agen, Cookie dan akhir URL.
4. Diuji terpisah `.newbook_list` dan `.articlegeneral`.

## Ada node daftar, tetapi halaman masih mengatakan tidak ada isi

Daftar karya membutuhkan `name` dan `result` untuk efektif pada saat yang sama; bab ini memerlukan `chapterName`, dan `chapterResult` atau `chapterPayload` setidaknya memiliki satu validitas.

Tes tunggal:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

Daftarnya sama.

## `chapterUrl` Tidak ada bab yang tersisa.

`chapterUrl` Jika Anda meninggalkan ruang, Anda biasanya akan mewarisi rincian pekerjaan Anda.

- `searchResult` / `discoverResult` tidak menunjuk ke tabel halaman isi;
- `chapterList` adalah struktur halaman yang salah;
- Bab API atau lainnya URL di mana waktu `chapterUrl` diperlukan;
- Halaman membutuhkan rendering WebView atau sesi log masuk.

## Halaman direktori selalu dimuat

Direktori akan terus berlangsung selama `chapterNextUrl` mengembalikan URL baru yang belum dikunjungi. Jika template murni `$page` digunakan, server mengembalikan halaman duplikat untuk nomor-besar, URL telah berbeda dan mesin tidak dapat dinilai akan berakhir dengan URL.

Menyarankan link nyata dari halaman ke halaman berikutnya:

```json
"chapterNextUrl": ".next@href"
```

Halaman terakhir tidak berhenti secara alami di `.next`.

## `paginationCycle`

Metode + URL + tubuh persis sama dengan halaman yang diminta. Cek apakah `$page` sebenarnya terlibat dalam perhitungan URL / tubuh, atau apakah pemilih halaman berikutnya salah tentang tautan halaman saat ini.

## Permintaan timeout, halaman detail kembali lebih sukses

Tenggat waktu adalah permintaan yang gagal, bukan suatu kesalahan tata bahasa yang berbasis. Mengklik seluruh halaman dan rincian harus menggunakan sesi aturan yang sama dan memberikan isi bab yang dapat diulang.

Penulis aturan masih harus memeriksa:

- (b) Apakah situs dibatasi dengan kecepatan;
- Apakah Referer / Cookie / Pengguna-Agen ditahan dalam permintaan lintas-bab;
- JS tidak memiliki menunggu atau siklus tak terbatas selama lebih dari lima detik.

## Spectrum Cina

Perbedaan terjadi selama tahap decodering respon, tidak berhubungan dengan CSS / XPath.

Order of prosesing:

1. Periksa HTTP `Content-Type` charset.
2. Periksa HTML `<meta charset="gbk">` atau XML Encoding.
3. Secara eksplisit menulis `responseEncoding: "gbk"` dalam permintaan terstruktur.
4. Jika kata pencarian juga GBK, tulis `requestEncoding: "gbk"`.

Jangan hanya menulis warisan `encoding: "gbk"` tetapi asumsikan bahwa respon harus diterjemahkan oleh GBK; ini adalah kode permintaan alias.

## Muatan Tampilkan Gambar Gagal

Tiga tingkat inspeksi:

1. Jalur URL: `contentItems` Kembali dengan benar URL atau `{url,...}`.
2. Permintaan foto: Apakah Referer, Agen Pengguna, Cookie, HTTP diperlukan atau tidak.
3. Pemrosesan / Decoding: Apakah byte normal benar-benar adalah gambar; Apakah kunci AES / iv / Mode / padding benar; Apakah nama JS kembali valid bytes dan MIME.

### `Bad GBK encoding 0x...`

Ini bukan kesalahan tata bahasa dari AES, tetapi teks rahasia memasuki dekripsi teks sebelum dekripsi. Setelah menggunakan struktur `{url, transform}`, pemecah gambar meminta respon biner. Lihat pemeriksaan penuh. [Permintaan gambar dan perubahan](06-images-and-transforms.md)。

### AES tidak dapat ditampilkan setelah

- Kunci UTF -8 teks atau hex / base64?
- Kunci diterjemahkan 16 / 24 / 32 bytes?
- CBC IV adalah 16 bytes?
- Stasiun PKCS7 atau tidak sama sekali?
- Apakah teks rahasia berisi head / prefix ubahan yang perlu dihapus? Jika perlu ditangani sebelum definisi didefinisikan, itu harus diberi nama JS.

## WebView Tidak didukung POST / tubuh

Ini adalah batasan yang jelas, bukan masalah jaringan. `fetchMode: webview` hanya mendukung navigasi GET. Jika pencarian harus POST, perlu:

- Gantikan seluruh aturan dengan `fetchMode: http` dan temui situs melalui header permintaan Cookie HTTP; atau
- Gunakan situs GET untuk mencari akses.

Jangan gunakan `@webview:` untuk mencoba untuk menukar satu alamat, prefiks tidak didukung.

## Bagaimana untuk menilai apakah itu aturan atau stasiun?

- URL yang sama tidak dapat diakses di bawah Agen / Cookie saat ini: alamat situs / jaringan / sertifikasi pertama.
- Permintaan ini berhasil dan respons itu ditargetkan, namun `*List` kosong: pemilihan adalah pertanyaan.
- `*List` memiliki elemen, tetapi semua item telah dibuang: `*Name` atau `*Result`.
- Seluruh bagian dari alamat adalah JS atau `%40js`: fase penilaian alamat bermasalah.
- JS stock track menunjuk ke `analyzer.js`: Lihat nomor baris JS, field, Promise dan tipe kembali.
- Gambar URL dapat diakses tapi gambar gagal diterjemahkan: periksa apakah dienkripsi, HTML gagal rantai respon atau MIME error.
