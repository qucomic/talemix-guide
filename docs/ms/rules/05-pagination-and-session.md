# Penomboran halaman dan sesi

Aturan-aturan yang ada empat halaman yang berbeda: istirahat pencarian, istirahat penemuan, tabel bab halaman isi dan istirahat halaman untuk bagian utama dari bab yang sama Mereka tidak persis sama jenis masukan, pemicu dan kondisi berhenti.

## Halaman Pencarian Tembikar

### Mode I: `searchUrl` Ambil sendiri `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` Jika `searchUrl` berisi `$page` atau `searchPage` , mesin akan menilai kembali `searchUrl` ketika pengguna meminta halaman berikutnya.

### Mod Mode 2: Ambil halaman berikutnya dari tanggapan saat ini

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Tanggapan kepada halaman saat ini ketika terlihat seperti CSS / XPath / JSONPath Aturan JS. link relatif adalah `baseUrl` afford sebagai halaman pencarian saat ini:

```html
<a class="next" href="page-2.html">下一页</a>
```

Halaman saat ini adalah `https://example.com/search/index.html` dan halaman berikutnya adalah `https://example.com/search/page-2.html` .

Jika Pemilih mengembalikan nilai ganda, mesin hanya akan menggunakan nilai pertama non-kosong URL . Pemilih harus tepat mengenai halaman berikutnya dan tidak mengenai tautan seperti halaman sebelumnya sekaligus.

♪ The ♪ `@js:` ** Dari * `searchNextUrl` Halaman berikutnya URL Senar woadon seharusnya dikembalikan dan objek yang diminta tidak boleh dikembalikan.

### Mode ketiga: `searchNextUrl` adalah templat

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

Bila tidak terlihat seperti pemilih, lakukan dengan templat alamat.

## Saraf Discovery

