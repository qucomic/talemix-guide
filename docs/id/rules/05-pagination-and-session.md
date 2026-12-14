# Paginasi dan sesi

Aturan memiliki empat halaman yang berbeda: istirahat pencarian, istirahat penemuan, tabel bab halaman isi dan istirahat halaman untuk bagian utama dari bab yang sama. Mereka tidak persis sama jenis masukan, memicu dan berhenti kondisi.

## Cari Halaman

### Mode I: `searchUrl` Ambil sendiri `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` Jika `searchUrl` berisi `$page` atau `searchPage`, mesin akan ressess `searchUrl` ketika pengguna meminta halaman berikutnya.

### Mode 2: Ambil halaman selanjutnya dari respon saat ini

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Responds ke halaman saat ini ketika terlihat seperti CSS / XPath / JSONPath / JS. Link relatif adalah `baseUrl` sebagai halaman pencarian saat ini:

```html
<a class="next" href="page-2.html">下一页</a>
```

Halaman saat ini adalah `https://example.com/search/index.html` dan halaman berikutnya adalah `https://example.com/search/page-2.html`.

Jika Selektor mengembalikan beberapa nilai, mesin hanya akan menggunakan bukan pertama kosong URL. Pemilih harus tepat menekan halaman berikutnya dan tidak menekan tautan seperti halaman sebelumnya pada waktu yang sama.

The `@js:` dari `searchNextUrl` milik aturan ekstraksi halaman halaman halaman berikutnya URL string harus dikembalikan dan objek yang diminta tidak boleh dikembalikan.

### Mode tiga: `searchNextUrl` adalah template

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

Ketika tidak terlihat seperti pemilih, lakukan dengan template alamat.

## Page Discovery break

Page break ditemukan mirip dengan halaman pencarian:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` Kosong dan saat ini Kategori URL Ham `$page` / `searchPage` / `{{page}}`, evaluasi klasifikasi pada halaman berikutnya URL
- `discoverNextUrl` diekstrak dari respon yang ditemukan saat pemilihan dilakukan.
- Permintaan halaman pertama terstruktur dapat POST, dan halaman berikutnya masih dapat dikonversi ke GET dengan link dari halaman.
- `@js:` dari `discoverNextUrl` harus kembali string URL dan tidak kembali objek yang diminta.

## Kelas `@js:` ditemukan

`discoverUrl` Ketika dimulai dengan `@js:`, Anda akan pertama kali mengeksekusi JS, kemudian mengubah nilai kembali menjadi daftar kategori, dan kemudian menyelesaikannya dengan lgacy `::`:

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

Izinkan return:

- Sebuah string tunggal;
- (a) Daftar nested dari string / objek;
- (a) obyek yang distruktur dari permintaan (nilai yang diminta akan disimpan sebagai sebuah kategori);
- `null` menunjukkan bahwa tidak ada klasifikasi.

Tindakan lama yang salah adalah memecah kode sumber dengan `::` sebelum mengeksekusi JS. Classififier saat ini pertama kali melakukan pemeriksaan `@@DiscoverRule:`, kemudian dimulai dengan `@js:`, dan terakhir meninggalkan string warisan.

## Edisi baru menemukan air terjun, `@@DiscoverRule:`.

Hasilkan alamat kombinasi dengan filter multi- line:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

Ekspresi alamat air terjun dapat digunakan:

- `host`: Nama domain ruled;
- `rules`: `{name,key,option,value}` saat ini dipilih untuk setiap baris;
- `values.筛选键`: Tekan `key` untuk membaca nilai yang saat ini dipilih dari baris, misalnya.
  `values.area`、`values.year`；
- `params`: Daftar parameter seperti `key=value`.

Anda juga dapat mengembalikan sebuah string dari URL atau seseorang dengan permintaan dari `url` / `headers` konfigurasi air terjun dari JSON adalah `rules`, juga kompatibel dengan alias `list`.

Ekspresi air terjun saat ini dapat menggunakan nomor halaman dinamis secara langsung. Aplikasi akan menjaga ekspresi jeda halaman ketika benar-benar mengirim permintaan
Berdasarkan halaman saat ini, halaman GET URL dan POST tubuh dapat secara otomatis diserahkan:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

Istirahat halaman berikut didukung:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Algoritma terbatas juga mendukung bilangan bulat, kurung dan `+ - * / %` dan tidak berlaku sewenang-wenang JavaScript.

Misalnya, POST JSON antarmuka dimulai dari 0 dan menggunakan offset:

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` ketika kosong kiri, aplikasi saat ini akan digunakan selama permintaan combo berisi sebuah ekspresi jeda halaman
Grup dan grup penyaringan menghasilkan permintaan lengkap untuk halaman berikutnya. Jika situs web mengembalikan tautan berikutnya dengan menanggapi, atau halaman selanjutnya
Algoritma tidak dapat dijelaskan dalam ekspresi nomor halaman dan kemudian diisi dalam `discoverNextUrl`; mereka masih memiliki prioritas yang lebih tinggi ketika mereka tidak kosong.

