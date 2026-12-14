# Cadangan drama pendek

rekomendasi main pendek undure berlaku untuk aturan video mobile . Set `contentType: "video"` dan retain `enableDiscover: true` (nilai baku). Jika hanya rekomendasi bermain pendek disediakan oleh sumber, `discoverUrl` dapat diabaikan dan `enableSearch` ditutup.

## Kemasukan dan interpretasi

- `recommendUrl` Dia adalah rekomendasi pertama, mendukung normal. URL, template break halaman, objek aturan permintaan dan alamat `@js:`Objeknya bisa ditentukan. `method`, `headers` Dan `body`.
- Hanya `recommendUrl` ♪ terus digunakan ♪ `discover*` (Untuk mencari) atau mencari (pekerjaan-pekerjaan) atau pekerjaan-pekerjaan lainnya. `discoverNextUrl` Untuk mengisi ke dalamnya, dan... `chapter*`, `content*` '%s' untuk memperoleh direktori dan sumber main. Katalog default tidak dikonfigur `recommendUrl`.
- Pada saat yang sama, `recommendFeed`, permainan pendek merekomendasikan penggunaan peta independen.

| `recommendFeed` Medan | Peranan |
| --- | --- |
| `list` | Hal ini diperlukan untuk mengisi daftar ekstrak relatif terhadap seluruh respon yang disarankan. |
| `title` | Nama lapangan antarmuka antarmuka pengguna ditentukan oleh pemilih. |
| `id` | Menstabilkan pekerjaan, `url`, keduanya dikonfigurasi setidaknya satu. |
| `url` | Detail karya atau katalog API . Koleksi lengkap dapat diakses seperlunya dengan `chapter*` . |
| `poster` | Pilih sampul untuk mendukung alamat, array alamat atau objek sumber gambar. |
| `media` | Video pendek atau pratayang yang dapat dimainkan secara langsung. Banyak nilai adalah kandidat untuk video yang sama [Sumber Daya Video Android](01-fields.md#video-resources)。 |
| `episodes` | Sebuah katalog penuh dari naskah yang dipilih berisi `list` , `title` , `id` , `url` , `media` peta. |
| `mediaRole` | lapisan luar `media` dapat ditetapkan ke `full` ketika sudah menjadi video tunggal yang lengkap.Meskipun alamat dan aturan direktori yang rinci disediakan, sumber daya lapisan luar dimainkan secara langsung. |
| `nextRequest` | Aturan ekstensi opsional untuk menerima respon saat ini dan menghasilkan permintaan berikutnya. |

Ketiga alamat tersebut sesuai dengan tahapan yang berbeda. Karya `url` tersedia untuk Katalog `chapter*` , koleksi tunggal `url` untuk informasi pemutaran `content*` , dan `media` tersedia langsung dari pemain . Alamat relatif didasarkan pada alamat saat ini menanggapi permintaan yang bersangkutan.

## Video tunggal dan kursor

Berikut ini adalah aturan penelusuran penuh. alamat antarmuka dan pemilih perlu diganti dengan sumber yang sebenarnya.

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

Hanya video pendek yang menstabilkan IDs dan alamat main yang dapat diabaikan `url` . Anda dapat menambahkan video lengkap ke halaman detail. `url` Peta dan Set `"mediaRole": "full"` , halaman terus memutar hanya video penuh.

## Seluruh set antarmuka

`episodes.list` Daftar permainan penuh diambil relatif dari pekerjaan saat ini. `episodes` Ladang - ladang diekstrak relatif terhadap satu set. `media` OR atau ORANG `url` per set dimainkan secara langsung di `media`Hanya dalam satu set `url`, lantai atas `contentItems` dikonfigurasi dan dikonfigurasi `contentUrl` Disarankan agar monoset stabil `id` Nama itu akan dipetakan untuk membiarkan set yang sama dikembalikan setelah perubahan alamat main.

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

## Halaman Detail Detail Mengembalikan Body atau Set Penuh

Jika tanggapan yang disarankan hanya berisi pratilik atau bagian dari pementasan, katalog lengkap diperoleh dengan karya `url` ditambah ruas `chapter*` yang ada. Asumsi berikut adalah bahwa rincian API mengembalikan entri aktif dengan `videos` , yang masing-masing menunjuk ke satu set pesan API .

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

`chapterUrl` Ketika Anda meninggalkan ruang untuk meminta pekerjaan `url`Direktori API kebutuhan untuk dikonversi menggunakan `chapterUrl`. Bila Anda tidak memiliki pratinjau, klien mengambil direktori dan memainkan set pertama. Ketika Anda mengatur pratinjau, direktori dapat dimuat secara independen dan dicoba ulang, preview dan perkembangan potongan sebenarnya direkam secara terpisah. Direktori hanya menampilkan  "watch full copy" ketika Anda memiliki satu potongan aktif, dan  "watch full play" ditampilkan dalam dua atau lebih episode. Hanya satu sumber main langsung penuh yang disediakan tanpa dua titik masuk.

<a name="recommendation-pagination"></a>
## Rekonsiderasi dan Validasi

- `recommendFeed.nextRequest` Hanya kelompok pertama yang diminta ketika Anda meninggalkan ruang. Ini dapat mengekstrak set penuh alamat berikutnya dan juga dapat digunakan `@js:` Sambutan Saat Ini Membaca Lele `result`Kenalan: URLor diminta oleh `null`Sumber yang sama memperbarui permintaan pertama dan konfigurasi ekstensi dapat dicakup.HTTP Metode dan badan permohonan ditentukan dengan aturan pembaharuan.
- Ketika batch kosong atau seluruh batch digandakan, anda dapat melanjutkan sepanjang kursor selama anda memiliki permintaan baru. Maksimum tiga batch akan dimuat pada suatu waktu dan permintaan berulang akan diperbaharui. Setiap kali antarmuka mengembalikan konten acak, juga diperlukan untuk membedakan antara permintaan, misalnya, dari parameter istirahat kursor atau halaman yang didukung oleh antarmuka.
- Mengecek stabilitas ID kerja, ID buku permainan dan link dalam respon aktual. Periksa kelompok yang pertama, kosong, ulangi kursor, potongan lengkap entri dan direktori yang diminta. Verifikasi offline hanya memvalidasi struktur aturan.
