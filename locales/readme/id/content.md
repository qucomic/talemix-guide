### Kebutuhan waktu-jalan

- Android 7.0 atau later (API 24). Memasang APK di luar toko mungkin memerlukan izin instalasi ke aplikasi yang membuka berkas.
- iOS 13.0 atau kemudian adalah konfigurasi target penyebaran. Gunakan link distribusi terdaftar untuk rilis ketika salah satu tersedia.

## Fitur projek

- Baca novel dan manga, menonton video dan drama pendek, dan mendengarkan musik atau buku audio.
- Temukan dan cari isi melalui aturan. Aturan dapat mengurai rincian, daftar bab, dan isi.
- Atur pemilih, permintaan, paginasi, dan JavaScript pemrosesan di JSON.
- Impor berkas atau langganan ke koleksi aturan. Penulis aturan dapat mempertahankan koleksi mereka secara mandiri.
- Gunakan favorit, sejarah, unduhan luring dimana didukung, dan 16 bahasa antar muka.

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

## Pembangunan aturan

Mulai dengan indeks manual dan bab lengkap. Topics termasuk field, permintaan, pemilih, JavaScript, pagination, images, authentication, backup host, dan short-drama rekomendasi. Gunakan sampel yang dapat diunduh untuk mempelajari format impor.

## Menulis aturan dengan agen AI

Seorang agen dapat membaca kemampuan menulis repositori terhadap rancangan dan memeriksa aturan JSON. Jika agen tidak menemukan keterampilan secara otomatis, tanyakan untuk membaca berkas keterampilan secara eksplisit.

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
