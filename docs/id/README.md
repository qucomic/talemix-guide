# TaleMix

Baca novel dan manga. Menonton video. Dengarkan audio. TaleMix membawa pengalaman ini bersama dalam satu aplikasi dengan sumber yang dapat Anda tambahkan melalui aturan.

[Panduan aturan](../id/rules/README.md) · [Aturan contoh](../../rule_example/all.json)

**Bahasa** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Unduh dan instal

Pilih rilis yang tersedia bagi perangkat Anda. Impor suatu aturan atau langganan untuk menambah sumber isi.

- **Android** — Tautan unduhan belum tersedia
- **iOS** — Tautan unduhan belum tersedia

### Kebutuhan waktu-jalan

- Android 7.0 atau later (API 24). Memasang APK di luar toko mungkin memerlukan izin instalasi ke aplikasi yang membuka berkas.
- iOS 13.0 atau kemudian adalah konfigurasi target penyebaran. Gunakan link distribusi terdaftar untuk rilis ketika salah satu tersedia.

## Tangkapan layar

| Beranda | Cari | Drama pendek |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Beranda"> | <img src="../../screenshots/search.png" width="200" alt="Cari"> | <img src="../../screenshots/shorts.png" width="200" alt="Drama pendek"> |

| Riwayat | Kategori | Pembaca novel |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="Riwayat"> | <img src="../../screenshots/classify.png" width="200" alt="Kategori"> | <img src="../../screenshots/read.png" width="200" alt="Pembaca novel"> |

| Pembaca manga | Pemutar video | Unduhan saya |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Pembaca manga"> | <img src="../../screenshots/play.png" width="200" alt="Pemutar video"> | <img src="../../screenshots/download.png" width="200" alt="Unduhan saya"> |

## Fitur projek

- Baca novel dan manga, menonton video dan drama pendek, dan mendengarkan musik atau buku audio.
- Temukan dan cari isi melalui aturan. Aturan dapat mengurai rincian, daftar bab, dan isi.
- Atur pemilih, permintaan, paginasi, dan JavaScript pemrosesan di JSON.
- Impor berkas atau langganan ke koleksi aturan. Penulis aturan dapat mempertahankan koleksi mereka secara mandiri.
- Gunakan favorit, sejarah, unduhan luring dimana didukung, dan 16 bahasa antar muka.

## Memulai

Buka Temukan untuk menelusuri sumber yang tersedia, atau gunakan Cari untuk menemukan judul. Buka Pengaturan untuk mengubah bahasa antar muka atau mengelola aturan dan langganan.

## Penerbitan independen bagi penulis aturan

Penulis aturan dapat mempertahankan sumber mereka sendiri, kategori, perilaku pencarian, nama, ikon, subscriptions, dan promosi opsional. Berbagi berlangganan URL langsung atau sebagai kode QR. TaleMix menjalankan aturan dan menampilkan hasilnya.

### Penerbitan alur kerja

1. Tulis dan uji aturanmu terbitkan JSON mereka ke alamat umum yang terjangkau HTTPS.
2. Untuk menambahkan promosi penulis, set `adUrl` ke terpisah HTTPS URL yang mengembalikan iklan JSON.
3. Pada TaleMix, tambahkan langganan URL untuk mengimpor aturan.
4. Setelah mengubah aturan, menyegarkan langganan di TaleMix untuk mengambil konfigurasi baru.
5. Menjaga data iklan secara mandiri. Klien mengambil perubahan ketika mengambil data iklan lagi.

> Berlangganan dan iklan URLs terpisah. Gunakan titik akhir JSON untuk `adUrl`, daripada gambar URL sendiri.

### Ruas iklan penulis

