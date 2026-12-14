# Rujukan medan peraturan

Halaman ini mencantumkan medan model `Rule` saat ini melalui fase implementasi. String kosong biasanya menunjukkan bahwa kapabilitas tidak diaktifkan atau bahwa nilai baku hulu tidak digunakan.

## Bidang dasar

| Medan Boleh Tulis | Jenis | Peranan |
| --- | --- | --- |
| `id` | ♪ ♪ ♪ String | Satu-satunya pengenalpasti peraturan harus diisi. aturan yang ada mungkin ditindih oleh impor ID yang sama. |
| `name` | ♪ ♪ ♪ String | Aturan menunjukkan nama, yang harus diisi. |
| `author` | ♪ ♪ ♪ String | Penulis aturan. |
| `host` | ♪ ♪ ♪ String | Alamat akar situs juga merupakan salah satu basis untuk relatif URL . Disarankan untuk diselesaikan oleh `https://...` . |
| `backupHosts` | array sumber cermin yang sama, dengan maksimum 8. Support co-detection, cache, gagal recheck dan perbaikan manual; tidak ada sharing otomatis dari mode login. [Nama Domain Cadangan Air AirName](10-backup-hosts.md)。 |
| `icon` | ♪ ♪ ♪ String | icon aturan ollow URL , yang dapat menjadi alamat relatif. |
| `group` | ♪ ♪ ♪ String | Aturan pengelompokan. |
| `contentType` | Airint/string | Jenis kandungan ditunjukkan pada tabel di bawah ini. |
| `enabled` | ♪ ♪ Bool ♪ | Apakah aturan diaktifkan, baku `true`. |
| `createTime` | ♪ Int ♪ | \"Tulis Data metadata Waktu\". |
| `modifiedTime` | ♪ Int ♪ | Dia mengubah data meta waktu. |
| `sort` | ♪ Int ♪ | Urutan baku untuk impor pertama mengikuti semantik lama: semakin besar nilainya, semakin tinggi urutan selanjutnya disesuaikan oleh pengguna di bagian atas halaman manajemen aturan atau dengan seret. Ulangi pembaruan impor dan langganan tidak menimpa susunan lokal. |
| `viewStyle` | ♪ Int ♪ | Gaya tampilan baku untuk impor pertama. Setelah pengguna menyesuaikan aplikasi, impor berulang dan pembaruan langganan jangan menimpa pemilihan lokal. |
| `postScript` | ♪ ♪ ♪ String | metadata Remarks/compatible/compatible; tidak saat ini dilaksanakan sebagai back-script untuk proses resolusi master. |
| `subscriptionId` | ♪ ♪ ♪ String | Nilai korelasi internal dari langganan yang mana aturan yang dimiliki. |
| `editProtection` | Subjek | Peraturan ini mengedit informasi yang dilindungi, yang dihasilkan oleh aplikasi dan tidak direkomendasikan untuk penulisan tulisan tangan. |
| `itemOpenMode` | ♪ ♪ ♪ String | Andieldo `detail` (default) memasukkan rincian; `directContent` membuka pembaca atau pemain langsung dari pencarian atau penemuan dan melewatkan direktori. |

### `contentType`

| Nomor Ule | ♪ ♪ ♪ String | Kandungan |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Anime Comic Pictures |
| `1` | `novel` / `文字` | Novel. |
| `2` | `video` / `视频` | Video |
| `3` | `audio` / `音频` | AudioAudio |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | Konten campuran |

## Permintaan global untuk melawan JavaScript

| Medan Boleh Tulis | Peranan |
| --- | --- |
| `userAgent` | Ini peraturan. HTTP Permintaan Pengguna-Agen. Anda dapat mengisi string UA normal; anda juga dapat mengisi JSON string objek ifrica ketika anda kompatibel dengan aturan lama sebagai header permintaan global untuk semua permintaan untuk aturan, yang ditutupi dengan nama yang sama dari objek yang diminta `headers`. |
| `cookies` | Hanya kompatibel dengan aturan lama; Cookie aktual menyimpan dalam manajemen log masuk klien dan halaman penyuntingan normal dan aturan berbagi tidak lagi digunakan. |
| `auth` | Konfigurasi otentikasi terselaraskan; alamat log masuk web dikonfigurasikan di portal `webview` pada `entries` . Lihat lebih banyak untuk rincian. [Konfigurasi Otentikasi Arebel](09-authentication.md)。 |
| `loginUrl` | lapangan lama, hanya kompatibel impor; secara otomatis ditugaskan untuk `auth.entries` dan aturan baru tidak lagi dihasilkan. |
| `fetchMode` | `http` OR atau ORANG `webview`. `webview` Wanny menggunakan sesi browser untuk memperoleh penerapan HTMLYang mempertahankan autentikasi/Cookie. |
| `useCryptoJS` | Ya. `true` Waktu preloading isi CryptoJS . lapangan executable umum muncul `CryptoJS` Itu selalu otomatis, tapi aturan baru tergantung padanya. CryptoJS Ini harus jelas didefinisikan sebagai `true` 。 |
| `loadJs` | A JS yang dilaksanakan sekali ketika sesi aturan diprakarsai untuk mendefinisikan fungsi dan konstanta publik. |

