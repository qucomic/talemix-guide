# TaleMix

Baca novel dan manga. perhatikan video. Dengarkan audio. TaleMix membawa pengalaman ini bersama dalam satu aplikasi dengan sumber Anda dapat menambahkan melalui aturan.

[Panduan peraturan](../ms/rules/README.md) · [Contoh-contoh peraturan dalam perumpamaan Yesus](../../rule_example/all.json)

**Bahasa** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Muat turun dan pasang

Pilih rilis yang tersedia untuk perangkat Anda. Impor aturan atau langganan untuk menambah sumber konten.

- **Android** — Pautan muat turun belum tersedia
- **iOS** — Pautan muat turun belum tersedia

### Keperluan waktu kekukudusan

- Android 7.0 atau nanti (API Menginstal sebuah APK Di luar toko mungkin diperlukan izin pemasangan yang diberikan kepada aplikasi yang membuka berkas tersebut.
- iOS 13.0 atau belakangan adalah target pengerahan yang dikonfigurasi. Gunakan link distribusi yang terdaftar untuk rilis ketika salah satu tersedia.

## Tangkapan skrin

| Laman utama | Cari | Drama pendek |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Laman utama"> | <img src="../../screenshots/search.png" width="200" alt="Cari"> | <img src="../../screenshots/shorts.png" width="200" alt="Drama pendek"> |

| Sejarah | Kategori | Pembaca novel |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="Sejarah"> | <img src="../../screenshots/classify.png" width="200" alt="Kategori"> | <img src="../../screenshots/read.png" width="200" alt="Pembaca novel"> |

| Pembaca manga | Pemain video | Muat turun saya |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Pembaca manga"> | <img src="../../screenshots/play.png" width="200" alt="Pemain video"> | <img src="../../screenshots/download.png" width="200" alt="Muat turun saya"> |

## Fitur projek

- Novel baca dan manga, menonton video dan drama pendek, dan mendengarkan musik atau buku audio.
- Peraturan dapat menguraikan rincian, daftar bab, dan isi.
- Konfigurasi pemilih, permintaan, paginasi, dan JavaScript pengolahan dalam JSON .
- Impor sebuah berkas atau langganan ke sebuah koleksi aturan.
- Menggunakan favorit, sejarah, unduhan luring di mana didukung, dan 16 bahasa antar muka.

## Bermula

Open Discover untuk melayari sumber yang diaktifkan, atau gunakan Search untuk mencari judul. Open Setting untuk mengubah bahasa antarmuka atau mengelola aturan dan langganan.

## Penerbitan independenis untuk pengarang aturan

Penulis aturan code dapat mempertahankan sumber, kategori, perilaku pencarian, nama, ikon, langganan, dan promosi opsional. Berbagi langganan URL secara langsung atau sebagai kode QR. TaleMix menjalankan aturan dan menampilkan hasilnya.

### Aliran kerja Penerbitan

1. Tulis dan uji aturanmu, terbitkan JSON mereka ke alamat HTTPS yang bisa dicapai publik.
2. Untuk menambah promosi penulis, ditetapkan `adUrl` ke HTTPS terpisah URL yang mengembalikan objek ad JSON.
3. Tahun TaleMix , tambahkan langganan URL untuk mengimpor peraturannya.
4. Setelah mengubah peraturan, segarkan kembali langganan pada tahun TaleMix untuk mengambil konfigurasi baru.
5. Klien mengambil perubahan saat mengambil data iklan lagi.

> Langganan dan ad URLs terpisah. Gunakan titik akhir JSON untuk `adUrl` , daripada gambar URL itu sendiri.

### Medan iklan penulis author Author

| Ukrainian | Keterangan |
| --- | --- |
| `version` | integer yang dibutuhkan, saat ini `1`. |
| `ads` | Sebuah array kosong berarti tidak ada iklan penulis. |
| `id` | Pengenal tidak kosong yang dibutuhkan, unik dalam respon. |
| `placement` | Gunakan `category_masonry`, `detail_card`, `reader_chapter_end`, atau `video_preroll`. |
| `imageUrl` / `targetUrl` | Iklan gambar menggunakan mutlak HTTPS URLs . |
| `videoUrl` | Keperluan untuk pra-gulung. Gunakan an HTTPS MP4 Klip diputar paling lama 15 detik, dapat dilewatkan setelah 5 detik, dan waktu keluar setelah 10 detik jika pemutaran belum dimulai. |
| `posterUrl` | Gambaran absolutal HTTPS yang dapat dimunculkan sementara pra-gulungan beban. |
| `title` | Diperlukan untuk detail dan bab-end iklan, opsional untuk pra-gulung, tidak digunakan dalam ubin kategori. |
| `description` / `buttonText` | Teks opsional untuk iklan detail dan bab-end. |
| `openMode` | Coaled. `in_app` Keistimewaan dibuka di TaleMix, sementara `external` Lepaskan tangan ke sistem. `in_app`. |

Rasio gambar yang disarankan adalah 5:7 untuk kategori dan 1:1 untuk detail dan iklan akhir bab. Rasio yang berbeda adalah center-cropped. Setiap penempatan dibaca hingga lima entri valid. Iklan yang disertakan JSON menggunakan contoh URLs untuk mendemonstrasikan format.

## Contoh-contoh peraturan dalam perumpamaan Yesus

Muaturun bundel atau berkas JSON individu dan impor dari manajemen Rule. Contoh-contoh ini menggunakan konten demo asli dengan hasil pencarian tetap, sehingga Anda dapat memeriksa aliran penuh tanpa akun.

[Semua empat contoh](../../rule_example/all.json) · [Novel](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Audio](../../rule_example/audio.json) · [Medan iklan penulis author Author JSON](../../rule_example/rule_ads.json)

Aturan yang dibundel menargetkan server demo lokal. Ketika hosting situs ini, set URL basis publik pada waktu build untuk menghasilkan berkas impor yang menunjuk ke fixtures host Anda.

## Pengembangan Aturan olean olean

Mulailah dengan manual lengkap dan indeks babnya. Topik termasuk bidang, permintaan, pemilih, JavaScript , paginasi, gambar, otentikasi, host cadangan, dan rekomendasi short-drama. Gunakan sampel yang dapat diunduh untuk mempelajari format impor.

[Panduan peraturan](../ms/rules/README.md)

- [Rujukan medan peraturan](../ms/rules/01-fields.md)
- [Alamat dan permintaan](../ms/rules/02-address-and-request.md)
- [Pemilih dan nilai](../ms/rules/03-selectors-and-values.md)
- [JavaScript](../ms/rules/04-javascript.md)
- [Penomboran halaman dan sesi](../ms/rules/05-pagination-and-session.md)
- [Imej dan transformasi](../ms/rules/06-images-and-transforms.md)
- [Contoh peraturan lengkap](../ms/rules/07-examples.md)
- [Penyelesaian masalah](../ms/rules/08-troubleshooting.md)
- [Pengesahan peraturan v1](../ms/rules/09-authentication.md)
- [Hos sandaran (backupHosts)](../ms/rules/10-backup-hosts.md)
- [Cadangan drama pendek](../ms/rules/11-short-drama-recommendations.md)

## Menulis aturan dengan agen AI

Seorang agen dogma dapat membaca keterampilan menulis aturan repositori untuk menyusun dan memeriksa aturan JSON. Jika agen tidak menemukan keterampilan secara otomatis, mintalah untuk membaca berkas keterampilan secara eksplisit.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Penyemak Contoh senam

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

\"Lari validator pada objek aturan JSON biasa, maka pastikan hasil sebenarnya di dalam TaleMix .

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Pernyataan penggunaan catatan

TaleMix Aturan dan menampilkan konten yang diambil dari sumber mereka. Aturan demo dan iklan penulis menggambarkan formatnya.

## Umpan Balik

Saat melaporkan suatu masalah, termasuk versi aplikasi, platform, model perangkat, dan langkah-langkah untuk mereproduksinya.Untuk masalah aturan, termasuk tahap gagal dan aturan minimal dengan kredensial apapun dihapus.

## Tambahkan ke repositori

Repositori ini berisi TaleMix link rilis, cuplikan layar, dokumentasi aturan, dan contoh. Kode aplikasi dipertahankan secara terpisah.
