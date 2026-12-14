# Referensi kolom aturan

Halaman ini menampilkan bidang model `Rule` saat ini dengan fase implementasi. String kosong biasanya mengindikasikan bahwa kemampuan tidak diaktifkan atau nilai baku upstream tidak digunakan.

## Ruas dasar

| Ruas | Tipe | Peran |
| --- | --- | --- |
| `id` | String | Satu-satunya pengidentifikasi aturan harus diisi. Aturan yang ada mungkin ditimpa oleh impor ID yang sama. |
| `name` | String | Aturan menunjukkan nama, yang harus diisi. |
| `author` | String | Penulis aturan. |
| `host` | String | Alamat root situs juga merupakan salah satu basis dari relatif URL. Disarankan untuk diselesaikan oleh `https://...`. |
| `backupHosts` | Array sumber cermin yang sama, dengan maksimal 8. Mendukung co-deteksi, cache, gagal memeriksa ulang dan berbagi manual; tidak ada otomatis dari mode login. [Nama Domain Backup](10-backup-hosts.md)。 |
| `icon` | String | ikon aturan URL, yang dapat menjadi alamat relatif. |
| `group` | String | Aturan pengelompokan. |
| `contentType` | Int / string | Jenis isi yang ditampilkan pada tabel di bawah ini. |
| `enabled` | Bool | Apakah aturan diaktifkan, baku `true`. |
| `createTime` | Int | Membuat metadata waktu. |
| `modifiedTime` | Int | Modifys metadata waktu. |
| `sort` | Int | Perintah baku bagi impor pertama mengikuti semantik lama: semakin besar nilai, semakin tinggi itu. Perintah selanjutnya disesuaikan oleh pengguna di bagian atas halaman manajemen aturan atau menyeret. Mengulangi impor dan pembaharuan langganan jangan overwrite urutan lokal. |
| `viewStyle` | Int | Gaya tampilan baku bagi impor pertama. Setelah pengguna menyesuaikan aplikasi, impor berulang dan pemutakhiran berlangganan jangan menimpa pemilihan lokal. |
| `postScript` | String | Remarks / metadata yang kompatibel; saat ini tidak dijalankan sebagai skrip back- untuk proses resolusi utama. |
| `subscriptionId` | String | Nilai korelasi internal dari langganan yang aturan milik. |
| `editProtection` | Subjek | Aturan menyunting informasi yang dilindungi, yang dihasilkan oleh aplikasi dan tidak direkomendasikan untuk menulis tulisan tangan. |
| `itemOpenMode` | String | `detail` (baku) memasukkan rincian; `directContent` membuka pembaca atau pemutar langsung dari pencarian atau penemuan dan melewati direktori. |

### `contentType`

| Nomor | String | Isi |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Gambar Comic |
| `1` | `novel` / `文字` | Novel. |
| `2` | `video` / `视频` | Video |
| `3` | `audio` / `音频` | Audio |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | Campuran isi |

## Permintaan global versus JavaScript

| Ruas | Peran |
| --- | --- |
| `userAgent` | Aturan ini HTTP permintaan User-Agent. Anda dapat mengisi string UA normal; Anda juga dapat mengisi JSON string objek ketika Anda kompatibel dengan aturan lama sebagai permintaan global header untuk semua permintaan untuk aturan, yang ditutupi dengan nama yang sama dari objek yang diminta `headers`. |
| `cookies` | Hanya kompatibel dengan aturan lama; Cookie yang sebenarnya disimpan di manajemen log masuk klien dan halaman penyuntingan normal dan aturan berbagi tidak lagi digunakan. |
| `auth` | Konfigurasi Harmonized otentikasi; alamat login web dikonfigurasi di portal `webview` di `entries`. Lihat lebih lanjut untuk rincian. [Konfigurasi Otentikasi](09-authentication.md)。 |
| `loginUrl` | Ruas lama, hanya impor yang kompatibel; otomatis diberikan ke `auth.entries` dan aturan baru tidak lagi dihasilkan. |
| `fetchMode` | `http` atau `webview`. `webview` menggunakan sesi peramban untuk mendapatkan render dari HTML, yang mempertahankan otentikasi / Cookie. |
| `useCryptoJS` | Ya. `true` Waktu preloading isi CryptoJS bidang eksekusi umum muncul `CryptoJS` lt 's always automatically, but the new rules depends on it. CryptoJS It should be clearly defined as `true` |
| `loadJs` | JS yang dijalankan sekali ketika sesi aturan dimulai untuk mendefinisikan fungsi publik dan konstan. |