`fetchMode: webview` %s saat ini hanya tinggal %s GET Navigasi navigasi didukung, dan POST/ PUT Body tidak didukung. [WebView Mode](02-address-and-request.md#webview-mode)。

## Medan Pencarian

| Medan Boleh Tulis | Peranan |
| --- | --- |
| `enableSearch` | Apakah untuk mengaktifkan pencarian, baku `true`. |
| `searchUrl` | Pencarian untuk aturan alamat di halaman pertama, umum `keyword` dan `page`. |
| `searchNextUrl` | Cari di halaman berikutnya, bisa berupa pemilih link di halaman atau templat alamat. |
| `searchList` | Ambil daftar node kerja dari respon pencarian. |
| `searchName` | Nama pekerjaan, perlu. |
| `searchResult` | Alamat halaman karya, yang juga dapat berupa alamat bab atau tautan media dalam mode langsung, diperlukan. |
| `searchTags` | Daftar tab. |
| `searchCover` | Kau bisa kembali normal URL , `URL + headers` objek, asli AES , atau sumber gambar JS . |
| `searchAuthor` | Penulis. |
| `searchStatus` | Ketatanegaraan serialasi/terminasi dll. |
| `searchChapter` | Nama bab yang paling baru. |
| `searchDescription` | Introduction. |

## Ruas yang Ditemukan

Aturan untuk mengambil nilai untuk `discover*` konsisten dengan nama yang sama `search*` bidang.

| Medan Boleh Tulis | Peranan |
| --- | --- |
| `enableDiscover` | Apakah mengaktifkan ditemukan, default `true`. |
| `discoverUrl` | Klasifikasi dan aturan alamat yang ditemukan untuk mendukung pemilihan kelompok warisan `::`, `@js:`, `@@DiscoverRule:` Dan kelompok pilihan `@@DiscoverRule:` + `groups`. |
| `recommendUrl` | Pilih permainan singkat untuk merekomendasikan permintaan pertama dan menerima URL , objek permintaan atau JS. Prioritas diberikan untuk entri kelas baku. |
| `recommendFeed` | Secara opsional, Anda dapat secara independen merekomendasikan resolusi, karya peta, pratinjau, set penuh, dan kursor. Hanya pintu masuk konfigurasi yang akan digunakan untuk `discover*` . Lihat lebih lanjut. [rekomendasi permainan singkat.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Cari halaman berikutnya dari Pemilih Link atau templat alamat. |
| `discoverList` | Daftar node kerja. |
| `discoverName` | Nama pekerjaan, perlu. |
| `discoverResult` | Alamat halaman karya, yang juga dapat berupa alamat bab atau tautan media dalam mode langsung, diperlukan. |
| `discoverTags` | Daftar tab. |
| `discoverCover` | Gunakan protokol sumber foto yang sama dengan `searchCover`. |
| `discoverAuthor` | Penulis. |
| `discoverStatus` | Status. |
| `discoverChapter` | Nama bab yang paling baru. |
| `discoverDescription` | Introduction. |

### Format Legasi untuk `discoverUrl`

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

Format dua paragraf `频道::URL` juga tersedia, pada saat itu nama kelas distandardisasikan menjadi  " Semua  " . Baris ganda dipecah atau dipisahkan dengan legasi `&&` .

## Padang Direktori

| Medan Boleh Tulis | Peranan |
| --- | --- |
| `enableMultiRoads` | Apakah akan mengaktifkan direktori multibaris. |
| `chapterUrl` | Alamat dari halaman direktori. |
| `chapterNextUrl` | Halaman berikutnya dari pemilih direktori atau templat alamat. |
| `chapterList` | Daftar node bab ensiklik. |
| `chapterSourceOrder` | order asli dari direktori situs penuh: `asc` (default, old to new) atau `desc` (baru ke lama). Terapkan untuk mengubah ke sintaks bacaan yang benar ketika direktori dimuat. |
| `chapterName` | Nama Chapter, perlu. |
| `chapterResult` | Anda dapat mengembalikan alamat, ID atau struktur string untuk `contentUrl` ; setidaknya satu dengan `chapterPayload`. |
| `chapterPayload` | Bab data tertanam. Gunakan respon direktori terhadap situasi yang sudah memuat tubuh, daftar foto atau informasi bermain; dan `chapterResult` Setidaknya satu. |
| `chapterLock` | bab bab kunci string status. |
| `chapterRoads` | Daftar nodal multi-garis. |
| `chapterRoadName` | Nama baris saat ini. |
| `chapterCover` | Chapter cover. protokol sumber foto yang sama digunakan untuk mencari/mencari sampul, dan untuk menemukan tubuh buku komik. |
| `chapterTime` | LUCH menjaga/mempertahankan bidang; peta direktori master saat ini tidak mengkonsumsi nilai tersebut. |

Ketika Anda membuka beberapa baris, Anda mendapatkan setiap baris pertama dengan `chapterRoads` , dan kemudian Anda mengimplementasikan `chapterRoadName` dan bab aturan dalam baris sekarang.

`chapterSourceOrder` uraikan urutan sumber seluruh direktori (termasuk semua halaman). Jangan gunakan
§ `@css:...@[-1:0]` Menggantikannya: Operasi ini hanya membalikkan node-node yang diperoleh oleh pemilih pertama saat ini dan dalam direktori breakout menjadi  " per halaman secara terbalik dan antar halaman dalam urutan  " .

## Segmen Teks Positif Feksi

| Medan Boleh Tulis | Peranan |
| --- | --- |
| `contentUrl` | Teks permintaan alamat. Hanya jika `chapterPayload` tidak memiliki hasil yang valid; kosong digunakan langsung oleh `chapterResult` . Mengembalikan `null` atau `{skip:true}` dapat melewatkan permintaan. |
| `contentNextUrl` | Alamat berikut dalam tubuh adalah untuk kasus di mana bab yang sama dibagi menjadi beberapa halaman. |
| `contentItems` | Novel mengembalikan daftar teks, komik mengembalikan gambar dengan halaman URL / foto objek, lihat[Gambar dan garis gambar berfoto Komik](06-images-and-transforms.md#manga-image-lines)©, video mengembalikan alamat main, objek sumber video atau array sumber daya, lihat[Sumber daya video dan kejelasan](#video-resources);Penonton[Sumber Daya Main Audio](#audio-playback)。 |
| `mangaQualityLines` | Komik pilihanonal morfik dapat dipetakan. prioritas pertama diberikan dengan menggunakan `smooth` dan `clear` , masing-masing, untuk mengutip gambar teratur `line` ID. |

Input teks ditentukan dalam urutan sebagai berikut:

1. `chapterPayload` Hasil Efektif: Lewati permintaan teks sebagai `result` ** Dari * `contentItems`;
2. Jika tidak, `contentUrl` non-kosong: pelaksanaan permintaan teks;
3. Jika tidak, `chapterResult`, tetap sesuaikan aturan lama.

<a name="audio-playback"></a>
## Sumber Daya Main Audio

Dari sisi mobile, Anda dapat memainkan lagu, podcast dan buku suara dengan `contentType: "audio"` . Single audio set `itemOpenMode: "directContent"` . Ketika `contentUrl` dan `contentItems` dibiarkan kosong, list result address atau `chapterResult` langsung digunakan sebagai alamat media . Multiset menggunakan mode baku `detail` dan menghasilkan daftar dengan ruas bab yang ada.

`contentItems` returns mengembalikan URL Use atau string `{url, headers}` Objek, misalnya. `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}`, jika Anda perlu menguraikan audio dari halaman atau antarmuka. Alamat relatif didasarkan pada alamat yang diminta untuk menguraikan sumber, dan yang pertama valid HTTP Alamat per set ditunjukkan secara baku. Bila Anda mengembalikan alamat berganda, Anda dapat mengisi `line`, e.g. `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]`, ujung ponsel menyediakan tombol suara. objek sumber daya juga dapat kembali `cover` (Pusat URLDan `lyrics` (LRC Teks biasa atau biasa). Atribut ini kembali dengan sumber daya audio.

- `line` Nama suaranya, diisi oleh audio yang sebenarnya dikembalikan dari situs. `qualityHeight` lemadon digunakan untuk resolusi piksel dan tidak berpartisipasi dalam pemilihan suara audio.
- `headers` Dia kepala dari permintaan media. `cover` Lufine dapat digunakan untuk mengatasi teks lirik `lyrics`.
- Plays cache dan offline downloads dikelola oleh sebuah akhir mobile, dan aturan tidak memerlukan deklarasi dari medan yang bersesuaian. Ujung desktop saat ini hanya menyediakan tips masukan audio.

## Lapangan yang Terbengkalai

Dari aturan lama `enableUpload`, `searchItems`, `discoverItems` dan
'%3' `chapterItems` akan diabaikan secara diam-diam ketika diimpor, dan kunci-kunci ini tidak akan dimasukkan ketika aturan baru diekspor.
Silahkan gunakan daftar node deskriptif untuk `searchList` , `discoverList` dan `chapterList` , masing-masing.

Contoh teks dalam baris:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

variabel untuk fase teks disepakati: `result` adalah hasil dari `chapterPayload` , `lastResult` adalah
`chapterResult`, `baseUrl` Alamat dari tabel isi yang melahirkan bab. `chapterPayload` Hanya menyediakan input dekripsi.
Tidak ada aturan `contentItems` ORANG akan ditutup atau ditulis ulang.

Ketika `chapterResult` kosong dan `chapterPayload` memiliki nilai, menerapkan string stabilitas Payload sebagai
Keserasian dari hasil bab, maka teks fase `lastResult` Anda juga dapat membaca string.
Siadon menyediakan sebuah indeks rekaman dan cache yang pendek, stabil dan hanya `chapterResult` untuk memudahkan pembacaan catatan dan indeks cache.

<a name="video-resources"></a>
### Sumber daya video dan kejelasan

297 , `contentItems` dari aturan video ( `contentType: 2` ) dapat mengembalikan URL , `URL@headers{...}` , objek sumber daya video dengan `url` , atau array dari nilai-nilai ini . Alamat relatif dianalisis oleh mesin sesuai dengan sumber tubuh saat ini . Aturan untuk mengembalikan hanya satu alamat dapat diikuti.

Ketika ada beberapa alamat bermain dalam set yang sama pada baris yang sama, biarkan `contentItems` . Contoh: JavaScript Ekspresi, aturan lengkap JSON Medium `contentItems` Nilai adalah string.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight` Ini adalah bilangan bulat positif dari setiap sumber video dalam piksel. Tampilan klien `720`, `1080` ♪ as ♪ as ♪ `720P`, `1080P`Gunakan resolusi yang disediakan oleh situs.
- Klien yang lebih tua yang sudah mendukung array sumber daya video akan membaca yang pertama, menurut mana Anda dapat mengatur alamat standar yang lebih baik.
- Setiap alamat membawa sendiri. `headers` 、 `format` 、 `variant` atau `transform` . Jika tersedia `variant` , versi media yang sama dari set yang sama harus ditandatangani dengan tanda stabil URL Tanda tersebut juga akan terus digunakan ketika diperbarui.
- Multi-lines dapat digunakan untuk beralih ke direktori playbook stand-alone.Resolusi berbeda dari set yang sama dikembalikan dari `contentItems` , dan bagian, baris dan aturan top-level field dapat mengikuti konfigurasi.
- Alamat tunggal HLS Master dapat dikembalikan dan trek internal dapat dibaca oleh pemain. Jika slot ganda memiliki alamat terpisah, gunakan array sumber daya. Anda dapat memilih slot alamat terlebih dahulu, dan alamat yang dipilih adalah HLS Master sebelum memilih trek internal.

### Sumberdaya Foto Sumber Daya Foto

`searchCover`, `discoverCover`, `chapterCover` Buku komik dan komik `contentItems` format objek gambar dasar terkongsi, semua dukungan:

- Jendral URL ;
- `{url, headers}` Kepala dari permintaan independen;
- `{url, headers, transform: {type: "aes", ...}}` Penduduk Asli AES;
- 289: `{url, headers, transform: {type: "js", handler, args}}` Bernama JS.

Bidang Cover Cover hanya mengambil sumber gambar valid pertama dalam hasil aturan; komik `contentItems` menjaga semua sumber daya gambar dan urutan. Lihat format penuh [Permintaan Foto , AES Didekripsi dan Dinamakan JS](06-images-and-transforms.md)。

## Poin suksesi wilayah

- `chapterUrl == ""` Tidak ada kesalahan: direktori baku rincian pekerjaan.
- 238-`contentUrl == ""` bukanlah sebuah kesalahan: teks secara implisit mewarisi alamat bab.
- `result` Kode etik mengacu pada alamat hulu proses saat ini; `result` XODE dari aturan take-off mengacu pada respon saat ini atau nilai yang saat ini dipilih.
