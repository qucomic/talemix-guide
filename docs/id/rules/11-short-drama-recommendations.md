# Rekomendasi drama pendek

Rekomendasi main pendek diterapkan ke aturan video bergerak. Set `contentType: "video"` dan pertahankan `enableDiscover: true` (nilai baku). Jika hanya rekomendasi bermain pendek disediakan oleh sumber, `discoverUrl` dapat dihilangkan dan `enableSearch` ditutup.

## Entri dan interpretasi

- `recommendUrl` Rekomendasi pertama adalah dukungan normal. URL, page break templates, objek aturan permintaan dan alamat `@js:`Objek dapat ditunjuk `method`, `headers` dan `body`.
- Hanya `recommendUrl` terus menggunakan `discover*` untuk mengekstraksi karya, `discoverNextUrl` untuk memuat batch berikutnya, dan `chapter*`, `content*` untuk memperoleh direktori dan sumber bermain. Data utama portal tidak dikonfigurasi `recommendUrl`.
- Pada saat yang sama, `recommendFeed`, permainan singkat merekomendasikan penggunaan peta independen.

| Fields `recommendFeed` | Peran |
| --- | --- |
| `list` | Perlu untuk mengisi daftar ekstrak relatif terhadap seluruh respon yang direkomendasikan. |
| `title` | Nama ruas antarmuka ditentukan oleh pemilih. |
| `id` | Stabilkan pekerjaannya. `url`. dua dikonfigurasi setidaknya satu. |
| `url` | Rincian pekerjaan atau katalog API. Koleksi penuh dapat diakses seperti yang diperlukan dalam hubungannya dengan `chapter*`. |
| `poster` | Pilih sampul untuk mendukung alamat, array alamat, atau objek sumber daya gambar. |
| `media` | Video pendek atau pratinjau yang dapat diputar secara langsung. Beberapa nilai adalah kandidat untuk video yang sama [Sumber Daya Video](01-fields.md#video-resources)。 |
| `episodes` | Sebuah katalog lengkap dari drama yang dipilih berisi `list`, `title`, `id`, `url`, `media` peta. |
| `mediaRole` | Lapisan luar `media` dapat ditata ke `full` ketika video tunggal lengkap. Bahkan jika alamat dan aturan direktori terinci disediakan, sumber daya lapisan luar dimainkan secara langsung. |
| `nextRequest` | Aturan ekstensi opsional untuk menerima respon saat ini dan menghasilkan permintaan berikutnya. |

Tiga alamat sesuai dengan tahapan yang berbeda. Pekerjaan `url` tersedia bagi Katalog `chapter*`, sebuah koleksi tunggal `url` untuk informasi pemutaran `content*`, dan `media` tersedia langsung dari pemain. Alamat relatif didasarkan pada alamat saat ini menanggapi permintaan yang sesuai.

## Video dan kursor tunggal

Berikut ini adalah aturan ilustratif penuh. Alamat antar muka dan pemilih perlu digantikan oleh sumber yang sebenarnya.

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

Hanya video pendek yang menstabilkan IDs dan memutar alamat dapat dihilangkan `url`. Anda dapat menambahkan video lengkap ke halaman rincian. `url` Peta dan Set `"mediaRole": "full"`, halaman terus hanya memutar video penuh.

## Seluruh rangkaian antarmuka

`episodes.list` Daftar putar penuh diambil relatif terhadap pekerjaan saat ini. Lainnya `episodes` ruas diekstrak relatif terhadap satu set. Setidaknya `media` atau `url` per set dimainkan secara langsung di `media`Hanya dalam satu set `url`, lantai atas `contentItems` dikonfigurasi dan dikonfigurasi `contentUrl` Diperlukan untuk mengkonversi permintaan. Disarankan bahwa monoset stabil `id` be mapd untuk mengijinkan set yang sama untuk dipulihkan setelah perubahan alamat putar.

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## Halaman Rincian Kembali Tubuh atau Lengkap

Jika respon yang disarankan hanya berisi pratilik atau bagian dari drama, katalog lengkap yang diperoleh dengan pekerjaan `url` plus yang ada `chapter*` Asumsi berikut adalah rincian API kembalikan entri aktif dengan `videos`, masing-masing yang menunjuk ke satu set pesan API.

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` Ketika Anda meninggalkan ruang untuk meminta pekerjaan `url`. Direktori API perlu dikonversi menggunakan `chapterUrl`Bila Anda tidak memiliki pratinjau, klien mengambil direktori dan memainkan set pertama. Ketika Anda mengkonfigurasi pratilik, direktori dapat dimuat dan dicoba ulang, pratilik dan potongan sebenarnya direkam secara terpisah. Direktori hanya menunjukkan "watch full copy" ketika Anda memiliki satu bagian aktif, dan "watch full play" ditampilkan dalam dua atau lebih episode. Hanya satu sumber main langsung yang disediakan tanpa dua titik masukan.

<a name="recommendation-pagination"></a>
## Rekonsiderasi dan Validasi

- `recommendFeed.nextRequest` Hanya batch pertama yang diminta ketika Anda meninggalkan ruang. Ini dapat mengekstrak set penuh berikutnya alamat dan juga dapat digunakan `@js:` Baca Respon Saat Ini `result`_ Organiser Lain URLor diminta oleh `null`. Sumber yang sama memperbaharui permintaan pertama dan konfigurasi ekstensi dapat ditutupi.HTTP Metode dan tubuh permintaan ditentukan oleh aturan pembaharuan.
- Ketika batch kosong atau seluruh batch diduplikasi, Anda dapat melanjutkan sepanjang kursor selama Anda memiliki permintaan baru. Maksimum dari tiga batch akan dimuat pada suatu waktu dan berulang permintaan akan diperbarui. Setiap kali antarmuka kembali konten acak, juga akan diperlukan untuk membedakan antara permintaan, misalnya, dari kursor atau parameter istirahat halaman yang didukung oleh antar muka.
- Periksa dulu, batch kosong, ulangi kursor, lengkap bagian dari entri dan direktori sesuai permintaan. Verifikasi offline hanya memvalidasi struktur aturan.