`fetchMode: webview` Saat ini hanya GET navigasi didukung, dan POST / PUT dengan tubuh tidak didukung. [Mode WebView](02-address-and-request.md#webview-mode)。

## Kolom Pencarian

| Ruas | Peran |
| --- | --- |
| `enableSearch` | Apakah mengaktifkan pencarian, baku `true`. |
| `searchUrl` | Mencari aturan alamat pada halaman pertama, umum `keyword` dan `page`. |
| `searchNextUrl` | Pencarian halaman berikutnya. Ini dapat berupa pemilih tautan pada halaman atau template alamat. |
| `searchList` | Ambil daftar node kerja dari respon pencarian. |
| `searchName` | Nama pekerjaan, diperlukan. |
| `searchResult` | Alamat halaman kerja, yang juga dapat berupa alamat bab atau sambungan media dalam mode langsung, diperlukan. |
| `searchTags` | Daftar tab. |
| `searchCover` | Cari perlindungan. Anda dapat kembali normal URL, `URL + headers` objek, asli AES, atau sumber daya gambar JS. |
| `searchAuthor` | {\ fnCandara\ fs55\ b1\ 4cH000000\ 4aH80} Penulis. |
| `searchStatus` | Negara seri / penghentian dll. |
| `searchChapter` | Nama bab terbaru. |
| `searchDescription` | Perkenalan. |

## Fields Ditemukan

Aturan untuk mengambil nilai untuk `discover*` konsisten dengan nama yang sama `search*` bidang.

| Ruas | Peran |
| --- | --- |
| `enableDiscover` | Apakah mengaktifkan ditemukan, baku `true`. |
| `discoverUrl` | Klasifikasi dan aturan alamat ditemukan untuk mendukung seleksi kelompok dari warisan `::`, `@js:`, `@@DiscoverRule:` dan seleksi grup dari `@@DiscoverRule:` + `groups`. |
| `recommendUrl` | Pilih permainan singkat untuk merekomendasikan permintaan pertama dan terima URL, objek permintaan atau JS. Prioritas diberikan ke entri kelas baku. |
| `recommendFeed` | Secara opsi, Anda dapat merekomendasikan resolusi, kerja peta, pratinjau, set penuh, dan kursor. Hanya pintu masuk konfigurasi yang akan digunakan untuk `discover*`. [Rekomendasi bermain singkat.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Cari halaman berikutnya dari Pemilih Link atau templat alamat. |
| `discoverList` | Daftar node kerja. |
| `discoverName` | Nama pekerjaan, diperlukan. |
| `discoverResult` | Alamat halaman kerja, yang juga dapat berupa alamat bab atau sambungan media dalam mode langsung, diperlukan. |
| `discoverTags` | Daftar tab. |
| `discoverCover` | Temukan sampulnya, gunakan foto protokol sumber daya yang sama dengan `searchCover`. |
| `discoverAuthor` | {\ fnCandara\ fs55\ b1\ 4cH000000\ 4aH80} Penulis. |
| `discoverStatus` | Status. |
| `discoverChapter` | Nama bab terbaru. |
| `discoverDescription` | Perkenalan. |

### Format legacy untuk `discoverUrl`

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

Format dari dua paragraf `频道::URL` juga tersedia, pada saat itu nama kelas digagalkan untuk menjadi "Semua". Beberapa baris rusak atau dipisahkan oleh warisan `&&`.

## Ruas Direktori

| Ruas | Peran |
| --- | --- |
| `enableMultiRoads` | Apakah mengaktifkan direktori multiline atau tidak. |
| `chapterUrl` | Alamat halaman direktori. |
| `chapterNextUrl` | Halaman selanjutnya dari pemilih direktori atau templat alamat. |
| `chapterList` | daftar titik bab. |
| `chapterSourceOrder` | Urutan asli dari direktori situs lengkap: `asc` (baku, lama ke baru) atau `desc` (baru ke lama). Terapkan untuk mengkonversi ke sintaks pembacaan yang benar ketika direktori dimuat. |
| `chapterName` | Nama bab, diperlukan. |
| `chapterResult` | Hasil bab. Anda dapat mengembalikan alamat, ID atau string terstruktur untuk `contentUrl`; setidaknya satu dengan `chapterPayload`. |
| `chapterPayload` | Bab data tertanam. Gunakan respon direktori terhadap situasi yang telah berisi tubuh, daftar foto, atau informasi main; dan `chapterResult` Setidaknya satu. |
| `chapterLock` | bab mengunci string status. |
| `chapterRoads` | Daftar titik multi- baris. |
| `chapterRoadName` | Nama baris saat ini. |
| `chapterCover` | Gambar penutup. Protokol sumber daya foto yang sama digunakan untuk mencari / menemukan sampul, dan untuk menemukan tubuh buku komik. |
| `chapterTime` | Menyimpan / field yang kompatibel; peta direktori utama saat ini tidak mengonsumsi nilai tersebut. |

Ketika Anda membuka beberapa baris, Anda mendapatkan setiap baris pertama dengan `chapterRoads`, dan kemudian Anda mengimplementasikan aturan `chapterRoadName` dan bab dalam baris saat ini.

`chapterSourceOrder` plugbes urutan sumber dari seluruh direktori (termasuk semua halaman). Jangan pakai
`@css:...@[-1:0]` mengganti itu: Operasi ini hanya membalikkan node yang diperoleh oleh pemilih pertama saat ini dan dalam direktori breakout menjadi "per halaman secara terbalik dan di antara halaman dengan urutan yang sama".

## Segmen Teks Positif

| Ruas | Peran |
| --- | --- |
| `contentUrl` | Teks meminta alamat. Hanya jika `chapterPayload` tidak memiliki hasil yang valid; kosong digunakan langsung oleh `chapterResult`. Mengembalikan `null` atau `{skip:true}` dapat melewati permintaan. |
| `contentNextUrl` | Alamat berikutnya dalam tubuh adalah untuk kasus di mana bab yang sama dibagi menjadi beberapa halaman. |
| `contentItems` | Novel mengembalikan daftar teks, komik mengembalikan gambar oleh halaman URL / foto objek, lihat[Baris foto dan gambar](06-images-and-transforms.md#manga-image-lines), video mengembalikan alamat bermain, objek sumber daya video atau array sumber daya, lihat[Sumber daya video dan kejelasan](#video-resources); Audiens[Sumber Daya Putar Audio](#audio-playback)。 |
| `mangaQualityLines` | Komik opsional dapat dipetakan. Prioritas pertama diberikan dengan menggunakan `smooth` dan `clear`, secara hormat, untuk mengutip gambar tertib `line` ID. |

Masukan teks ditentukan dalam urutan berikut:

1. Hasil Efektif `chapterPayload`: Lewati permintaan teks sebagai `result` dari `contentItems`;
2. Jika tidak `contentUrl` tidak kosong: eksekusi permintaan teks;
3. Jika tidak, `chapterResult`, menjaga aturan lama yang cocok.

<a name="audio-playback"></a>
## Sumber Daya Putar Audio

Di sisi ponsel, Anda dapat memainkan lagu, podcast, dan buku suara dengan `contentType: "audio"`. Set audio tunggal `itemOpenMode: "directContent"`Ketika `contentUrl` dan `contentItems` ditinggalkan kosong, alamat hasil daftar atau `chapterResult` secara langsung digunakan sebagai alamat media. Multiset menggunakan baku `detail` mode dan hasilkan daftar dengan ruas bab yang telah ada.

`contentItems` kembali URL string atau `{url, headers}` Objek, misalnya. `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}`, jika anda perlu menguraikan audio dari suatu halaman atau antarmuka. Alamat relatif didasarkan pada alamat yang diminta untuk menguraikan sumber daya, dan yang pertama valid HTTP (S) alamat per set ditampilkan secara baku. Ketika anda mengembalikan beberapa alamat, anda dapat mengisi `line`, mis. `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]`, ujung seluler menyediakan switch suara. Objek sumber daya juga dapat kembali `cover` (penutup URL) dan `lyrics` (LRC atau teks biasa). Atribut ini kembali dengan sumber daya audio.

- `line` adalah nama suara, diisi oleh audio sebenarnya kembali dari situs. Video 's `qualityHeight` digunakan untuk resolusi pixel dan tidak berpartisipasi dalam pemilihan suara audio.
- `headers` adalah kepala permintaan media. `cover` dapat digunakan untuk mengatasi teks lirik `lyrics`.
- Pengunduhan cache dan offline dikelola oleh sebuah ujung ponsel, dan aturan tidak memerlukan deklarasi dari ruas yang berhubungan. Akhir desktop saat ini hanya menyediakan tips entri audio.

## Fields Ditinggalkan

Aturan lama `enableUpload`, `searchItems`, `discoverItems` dan
`chapterItems` akan diabaikan diam-diam ketika diimpor, dan kunci ini tidak akan disertakan ketika aturan baru diekspor.
Silakan gunakan daftar node deskriptif untuk `searchList`, `discoverList` dan `chapterList`, dengan hormat.

Contoh teks inline:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

Variabel untuk fase teks disepakati: `result` adalah hasil dari `chapterPayload`, `lastResult` adalah
`chapterResult`, `baseUrl` adalah alamat dari tabel isi yang melahirkan bab. `chapterPayload` hanya menyediakan masukan dekripsi.
Tidak ada aturan `contentItems` akan ditutup atau ditulis ulang.

Ketika `chapterResult` kosong dan `chapterPayload` memiliki nilai, menerapkan string stabilitas Payload sebagai
Kompatibilitas dari hasil bab, maka fase teks `lastResult` Anda juga dapat membaca string. Disarankan bahwa muatan masih tambahan ketika itu besar
Menyediakan pendek, stabil dan hanya `chapterResult` untuk memfasilitasi pembacaan catatan dan indeks cache.

<a name="video-resources"></a>
### Sumber daya video dan kejelasan

`contentItems` dari aturan video (`contentType: 2`) dapat kembali URL, `URL@headers{...}`, sumber daya video objek dengan `url`, atau array dari nilai-nilai tersebut. Alamat relatif dianalisis oleh mesin menurut sumber tubuh saat ini. Aturan untuk mengembalikan hanya satu alamat dapat diikuti.

Ketika ada beberapa alamat bermain dalam set yang sama pada baris yang sama, biarkan `contentItems`. Misalnya: JavaScript Ekspresi lengkap aturan JSON Medium `contentItems` Nilai ini adalah string.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight` adalah bilangan bulat positif dari setiap sumber daya video dalam piksel. Klien menampilkan `720`, `1080` sebagai `720P`, `1080P`. Gunakan resolusi yang sebenarnya disediakan oleh situs tersebut.
- Yang pertama dari array adalah alamat main baku. Klien yang lebih tua yang telah mendukung array sumber daya video akan membaca pertama, menurut yang Anda dapat mengatur alamat baku yang lebih kompatibel.
- Setiap alamat memiliki alamat sendiri. `headers` = `format` = `variant` atau `transform`. Jika tersedia `variant`, versi media yang sama dari set yang sama harus ditandatangani dengan tanda stabil URL Tanda tersebut juga akan terus digunakan ketika diperbarui.
- Multi- baris dapat digunakan untuk berpindah ke direktori buku panduan sendiri. Resolusi berbeda dari set yang sama dikembalikan dari `contentItems`, dan bagian, baris dan aturan daerah tingkat atas dapat mengikuti konfigurasi.
- Sebuah alamat tunggal dari HLS Master dapat dikembalikan dan trek internal dapat dibaca oleh pemutar. Jika beberapa slot memiliki alamat terpisah, gunakan array sumber daya. Anda dapat memilih slot alamat pertama, dan alamat yang dipilih adalah HLS Master sebelum memilih trek internal.

### Sumber Daya Foto

`searchCover`, `discoverCover`, `chapterCover` dan buku komik `contentItems` berbagi format gambar dasar, semua mendukung:

- Jenderal URL;
- `{url, headers}` Kepala permintaan independen;
- `{url, headers, transform: {type: "aes", ...}}` asli AES;
- `{url, headers, transform: {type: "js", handler, args}}` bernama JS.

Daerah sampul hanya mengambil sumber daya gambar pertama yang valid dalam hasil aturan; komik `contentItems` mempertahankan semua sumber daya gambar dan urutan. Lihat format penuh. [Permintaan Foto, AES Dekripsi dan Nama JS](06-images-and-transforms.md)。

## Daerah titik suksesi

- `chapterUrl == ""` bukan sebuah kesalahan: direktori default rincian pekerjaan.
- `contentUrl == ""` bukan sebuah kesalahan: teks secara implisit mewarisi alamat bab.
- `result` dari aturan alamat mengacu pada alamat upstream dari proses saat ini; `result` dari aturan take- off mengacu pada respon saat ini atau nilai yang saat ini dipilih.