### Penyaring Grup

Ketika saluran tingkat pertama, seperti film, acara TV, animasi, dll., perlu disaring secara independen, mereka akan berada di lantai atas.
Untuk `rules` baca `groups`Setiap sub kelompok memiliki sendiri `rules`:

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

Ekspresi grup dapat digunakan sebagai tambahan untuk `host`, `rules`, `params`:

- `group.id`: Stabilisasi dari tingkat saat ini saya saluran;
- `group.name`: Tingkat saat ini saya saluran menampilkan nama;
- `group.path`: Jalur saluran pada contoh;
- `group.自定义字段`: String atau bidang numerik dalam cluster objek selain `rules` / `list`.

Ketika situs menggunakan parameter posisi tetap daripada parameter query, nilai yang dipilih dapat dipilih oleh `values.筛选键`
_ Organiser Lain

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Terapkan untuk menampilkan saluran satu pada baris pertama, hanya baris filter dari saluran saat ini, dan menjaga masing-masing secara terpisah
Saluran kombinasi terakhir yang dipilih. Grup tunggal asli `rules` di tingkat atas terus kompatibel.

## Permainan singkat merekomendasikan pembaharuan.

Hanya `recommendUrl` yang dikonfigurasi untuk melanjutkan dengan `discoverNextUrl`, yang dapat menggunakan template istirahat entri ketika kosong. Ketika dikonfigurasi `recommendFeed`, permintaan berikutnya dihasilkan oleh independen `nextRequest` dan hanya permintaan pertama yang dibuat ketika kosong. [Permainan singkat merekomendasikan pembaharuan.](11-short-drama-recommendations.md#recommendation-pagination)。

## Bab Katalog Halaman Break

```json
"chapterNextUrl": ".right>a@href"
```

Proses memuat direktori:

1. Halaman 1.
2. Parsing dan menambahkan bab halaman saat ini segera.
3. Beritahu UI dari daftar halaman yang dimuat dan bagian saat ini.
4. Gunakan `chapterNextUrl` untuk menemukan halaman berikutnya dari halaman saat ini.
5. Selama halaman berikutnya tidak kosong dan belum dikunjungi, halaman itu akan terus berjalan.

* * Daftar bab tidak memiliki batas tetap dari 20 halaman * * Ini menghentikan siklus dengan mengunjungi koleksi URL dan berat oleh bab URL.

Jika setiap halaman situs dan antara halaman kembali oleh "bab terakhir sebelum", mengatur:

```json
"chapterSourceOrder": "desc"
```

Aplikasi akan mempertahankan urutan asal dalam pemuatan dan mengubah seluruh direktori ke urutan pembacaan standar baru setelah memuat.
`@css:...@[-1:0]` Reverts hanya satu pilihan dalam satu halaman dan tidak mengungkapkan lengkap lintas halaman reorder dari direktori.

`chapterNextUrl` juga dapat berupa template alamat:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

Tapi jika situs ini kembali duplikat dari nomor halaman ke URL yang berbeda pada halaman terakhir, template murni `$page` tidak secara otomatis tahu kapan berakhir. Prioritas diberikan ke link "Next Page" yang sebenarnya.

Ketika `chapterNextUrl` adalah CSS, XPath, JSONPath atau `@js:`, ia menanggapi tabel isi sekarang; tautan relatif diurai dengan alamat halaman direktori saat ini di `baseUrl`. Hanya bukan yang pertama yang kosong URL digunakan ketika nilai-nilai dikembalikan.

## Bagian dari teks

Situs web untuk baba dibagi menjadi 1 _ 2.html, 1 _ 3.html:

Halaman normal memungkinkan Anda untuk membaca halaman berikutnya langsung dari CSS:

```json
"contentNextUrl": "a.next@href"
```

JavaScript perlu dinilai sesuai dengan struktur link atau halaman:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS, XPath, JSONPath dan `@js:` semua menanggapi istirahat teks saat ini. Link relatif diuraikan dengan alamat istirahat halaman saat ini `baseUrl`; jika nilai multiple dikembalikan, nilai pertama tidak kosong URL Digunakan disini JS `result` adalah HTML, `baseUrl` adalah istirahat halaman saat ini dan `page` adalah jumlah halaman yang diminta.

Kondisi perlindungan saat ini:

- `contentNextUrl` Berhenti ketika kembali `null` / string kosong;
- Halaman berikutnya URL berhenti pada saat yang sama dengan halaman saat ini URL;
- Halaman baru `contentItems` untuk berhenti ketika kosong;
- * * Maksimum saat ini dari 20 halaman dibaca dalam bagian utama dari bab yang sama. * * Ini adalah batas maksimum perlindungan untuk bagian utama bab, bukan batas halaman untuk direktori bab.

## Halaman Break Looping

Pencarian dan Discovery Stream mencatat tanda tangan yang diminta, yang termasuk metode, URL dan tubuh. Jika halaman berikutnya menghasilkan permintaan identik, `paginationCycle` akan dilaporkan sebagai ganti percobaan yang tak terbatas.

Halaman direktori menghentikan siklus dengan akses ke URL. Page break harus benar-benar membuat alamat halaman berikutnya.

## `result` dan `lastResult`

Prinsip Memahami:

- Aturan Alamat: `result` biasanya hasil dari fase URL sebelumnya.
- * * Peraturan Parsing * *: `result` adalah nilai tunggal dari respon saat ini, node daftar saat ini atau puncak rantai.
- `lastResult` Retain upstream hasil proses sehingga aturan saat ini bahkan jika `result` Ubah ke HTML / Subnode, alamat upstream masih tersedia.

Sebagai contoh, halaman bab mungkin berisi baik "baca segera" konten dan tingkat berikutnya dari link, dan `contentItems` dapat memilih saat ini `result` atau `lastResult` dari halaman.

## JS Rentang Sesi

- `loadJs` dilakukan sekali pada sesi awal.
- Sebelum setiap aturan diimplementasikan, variabel global akan diperbarui.
- Sebuah direktori karya dapat dimuat dan tubuh dapat dimuat untuk berbagi sesi alur kerja yang terlihat, sehingga variabel global yang ditetapkan oleh JS dapat digunakan oleh JS selanjutnya.
- Berbeda aturan dan proses simultan tidak berbagi objek global.
- Sesi ini akan dihancurkan ketika Anda meninggalkan proses yang berhubungan. Jangan simpan informasi login permanen dengan variabel global JS. Sesi log masuk seharusnya dikelola oleh sesi Cookie.
