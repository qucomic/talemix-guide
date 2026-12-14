# Manual peraturan

[Laman utama](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

Aturan tersebut adalah objek JSON. Aturan tersebut tidak menyimpan konten, melainkan menyimpan metode memperoleh konten: alamat, mode permintaan, daftar node, pemilihan medan, break link halaman dan diperlukan JavaScript .

## Empat fase dari halaman ke halaman ke konten

| Phase | Medan Alamat | Medan Daftar | Output Kunci gnome |
| --- | --- | --- | --- |
| Cari | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Ditemui | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Rekomendasi bermain singkat. | `recommendUrl` | `recommendFeed.list` OR atau ORANG `discoverList` | Productions, drama dan sumber distribusi |
| Kandungan | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Teks | `contentUrl` | Tidak ada medan daftar terpisah | `contentItems` |

Hasil dari fase sebelumnya akan dimasukkan ke fase selanjutnya:

- Pencarian/penemuan `*Result` Biasanya rincian pekerjaan adalah alamat. `itemOpenMode: "directContent"` , atau alamat bab langsung atau tautan media.
- Fase direktori dapat digunakan untuk alamat ini pada `chapterUrl` ; tinggalkan kosong `chapterUrl` memintanya secara langsung.
- `chapterResult` Hasil dari bab yang dibedah oleh setiap node bab dan dapat berupa alamat, ID atau string terstruktur untuk digunakan oleh `contentUrl`.
- 238 `chapterPayload` Data teks asli yang telah dikembalikan dengan respon direktori dapat diekstraksi dari node bab saat ini.
- Jika `chapterPayload` sah, TaleMix melangkau permintaan kandungan dan menghuraikannya dengan `contentItems`. Jika tidak, permintaan menggunakan `contentUrl`, atau `chapterResult` secara langsung apabila medan itu kosong.

## Tiga jenis ungkapan aturan

### Hukum Alamat 1.

returns mengembalikan URL, atau lewatkan atau lewati permintaan dalam kata `searchUrl`, `chapterUrl`, `contentUrl`.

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

Untuk rincian lebih lanjut. [Aturan alamat dan permintaan](02-address-and-request.md)。

### Peraturan untuk mengekstrak unsur

Unsur-unsur atau daftar unsur yang dikembalikan JSON Node andek dalam medan daftar seperti `searchList`, `discoverList`, `chapterList`.

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### Peraturan ultimatum Nilai 3.

Kembali teks, atribut, HTML, URL, daftar atau struktur objek dalam kata-kata `searchName`, `chapterResult`, `contentItems`.

```text
.title@text
a@href
#content@html
$.data.name
```

Untuk rincian lebih lanjut. [Nilai Pemilih & & &](03-selectors-and-values.md)。

## Kotor adalah relatif terhadap siapa yang mengeksekusinya.

- implementation`searchList` / `discoverList` / `chapterList` menanggapi implementasi secara keseluruhan.
- `searchName`, `searchAuthor`, `searchResult`, dll, sedang melakukan `searchList` unsur-unsur.
- `discover*` ladang-ladang yang dijalankan relatif terhadap saat ini `discoverList` Element.
- `chapterName`, `chapterResult`, `chapterPayload`, `chapterLock`, berlawanan dengan arus `chapterList` Unsur pelaksana; `chapterResult` Dan `chapterPayload`Setidaknya satu selesai.
- `contentItems` Menanggapi pelaksanaan dalam kaitannya dengan teks; di mana ada `chapterPayload`, dalam kaitannya dengan hasil.
- Pilih nilai `@js:` dalam rantai belakang pemilih untuk dieksekusi secara terpisah untuk setiap nilai yang dikembalikan pada tahap sebelumnya.

## Cara Belajar Belajar Belajar

- Hanya mulai menulis aturan:[Kamus Kamus Kamus Medan](01-fields.md) → [Pemilih](03-selectors-and-values.md) → [Contoh Sepenuhnya](07-examples.md)。
- Lagu, podcast, atau buku audio:[Sumber Daya Main Audio](01-fields.md#audio-playback)。
- Video pendek, preview atau full play:[rekomendasi permainan singkat.](11-short-drama-recommendations.md)。
- POST, header atau GBK Diperlukan:[Alamat dan Permintaan](02-address-and-request.md)。
- Memhitungkan, menyandikan atau API perakitan diperlukan:[JavaScript RANCIS](04-javascript.md)。
- Teks pencarian/katalog/tubuh memiliki halaman berikut:[Sesi Patahan Halaman](05-pagination-and-session.md)。
- Foto-foto komik perlu merujuk atau AES menyandikan:[Gambar dan Penjelmaan](06-images-and-transforms.md)。
- Ada banyak tempat tidur gambar atau gambar yang berbeda pada halaman yang sama:[Gambar dan garis gambar berfoto Komik](06-images-and-transforms.md#manga-image-lines)。
- Kenalan:[Kesalahan dan Quest yang Sering Muncul](08-troubleshooting.md)。

## Disarankan dan Serasi

Dokumen ini menggunakan dua label:

- *** Disarankan**: Kejelasan dari mesin aturan tipologi saat ini, misalnya, objek terstruktur, objek terstruktur.
- *** Versi lama kompatibel **: Tulisan dipertahankan untuk impor aturan lama ESO /Ikan, misalnya `@headers{...}` akhiran gambar, `searchKey` , `searchPage` . Aturan baru dapat digunakan, tetapi tidak disarankan untuk terus memperluas protokol string ini.


## Permintaan daftar masuk dan akses

Sumber untuk log masuk: Baca [Harmonisasi konfigurasi otentikasi](09-authentication.md). Aturan baru menggunakan `auth` ; situs web kode autentikasi dapat menggunakan `webview` + `cookieMode: "all"` untuk menyatakan operasi mana yang memerlukan login oleh `requiredFor` . Bukti sebenarnya adalah untuk menyimpannya secara independen di sisi klien, bab `chapterLock` mempertahankan sintaks asli.


Lihat Konfigurasi Sandar Domain Lihat [backupHosts: co-lokasi dan pembatasan autentikasi](10-backup-hosts.md)。