Break halaman ditemukan mirip dengan halaman pencarian:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` Kategori Kosong dan Saat Ini URL ♪ Ham ♪ `$page` / `searchPage` / `{{page}}` , mengevaluasi kembali klasifikasi di halaman berikutnya URL。
- Arondisemen `discoverNextUrl` diekstrak dari respon yang ditemukan saat ini ketika pemilihan dilakukan.
- Permintaan halaman pertama yang terstruktur dapat berupa POST , dan halaman berikutnya masih dapat diubah menjadi GET dengan tautan dari halaman.
- ♪ The ♪ `@js:` ** Dari * `discoverNextUrl` Aku harus mengembalikan URL Tak mengembalikan objek yang diminta.

## Kelas-kelas `@js:` ditemukan

`discoverUrl` Ketika dimulai dengan `@js:`Kau akan pertama-tama mengeksekusi JS, kemudian mengubah nilai kembali menjadi daftar kategori, dan kemudian menyelesaikannya dengan lgacy `::`:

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

Pulihkan:

- A string tunggal;
- (a) Daftar tersarang string/objek;
- Objek terstruktur dari permintaan (nilai yang diminta akan disimpan sebagai kategori);
- Klasifikasi tahun `null` menunjukkan bahwa tidak ada klasifikasi.

Tindakan lama yang salah adalah membagi kode sumber dengan `::` sebelum mengeksekusi JS. Klasifikasi saat ini pertama kali memeriksa `@@DiscoverRule:` , kemudian dimulai dengan `@js:` , dan terakhir meninggalkan string warisan.

## Edisi baru menemukan air terjun, `@@DiscoverRule:`.

Hasilkan alamat kombinasi dengan filter multi-baris:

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

- `host`Nama domain yang ditetapkan;
- `rules`: `{name,key,option,value}` *** saat ini dipilih untuk setiap baris;
- `values.筛选键`Pers `key` Untuk membaca nilai baris yang dipilih saat ini, misalnya.
  `values.area`、`values.year`；
- `params`Daftar parameter seperti `key=value`.

Anda juga dapat mengembalikan string URL atau seseorang dengan permintaan `url` / `headers` . Konfigurasi air terjun JSON adalah `rules` , juga kompatibel dengan alias `list` .

Ekspresi arus air fall fall fall dapat menggunakan nomor halaman dinamis secara langsung. Aplikasi akan menjaga ekspresi break page ketika benar-benar mengirim permintaan
Berdasarkan halaman saat ini, halaman GET URL dan POST tubuh dapat secara otomatis diserahkan:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

Ketidaksesuaian halaman berikut didukung:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Algoritma yang terbatas juga mendukung integer, braket dan `+ - * / %` dan tidak memaksakan arbitrari JavaScript .

Sebagai contoh, antarmuka POST JSON dimulai dari 0 dan menggunakan ofset:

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

kombo `discoverNextUrl` ketika dibiarkan kosong, aplikasi saat ini akan digunakan asalkan permintaan kombo berisi ekspresi istirahat halaman
Grup pengelompokan dan penyaringan menghasilkan permintaan lengkap untuk halaman berikutnya. Jika situs web mengembalikan link berikutnya dengan merespon, atau halaman berikutnya
Algoritma-algoritma tidak dapat digambarkan dalam ekspresi nomor halaman dan kemudian diisi pada `discoverNextUrl` ; mereka masih memiliki prioritas yang lebih tinggi ketika mereka tidak kosong.

### Penapis Grup Grup Group Group Group Group

Ketika saluran-saluran tingkat pertama, seperti film, acara TV, animasi, dll, perlu dilayari secara independen, mereka akan berada di lantai atas.
Untuk `rules` dibaca `groups` . setiap subkelompok memiliki sendiri `rules` :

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

Ekspresi pengelompokan mungkin digunakan sebagai tambahan untuk `host` , `rules` , `params` :

- `group.id`Stabilisasi tingkat I saluran saat ini;
- * `group.name` : Tingkat I saluran saat ini menampilkan nama;
- `group.path`Jalur saluran dalam contoh;
- `group.自定义字段`Talian atau medan numerik dalam gugusan objek selain `rules` / `list`.

Ketika situs menggunakan parameter posisi tetap alih-alih parameter pertanyaan, nilai yang dipilih dapat dipilih oleh `values.筛选键`
Kenalan:

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Terapkan untuk menampilkan saluran satu di baris pertama, hanya baris filter dari saluran saat ini, dan menjaga masing-masing satu secara terpisah
Saluran terakhir yang dipilih kombinasi. pengelompokan tunggal asli dari `rules` di tingkat atas terus kompatibel.

## Permainan singkat ini menyarankan pembaruan.

Hanya 2:10 `recommendUrl` dikonfigurasi untuk melanjutkan dengan `discoverNextUrl` , yang dapat menggunakan entri break template ketika kosong . Ketika dikonfigurasi `recommendFeed` , permintaan berikutnya dihasilkan oleh independen `nextRequest` dan hanya permintaan pertama yang dibuat ketika kosong. [Permainan singkat ini menyarankan pembaruan.](11-short-drama-recommendations.md#recommendation-pagination)。

## Katalog Bab Katalog Break Halaman

```json
"chapterNextUrl": ".right>a@href"
```

Proses pemuatan direktori:

1. Halaman 1.
2. Dikaji dan tambahkan halaman sekarang bab dengan segera.
3. Beritahukan UI daftar halaman yang dimuat dan bagian yang sekarang.
4. Use `chapterNextUrl` Untuk menemukan halaman berikutnya dari halaman saat ini.
5. Selama halaman berikutnya tidak kosong dan belum dikunjungi, maka akan dilanjutkan.

** Daftar pasal tidak memiliki batas tetap 20 halaman**. Ini menghentikan siklus dengan mengunjungi koleksi URL dan berat oleh pasal URL .

Jika setiap halaman situs dan halaman di antara halaman-halaman itu kembali dengan " bab terakhir sebelum " , set up:

```json
"chapterSourceOrder": "desc"
```

Aplikasi akan mempertahankan urutan asal dalam pemuatan dan mengubah seluruh direktori ke urutan pembacaan standar baru setelah memuat.
`@css:...@[-1:0]` Kemuliaan revert hanya satu pilihan dalam satu halaman dan tidak menyatakan penertiban ulang silang-halaman direktori yang lengkap.

`chapterNextUrl` Anda juga bisa menjadi sebuah templat alamat:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

Tetapi, jika situs tersebut mengembalikan duplikat dari nomor halaman mana pun ke URL yang berbeda pada halaman terakhir, template `$page` murni tidak secara otomatis tahu kapan akhirnya.Priority diberikan kepada link real Halaman Berikutnya.

♪ Ketika ♪ `chapterNextUrl` Ini adalah... CSS, XPath, JSONPath OR atau ORANG `@js:`, itu merespon tabel saat ini dari isi halaman; link relatif diurai dengan alamat halaman direktori saat ini di `baseUrl`Hanya non-kosong pertama URL α digunakan ketika nilai ganda dikembalikan.

## sebagian teks

Situs Web untuk ” bab dibagi menjadi 1_2.html, 1_3.html”:

Halaman normal memungkinkan Anda untuk membaca halaman berikutnya langsung dari CSS :

```json
"contentNextUrl": "a.next@href"
```

298-JavaScript perlu dinilai berdasarkan teks tautan atau struktur halaman:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS, XPath, JSONPath Dan `@js:` Ketaksamaan semua respon terhadap istirahat teks saat ini. Sambungan relatif diuraikan dengan alamat istirahat halaman saat ini `baseUrl`Å; jika nilai ganda dikembalikan, nilai non-kosong pertama URL Di sini JS `result` Ini adalah... HTML, `baseUrl` ** Halaman saat ini rusak dan ** `page` Nomor halaman yang akan diminta.

Kondisi perlindungan saat ini:

- `contentNextUrl` ♪ Berhenti saat kembali ♪ `null` Bahasa Arab / string kosong;
- Halaman berikutnya URL berhenti bersamaan dengan halaman sekarang URL ;
- Halaman baru `contentItems` untuk berhenti ketika kosong;
- ** Maksimum saat ini dari 20 halaman yang dibaca di bagian utama bab yang sama.** Ini adalah batas perlindungan maksimum untuk bagian utama bab, bukan batas halaman untuk direktori bab.

## Gelung Pecahan Halaman

Cari dan Discovery Stream mencatat tanda tangan yang diminta, yang mencakup metode, URL dan tubuh. Jika halaman berikutnya menghasilkan permintaan yang identik, `paginationCycle` akan dilaporkan daripada percobaan yang tidak terbatas.

Halaman direktori Cogois menghentikan siklus dengan akses ke URL . Pemutusan halaman harus benar-benar membuat alamat halaman berikutnya.

## `result` Dan `lastResult`

Prinsip Pemahaman:

- **** Aturan alamat**: `result` biasanya merupakan hasil dari fase sebelumnya URL .
- *** Aturan parsing**: `result` adalah nilai tunggal dari respon saat ini, node daftar saat ini atau bagian atas rantai.
- 297 `lastResult` Sisakan hasil proses hulu sehingga aturan saat ini walaupun `result` Ubah menjadi HTML / Subnode, alamat hulu masih tersedia.

Sebagai contoh, halaman bab mungkin berisi kedua "baca langsung" konten dan tingkat link berikutnya, dan `contentItems` dapat memilih `result` atau `lastResult` saat ini dari halaman.

## Jurang Sesi JS

- `loadJs` Lundon dilakukan sekali pada sesi awal.
- . Sebelum setiap aturan dilaksanakan, variabel global akan diperbarui.
- Direktori karya dapat dimuat dan tubuh dapat dimuat untuk berbagi sesi alur kerja yang dapat dilihat, sehingga variabel global yang ditetapkan oleh JS dapat digunakan oleh JS selanjutnya.
- Aturan yang berbeda dan proses yang simultan tidak berbagi objek global.
- Sesi akan dihancurkan ketika Anda meninggalkan proses yang bersangkutan. Jangan simpan informasi log masuk permanen dengan variabel global JS. Sesi log masuk harus dikelola oleh sesi Cookie.