| Ruas | Deskripsi |
| --- | --- |
| `version` | Perlu integer, saat ini `1`. |
| `ads` | Perlu larik. Sebuah array kosong berarti tidak ada iklan penulis. |
| `id` | Perlu identifier tidak kosong, unik dalam menanggapi. |
| `placement` | Perlu, `category_masonry`, `detail_card`, `reader_chapter_end`, atau `video_preroll`. |
| `imageUrl` / `targetUrl` | Iklan gambar menggunakan absolut HTTPS URLs. |
| `videoUrl` | Perlu untuk pra-roll. Gunakan sebuah link HTTPS MP4. Klip bermain selama hampir 15 detik, dapat dilewati setelah 5 detik, dan waktu habis setelah 10 detik jika pemutaran belum dimulai. |
| `posterUrl` | Gambar HTTPS absolut opsional ditampilkan ketika beban pra-roll. |
| `title` | Perlu rincian dan iklan chapter-end, opsional untuk pre- roll, tidak digunakan dalam kategori ubin. |
| `description` / `buttonText` | Teks opsional untuk detail dan iklan chapterend. |
| `openMode` | Pilihan. `in_app` dibuka pada TaleMix, sementara `external` tangan off ke sistem. baku ke `in_app`. |

Rasio gambar yang direkomendasikan adalah 5: 7 untuk kategori dan 1: 1 untuk rincian dan iklan chapterend. Rasio yang berbeda adalah center- dipotong. Setiap penempatan membaca hingga lima entri yang valid. Iklan termasuk JSON menggunakan contoh URLs untuk menunjukkan format.

## Aturan contoh

Unduh berkas bundel atau individu JSON dan impor dari manajemen Aturan. Contoh-contoh ini memakai isi demo asli dengan hasil pencarian tetap, sehingga Anda dapat memeriksa arus penuh tanpa akun.

[Semua empat contoh](../../rule_example/all.json) · [Novel](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json) · [Ruas iklan penulis JSON](../../rule_example/rule_ads.json)

Aturan yang bundled menargetkan server demo lokal. Ketika hosting situs ini, atur URL basis publik pada waktu membangun untuk membuat berkas impor yang menunjuk ke fixtures hosted Anda.

## Pembangunan aturan

Mulai dengan indeks manual dan bab lengkap. Topics termasuk field, permintaan, pemilih, JavaScript, pagination, images, authentication, backup host, dan short-drama rekomendasi. Gunakan sampel yang dapat diunduh untuk mempelajari format impor.

[Panduan aturan](../id/rules/README.md)

- [Referensi kolom aturan](../id/rules/01-fields.md)
- [Alamat dan permintaan](../id/rules/02-address-and-request.md)
- [Selektor dan nilai](../id/rules/03-selectors-and-values.md)
- [JavaScript](../id/rules/04-javascript.md)
- [Paginasi dan sesi](../id/rules/05-pagination-and-session.md)
- [Gambar dan transformasi](../id/rules/06-images-and-transforms.md)
- [Contoh aturan lengkap](../id/rules/07-examples.md)
- [Pemecahan masalah](../id/rules/08-troubleshooting.md)
- [Autentikasi aturan v1](../id/rules/09-authentication.md)
- [Host cadangan (backupHosts)](../id/rules/10-backup-hosts.md)
- [Rekomendasi drama pendek](../id/rules/11-short-drama-recommendations.md)

## Menulis aturan dengan agen AI

Seorang agen dapat membaca kemampuan menulis repositori terhadap rancangan dan memeriksa aturan JSON. Jika agen tidak menemukan keterampilan secara otomatis, tanyakan untuk membaca berkas keterampilan secara eksplisit.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Contoh prompt

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

Jalankan validator pada objek aturan biasa JSON, kemudian memverifikasi hasil sebenarnya dalam TaleMix.

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Pernyataan penggunaan

TaleMix jalankan aturan dan menampilkan isi diambil dari sumber mereka. Aturan demo dan iklan penulis menggambarkan format. Penulis aturan bertanggung jawab untuk sumber, promosi, dan konfigurasi yang mereka terbitkan.

## Feedback

Ketika melaporkan masalah, termasuk versi aplikasi, platform, model perangkat, dan langkah-langkah untuk mereproduksinya.

## Tentang repositori ini

repositori ini berisi TaleMix rilis link, cuplikan layar, dokumentasi aturan, dan contoh. Kode aplikasi dipertahankan secara terpisah.
