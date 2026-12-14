# Panduan aturan

[Beranda](README.md) · **Bahasa** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

Aturan menjelaskan bagaimana TaleMix menemukan dan membaca konten dari sumber. Panduan ini mencakup bidang utama, pengujian alur kerja, dan kasus kegagalan umum.

## Impor dan uji

Buka Pengaturan, lalu Manajemen Aturan. Gunakan Impor untuk memilih berkas JSON. Anda juga dapat menempelkan JSON di dialog impor. Impor bundle contoh, aktifkan aturan yang Anda inginkan, dan coba dalam Debugging Aturan sebelum mengeditnya.

Sebuah berkas JSON dapat berisi satu objek aturan atau sebuah array dari obyek aturan. Berikan setiap aturan identifier unik dan nama yang mudah dibaca. Uji pencarian dan penemuan secara independen, kemudian periksa bab dan isi dalam urutan tersebut.

## Aturan ruas dan isi mengalir

Gunakan identifier stabil, nama tampilan, URL sumber, dan tipe isi. Aktifkan pencarian dan penemuan secara terpisah. Nama ruas di bawah ini adalah kunci literal JSON.

Pencarian dan penemuan menghasilkan judul dan alamat hasil. Alamat membuka halaman detail secara baku. Aturan bab mengubah halaman tersebut menjadi link bab. Aturan kontent mengubah respon bab menjadi teks, gambar, atau media yang dapat dimainkan.

Jika daerah permintaan bab kosong, mesin dapat menggunakan alamat kerja yang dipilih. Jika ruas permintaan isi kosong, mesin dapat menggunakan alamat bab yang dipilih. Untuk item yang dapat dimainkan, mode isi langsung dapat melewati daftar bab.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Alamat dan permintaan

Alamat dapat absolut atau relatif terhadap sumber. Mesin menyelesaikan hasil relatif dalam konteks respon yang dihasilkan mereka. Buat kueri dengan kata kunci dan variabel halaman. Tambahkan entri penemuan dan konfirmasi bahwa pilihan membuka URL yang diharapkan.

Gunakan sebuah objek permintaan ketika suatu titik akhir membutuhkan sebuah metoda HTTP, header, atau sebuah tubuh di luar sebuah URL sederhana. Simpan permintaan dan pengkodean respon terpisah ketika sebuah sumber yang lebih tua membutuhkan mereka. Periksa URL akhir dan status dalam aturan debug.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Pemilih dan nilai

Gunakan CSS untuk mencocokkan daftar HTML dan ekstrak teks atau atribut. Pemilih field menjalankan terhadap setiap titik hasil, sehingga pemilih yang bekerja terhadap seluruh halaman dapat menghasilkan apa-apa di dalam objek. XPath dan JSONPath juga didukung untuk tipe respon yang sesuai.

Periksa judul dan hasil selektor mengembalikan nilai untuk butir yang sama. teks, tautan, dan gambar memiliki ekstrak. untuk JSON merespon, memeriksa struktur nyata sebelum menulis sebuah path.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## pemrosesan JavaScript

Gunakan JavaScript ketika permintaan atau nilai yang diekstrak membutuhkan sebuah transformasi yang pemilih tidak dapat mengekspresikan. Uji dulu pemilih, kemudian tambahkan transformasi terkecil yang diperlukan. Kembalikan nilai dari tipe yang diharapkan oleh ruas penerima.

Pembantu bersama dapat dideklarasikan dalam skrip sesi. Simpan masukan mereka secara eksplisit dan jaga kredensial dari skrip dan contoh. Sebuah bagian transformasi dapat menerima nilai yang diekstrak saat ini.

```text
loadJs
.title@text@js:String(result).trim()
```

## Paginasi dan sesi

Ruas halaman Next-page mesti mengembalikan alamat selanjutnya dari jawaban saat ini. Stop ketika alamat kosong. Uji dua halaman pertama dan halaman terakhir untuk menangkap hasil duplikat, kursor berulang, atau link yang kembali ke halaman pertama.

Pertahankan sesi - tergantung langkah dalam aliran aturan yang sama. Bila hasil hanya bekerja setelah membuka kembali peramban, periksa apakah permintaan membutuhkan sesi aturan yang sama dan apakah sumber memerlukan tandatangan-in.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Novel, manga, video dan audio

Aturan baru mengembalikan teks yang mudah dibaca. Aturan manga mengembalikan URL gambar atau objek sumber daya gambar. Pembaca membuat urutan dikembalikan oleh aturan, jadi periksa urutan halaman sebelum menambahkan pagination atau gambar berubah.

Aturan video dan audio dapat mengembalikan URL media yang dapat dimainkan atau objek sumber daya yang didukung. Halaman web yang menampilkan suatu pemutar dan berkas media yang dapat dimainkan adalah keluaran yang berbeda. Periksa permintaan, format, dan tajuk yang diperlukan pada pemutar.

Suatu sumber daya gambar dapat menentukan suatu URL dan header. Tambahkan sebuah transformasi gambar hanya ketika sumber membutuhkannya dan klien mendukung transformasi tersebut. Mulai dengan aturan kerja gambar polos sebelum memungkinkan pemrosesan tambahan.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## Otentikasi tempat

Aturan dapat menggambarkan situs yang ditandatangani oleh metode. Objek otentikasi mendefinisikan metoda dan dimana ia berlaku. Pengguna akhir masuk kredensial melalui metoda perintah aplikasi IVS dalam flow.

Simpan sandi, kue sesi, dan token akses dari JSON bersama. Gunakan asal-usul HTTPS terpercaya untuk permintaan terotentikasi dan uji tanda tangan yang mengalir terhadap layanan yang Anda berikan.

```text
auth.version
auth.entries
auth.inject
```

## Host backup

Atur host backup hanya ketika melayani struktur sumber yang sama. Verifikasi URL, pemilih, dan media merespon secara terpisah. Jauhkan tanda tangan dan pembatasan asal yang dipindai ke titik akhir yang mereka dirancang untuk.

```text
backupHosts
```

## Rekomendasi drama pendek

Rekomendasi drama pendek memakai aturan video. Atur alamat entri rekomendasi dan memetakan butir feed. Suatu tampilan teks dapat memetakan pratilik, daftar episode, dan sebuah kursor; aturan sederhana dapat memakai ulang ruas penemuan ketika keluaran mereka cocok dengan tampilan tersebut.

```text
recommendUrl
recommendFeed
```

## Penelusuran masalah

Mulai dengan tahap gagal pertama. Periksa URL permintaan dan status, kemudian verifikasi daftar pemilih, bidang item, dan pemilih konten akhir. Bandingkan item sukses dengan yang gagal menggunakan respon cuplikan yang tersimpan.

Untuk hasil kosong, periksa apakah server mengembalikan suatu halaman log masuk, halaman kesalahan, atau sebuah format respon berbeda. Sebuah status HTTP yang sukses tidak menjamin respon berisi isi.

Ketika berbagi laporan bug, termasuk versi aplikasi, jenis isi, gagal tahap, dan aturan minimal atau respon yang disunting. Hapus alamat pribadi dan kredensial.

## Unduh contoh aturan

Aturan-aturan contoh ini memakai pemilih CSS dan set HTML sederhana. Baca JSON untuk setiap tipe isi, atau impor bundel gabungan.

[Semua empat contoh](../../rule_example/all.json) · [Novel](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json)

Aturan yang bundled menargetkan server demo lokal. Ketika hosting situs ini, atur URL basis publik pada waktu membangun untuk membuat berkas impor yang menunjuk ke fixtures hosted Anda.
