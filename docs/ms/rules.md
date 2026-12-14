# Panduan peraturan

[Laman utama](README.md) · **Bahasa** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

Sebuah aturan menggambarkan bagaimana TaleMix menemukan dan membaca konten dari sumber. panduan ini meliputi bidang utama, pengujian alur kerja, dan kasus kegagalan umum.

## Impor dan uji

Anda juga dapat menempel JSON dalam dialog impor. Import bundel contoh, aktifkan aturan yang anda inginkan, dan coba dalam Aturan debug sebelum mengeditnya.

Berkas JSON UDAN dapat berisi satu objek aturan atau susunan objek aturan. Berikan setiap aturan pengenal unik dan nama yang dapat dibaca. Uji pencarian dan penemuan secara independen, kemudian periksa bab dan isi dalam urutan tersebut.

## Bidang aturan dan aliran konten

Kegunaan nama pengenal stabil, nama tampilan, URL sumber, dan jenis isi. Aktifkan pencarian dan penemuan secara terpisah. Nama-nama medan di bawah adalah kunci JSON literal.

Pencarian dan penemuan menghasilkan judul dan alamat hasilnya. Alamat membuka halaman detail secara default. peraturan Bab mengubah halaman tersebut menjadi chapter link. Aturan isi mengubah respons bab menjadi teks, gambar, atau media yang dapat dimainkan.

Jika ruas permintaan bab kosong, mesin dapat menggunakan alamat kerja yang dipilih. Jika bidang permintaan isi kosong, mesin dapat menggunakan alamat bab yang dipilih. Untuk satu butir yang dapat dimainkan, mode direct-content dapat melewati daftar bab.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Permintaan dan alamat

Alamat dapat bersifat mutlak atau relatif terhadap sumber. Mesin menyelesaikan hasil relatif dalam konteks respon yang menghasilkannya.Bangunlah kueri dengan variabel kata kunci dan halaman. Tambahkan entri penemuan dan konfirmasi bahwa pemilihannya membuka URL yang diharapkan.

Guna objek permintaan ketika titik akhir memerlukan metode HTTP, header, atau tubuh di luar URL sederhana. Simpan permintaan dan respon pengkodean terpisah ketika sumber yang lebih tua memerlukannya. Periksa URL dan status akhir dalam Aturan debug.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Pemilih dan nilai

Kegunaan CSS untuk mencocokkan daftar HTML dan ekstrak teks atau atribut. pemilih lapangan dijalankan terhadap setiap node hasil, sehingga pemilih yang bekerja terhadap seluruh halaman mungkin tidak menghasilkan apa-apa di dalam suatu item. XPath dan JSONPath juga didukung untuk jenis respon yang sesuai.

Periksa bahwa judul dan pemilih hasil mengembalikan nilai untuk item yang sama. Teks, tautan, dan gambar memiliki ekstraktor yang berbeda. Untuk respon JSON, periksa struktur nyata sebelum menulis jalur.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## Pemrosesan JavaScript UGD

Gunakan JavaScript ketika sebuah permintaan atau nilai yang diekstrak memerlukan transformasi yang tidak dapat diekspresikan oleh pemilih. Uji pemilih terlebih dahulu, kemudian tambahkan transformasi terkecil yang diperlukan. Kembalikan nilai dari jenis yang diharapkan oleh bidang penerimaan.

Pembantu bersama yang dapat dinyatakan dalam skrip sesi. Jauhkan masukan mereka secara eksplisit dan menjaga kelayakan dari skrip dan contoh. Sebuah transformasi bidang dapat menerima nilai yang diekstraksi saat ini.

```text
loadJs
.title@text@js:String(result).trim()
```

## Lulusan dan sesi

Medan halaman berikutnya harus mengembalikan alamat berikutnya yang sebenarnya dari respon saat ini. Stop ketika alamat kosong. Uji dua halaman pertama dan halaman terakhir untuk menangkap hasil duplikat, kursor berulang, atau link yang kembali ke halaman pertama.

Keep session-dependent steps dalam aliran aturan yang sama. Jika sebuah hasil bekerja hanya setelah membuka kembali sebuah browser, periksa apakah permintaan membutuhkan sesi aturan yang sama dan apakah sumber membutuhkan sign-in.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Novel, manga, video dan audio

Sebuah aturan novel mengembalikan teks yang dapat dibaca. Sebuah aturan manga mengembalikan URL gambar atau objek sumber gambar. Pembaca menyimpan urutan yang dikembalikan oleh aturan, jadi periksa urutan halaman sebelum menambahkan peginasi atau transformasi gambar.

Video dan aturan audio dapat mengembalikan URL media yang dapat dimainkan atau objek sumber daya yang didukung. Halaman web yang membenamkan pemain dan berkas media yang dapat dimainkan adalah keluaran yang berbeda. Periksa permintaan media, format, dan header yang diperlukan dalam pemain.

Sumber gambar dapat menyatakan URL dan header. Tambahkan transformasi gambar hanya ketika sumber membutuhkannya dan klien mendukung transformasi tersebut. Mulailah dengan aturan gambar biasa yang bekerja sebelum memungkinkan pemrosesan tambahan.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## Authentikasi Situs Ogos

Sebuah aturan dapat menjelaskan metode penandatangan situs. Objek autentikasi mendefinisikan metode dan di mana itu berlaku. Pengguna akhir masuk ke dalam kelayakan melalui aliran penandatangan aturan aplikasi.

Keep password, cookie sesi, dan token akses keluar dari JSON share. Gunakan asal-usul HTTPS terpercaya eksplisit untuk permintaan terotentikasi dan uji aliran sign-in terhadap layanan yang anda berikan.

```text
auth.version
auth.entries
auth.inject
```

## Host Cadangan Ogos

Hanya buat host cadangan saat melayani struktur sumber yang sama. Pastikan URL, pemilih, dan respon medianya secara terpisah. Tetap sign-in dan asalkan pembatasan terskop ke titik akhir mereka dirancang untuk.

```text
backupHosts
```

## Rekomendasi Short-Drama

Rekomendasi Short-drama menggunakan aturan video. Tetapkan alamat entri rekomendasi dan petakan item feed. Sebuah feed yang didedikasikan dapat memetakan pratilik, daftar episode, dan sebuah kursor; aturan yang lebih sederhana dapat menggunakan kembali bidang penemuan ketika keluaran mereka cocok dengan feed.

```text
recommendUrl
recommendFeed
```

## Penerjemahan Kesilapan

Mulailah dengan tahap pertama yang gagal. Periksa URL permintaan dan status, kemudian periksa daftar pemilih, bidang item, dan pemilih isi akhir. Bandingkan item sukses dengan yang gagal menggunakan respon sampel yang disimpan.

Untuk hasil kosong, periksa apakah server mengembalikan halaman log masuk, halaman galat, atau format respon yang berbeda. Status HTTP yang sukses tidak menjamin respon berisi konten.

Saat berbagi laporan bug, termasuk versi aplikasi, tipe konten, tahap gagal, dan aturan minimal atau respon yang dicadangkan. Hapus alamat pribadi dan kelayakan.

## Muat turun contoh peraturan

Aturan sampel ini menggunakan pemilih CSS dan fixture HTML sederhana. Baca JSON untuk setiap jenis konten, atau impor bundel gabungan.

[Semua empat contoh](../../rule_example/all.json) · [Novel](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json)

Aturan yang dibundel menargetkan server demo lokal. Ketika hosting situs ini, set URL basis publik pada waktu build untuk menghasilkan berkas impor yang menunjuk ke fixtures host Anda.
