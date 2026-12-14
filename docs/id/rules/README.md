# Panduan aturan

[Beranda](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

Aturan ini adalah objek JSON. Ini tidak menyimpan konten, tetapi menyimpan metode untuk memperoleh konten: alamat, mode permintaan, daftar node, pilihan, halaman memecah tautan dan dibutuhkan JavaScript.

## Empat tahap dari halaman ke isi

| Tahap | Kolom Alamat | Kolom Daftar | Keluaran Kunci |
| --- | --- | --- | --- |
| Cari | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Ditemukan | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Rekomendasi bermain singkat. | `recommendUrl` | `recommendFeed.list` atau `discoverList` | Produksi, drama dan sumber distribusi |
| Isi | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Teks | `contentUrl` | Tidak ada daerah daftar terpisah | `contentItems` |

Hasil dari fase sebelumnya akan menjadi masukan ke dalam fase selanjutnya:

- Pencarian / penemuan `*Result` biasanya rincian pekerjaan adalah alamat. `itemOpenMode: "directContent"`, atau alamat bab langsung atau sambungan media.
- Fase direktori dapat digunakan untuk alamat ini dalam `chapterUrl`; tinggalkan kosong `chapterUrl` permintaan secara langsung.
- `chapterResult` adalah hasil dari sebuah bab yang dibedah oleh setiap titik bab dan dapat berupa alamat, sebuah ID atau string terstruktur untuk digunakan oleh `contentUrl`.
- `chapterPayload` Data teks asli yang telah kembali dengan respon direktori dapat diekstraksi dari titik bab saat ini.
- Jika `chapterPayload` valid, TaleMix melewati permintaan konten dan mengurainya dengan `contentItems`. Jika tidak, konten diminta melalui `contentUrl`, atau langsung dari `chapterResult` jika kolom itu kosong.

## Tiga jenis ekspresi aturan

### 1. Aturan alamat

mengembalikan URL, atau melewati atau meminta dalam kata-kata `searchUrl`, `chapterUrl`, `contentUrl`.

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

Untuk rincian lebih lanjut. [Aturan permintaan dan alamat](02-address-and-request.md)。

### Aturan untuk mengekstrak elemen

Mengembalikan elemen atau daftar node JSON dalam kolom daftar seperti `searchList`, `discoverList`, `chapterList`.

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Value-mengambil aturan

Mengembalikan teks, atribut, HTML, URL, daftar atau objek terstruktur dalam kata-kata `searchName`, `chapterResult`, `contentItems`.

```text
.title@text
a@href
#content@html
$.data.name
```

Untuk rincian lebih lanjut. [Pemilih & & Nilai](03-selectors-and-values.md)。

## Pemilih relatif terhadap siapa yang mengeksekusi itu.

- `searchList` / `discoverList` / `chapterList` menanggapi implementasi secara keseluruhan.
- `searchName`, `searchAuthor`, `searchResult`, dll., saat ini melakukan `searchList` elemen.
- Bidang `discover*` dijalankan relatif terhadap elemen `discoverList` saat ini.
- `chapterName`, `chapterResult`, `chapterPayload`, `chapterLock`, sebagai lawan dari eksekusi elemen `chapterList` saat ini; `chapterResult` dan `chapterPayload`, setidaknya satu selesai.
- `contentItems` Menanggapi untuk mengeksekusi dalam hubungannya dengan teks, di mana ada `chapterPayload`, dalam kaitannya dengan hasil.
- Pilih nilai `@js:` dalam rantai belakang selectr yang akan dieksekusi secara terpisah untuk setiap nilai dikembalikan pada tahap sebelumnya.

## Rute belajar

- Hanya mulai menulis aturan:[Kamus Ruas](01-fields.md) → [Pemilih](03-selectors-and-values.md) → [Contoh Penuh](07-examples.md)。
- Lagu, podcast, atau buku audio:[Sumber Daya Putar Audio](01-fields.md#audio-playback)。
- Video pendek, pratinjau atau putar penuh:[Rekomendasi bermain singkat.](11-short-drama-recommendations.md)。
- POST, header atau GBK dibutuhkan:[Alamat dan Permintaan](02-address-and-request.md)。
- Menghitung, dekripsi atau perakitan API diperlukan:[Aturan JavaScript](04-javascript.md)。
- Pencarian / katalog / teks tubuh memiliki halaman berikut:[Sesi Istirahat Halaman](05-pagination-and-session.md)。
- Gambar komik perlu direferensikan atau AES mendekripsi:[Gambar dan Transformasi](06-images-and-transforms.md)。
- Ada banyak gambar tempat tidur atau gambar yang berbeda pada halaman yang sama:[Baris foto dan gambar](06-images-and-transforms.md#manga-image-lines)。
- _ Organiser Lain[Galat Sering dan Quest](08-troubleshooting.md)。

## Direkomendasikan dan Kompatibel

Dokumen menggunakan dua label:

- * * * Direkomendasikan * *: Kejelasan dari mesin aturan tipologi saat ini, misalnya, objek terstruktur, objek terstruktur.
- * * Versi lama adalah kompatibel * *: Penulisan disimpan untuk impor aturan lama ESO / Ikan, misalnya. `@headers{...}` gambar akhiran, `searchKey`, `searchPage`. Aturan baru dapat digunakan, tetapi tidak disarankan untuk terus memperluas protokol string ini.


## Masuk dan permintaan akses

Sumber ke login: Baca [Atur konfigurasi otentikasi](09-authentication.md)Aturan baru menggunakan `auth`; situs web kode otentikasi dapat menggunakan `webview` + `cookieMode: "all"` untuk menyatakan operasi mana yang memerlukan login oleh `requiredFor`. Bukti sebenarnya adalah untuk tetap independen pada sisi klien, bab `chapterLock` mempertahankan sintaks asli.


Lihat Konfigurasi Domain Backup [backupHosts: co-location dan pembatasan otentikasi](10-backup-hosts.md)。
