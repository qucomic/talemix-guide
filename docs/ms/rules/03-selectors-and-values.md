# Pemilih dan nilai

Aturan ekstraksi WASHO mendukung CSS , XPath , JSONPath , regular, JavaScript , template, result gabung dan alternatif keluar . Mesin menyusun seluruh ekspresi, dan tidak hanya melakukan global `split("||")` untuk kode sumber JS.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` Mungkin diabaikan. Ketika aturan tidak dimulai dengan `//`, `$.` Prefiks eksplisit lainnya, pengobatan bakunya adalah CSS.

### Lapangan Pengambilan

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| Postfix | Hasil |
| --- | --- |
| `@text` | Teks Node , baku |
| `@html` | Node HTML yang ditukarkan dengan readable text membuang skrip dan interferensi tag murni |
| `@outerHtml` | Node asli Node HTML |
| `@href`、`@src`、`@data-src` | Sifat - Sifat yang Berkoresponen |
| `@abs:href` | *****compatible syntax***: Resolusi saat ini adalah `href` atribut, absolut sejati URL distandarkan oleh proses alamat/resource selanjutnya |

### Pembacaan teks langsung

Bila membedakan teks node sendiri dari generasi mendatang, gunakan yang terlihat `@css:` :

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- 2:10-`@ownText` mengembalikan teks langsung unsur itu sendiri, yang tidak memuat teks sub-selir.
- 297 `@textNodes` mengembalikan nodal teks langsung unsur; hasil dari unsur pencocokan berganda digabung sesuai dengan peraturan daftar normal.

### CSS Hasil Query Set Operasi

Set hasil karya ditulis setelah pemilih lengkap CSS dan sebelum pembaca:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Pilih hasil untuk nomor tunggal, dan angka negatif dihitung di akhir.
- Vagina `start:end` adalah rentang dua-ujung yang dapat ditambahkan ke `step` .
- UINDO `!` Menyalahkan indeks atau jangkauan yang dinyatakan.
- `[-1:0]` . . . . . .
- Operasi ini dilaksanakan untuk hasil pertanyaan yang lengkap dan oleh karena itu tidak dapat ditulis sebagai `@css:.group@[1]>a` .

298 CSS dapat digunakan untuk subselector relatif:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

Ketika bidang-bidang yang dijalankan relatif terhadap node daftar saat ini, pemilihan dimulai dengan `>` yang berarti hanya sub-telemen langsung dari node saat ini yang dipadankan, yang berarti setara dengan `:scope > ...` dalam domain node saat ini:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- Dan `a@text` meminta keturunan masa depan pada kedalaman apapun di dalam titik `a` saat ini.
- `>a@text` Kueri hanya sub-telemen langsung dari node saat ini `a` 。
- Kata Foreword `>` Ikan relatif CSS ekstensi; antara pemilih `>` Masih normal. CSS Direct subset.

### Node daftar saat ini sendiri mengambil nilai

Frasa-frasa `searchName` , `discoverName` , `chapterName` dilaksanakan relatif terhadap node daftar saat ini.
Penulisan tergantung pada apakah pemilih daftar telah memilih elemen target.

Ketika node daftar adalah pengepakan luar, elemen internal harus dilanjutkan:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

Daftar Node lemadon sudah menjadi target `<a>` , langsung baca node saat ini:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Keserasian mesin keserasian keserasian keserasian keserasian mesin keserasian keserasian keserasian keserasian keserasian keserasian keserasian keserasian keserasian keserasian mesin keserasian keserasian keserasian mesin keserasian `@text` 、 `@html` 、 `@outerHtml` 、 `@href` Tunggu timah. `@` Tulisan ini ditulis dalam bahasa Inggris.
Tapi aturan yang baru digunakan secara seragam tanpa memimpin. `@` Ini... `text`  `html`  `outerHtml`  `href`
Luah `@` digunakan terutama untuk nilai akhiran dalam perangkat seleksi lengkap, misalnya `a@text` .

### Hipotesis Struktural

Mesin aturan mendukung hipotesis struktural paling umum dalam peramban:

- Lokasi anak-anak: `:first-child`, `:last-child`, `:only-child`, `:nth-child(...)`, `:nth-last-child(...)`
- Jenis yang sama: `:first-of-type`, `:last-of-type`, `:only-of-type`, `:nth-of-type(...)`, `:nth-last-of-type(...)`
- Eksklusi Sederhana: `:not(...)`

`nth-*` Sogines mendukung integer, `odd`, `even` Kepiawaian dan standar `An+B` Rumusan-rumusan Fizikal:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Posisi oleh Element Node, baris istirahat dan teks murni dalam HTML tidak akan mengambil nomor seri; `*-of-type`
Counts hanya di antara elemen label yang sama pada titik induk yang sama.

Pelayar saat ini CSS4 Tidak selesai. `:has(...)`, `:is(...)`, `:where(...)`,
Unsur-unsur hipokrisis seperti `:hover` , `:active` , `:checked` dan `::before` tidak tersedia untuk digunakan dalam aturan-pemilih.
Kasus-kasus ini harus diganti dengan pemilih nama/ atribut kelas yang stabil, menggunakan JavaScript jika tidak memungkinkan untuk mengungkapkannya.

### Versi lama CSS Brief

Simpan untuk impor aturan lama:

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

Hukum baru memberikan preferensi kepada pemilih standar CSS.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` Mungkin diabaikan, dan diidentifikasi secara otomatis di awal `//`.

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

Mesin saat ini menghasilkan subset XPath yang diperlukan untuk resolusi aturan, yang bukan mesin W3C XPath lengkap.

- `/` Sub-axisasi, `//` kapak keturunan, dan `/html/body/...` jalur absolut;
- `[2]` Kemurtadan dan di balik pengelompokan `(//div)[2]`;
- Atribut seperti `[@id="content"]` , `[@data-type="book"]` ;
- Ciri-ciri Ciri-ciri Ciri-ciri antara lain: `contains(@class, "item")` ;
- Teks mengandung `contains(normalize-space(.), "下一章")` ;
- `and` , `or` kombinasi dalam istilah;
- UDANG `/text()` mengambil teks, `/@href` mengambil properti, `/html()` mengubah ke teks yang dapat dibaca, `/only()` menggunakan pembacaan node dalam yang kompatibel.

Jangan andaikan bahwa setiap sumbu XPath, fungsi atau kata kompleks dapat juga bekerja. Jika anda melampaui jangkauan di atas, gunakan CSS atau `@js:` sebagai gantinya, dan periksa dengan respon yang nyata.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` Mungkin diabaikan, awalan tidak sensitif.

Nilai pengambilan ulang untuk setiap JSON objek dalam daftar:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Nilai Regular

** Versi lama kompatibel***: padanan biasa dapat diperoleh dari teks saat ini mulai dari `:` :

```text
:第\d+章
```

Positif yang kompleks menyarankan aturan penggantian atau JSs , yang lebih mudah dibaca.

## Hasil Hasil Hasil Hasil gabungan `&&`

`&&` \"Piala\" akan \"memperbolehkan\" semua cabang dan mengkonsolidasikan hasilnya:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

Ada dua jenis struktur kartu yang berbeda yang berlaku pada halaman yang sama. Ini bukan sebuah "intersection" dari CSS , tetapi kombinasi dari hasil dari aturan.

## Cantuman Bauger `%%`

`%%` Akan diambil satu hasil dalam urutan cabang sampai semua cabang habis:

```text
.primary%%.secondary
```

Jika keduanya mengembalikan `[A1, A2]` dan `[B1, B2, B3]` masing-masing, hasilnya adalah:
`[A1, B1, A2, B2, B3]`Ini digunakan untuk menjaga sintaks ekspresi Legado terhuyung-huyung, yang tidak setara dengan `&&`.

## Alternatif Kembali `||`

WAKTU `||` akan mengeksekusi dari kiri ke kanan dan mengembalikan hasil non-kosong pertama:

```text
.primary-title@text||h1@text||title@text
```

Tidak bertentangan dengan JS `||` :

```javascript
@js:result.name || "未知名称"
```

Pengkompilator akan mengidentifikasi pemisah dalam tanda petikan, tanda kurung, objek, array dan internal biasa dan tidak akan membabi buta.

## Chain JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Urutan implementasinya:

1. 2 799 `.bookname>a@href` mengembalikan daftar URL terlebih dahulu.
2. `@js:` Pengikuan dilakukan secara terpisah untuk masing-masing URL Di dalam daftar.
3. Tiap-tiap JS `result` adalah rangkaian single URL saat ini.
4. Nilai kembali setiap JS digabung ke dalam daftar akhir.

Jika Anda ingin JS untuk memproses seluruh daftar sekaligus, mulai dengan `@js:` , sebut pemilihan dalam JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

Anda juga dapat terus memberikan nilai kembali JS kepada analis tindak lanjut.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

Urutan eksekusi adalah: JS dilakukan pertama dan mengembalikan string atau objek JSON, kemudian `@json:$..url`
Ambil semua alamat foto dari nilai kembalian ini. tag pada tahap selanjutnya harus terletak pada JavaScript lapisan atas; ditulis dalam string,
object `@json:` di dalam reguler, objek atau fungsi tidak akan digunakan sebagai pemisah tahap.

## Templat String Baru `{{...}}`

```text
作者：{{.author@text}}
```

Nilai daftar multiple nilai dikelompokkan berdasarkan indeks:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

Jika panjang dari kedua daftar berbeda, hasilnya adalah daftar yang lebih pendek.

## Menggantikan `##`

Format

```text
规则##正则##替换文本##是否只替换第一个
```

Contoh Contoh:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- Jangan tulis teks pengganti untuk menghapus pertandingan.
- Paragraf terakhir `true` menunjukkan penggantian hanya yang pertama; `false` atau mengabaikan semua penggantian.
- Meganti teks dalam mendukung `$1` dan `${1}` kelompok tangkap.
- Andifine `##` akan dianalisis sebagai gramatika atas, dan disarankan untuk diganti dengan JS pada waktu yang sangat kompleks.

Ketika menulis JSON , slash negatif dalam aturan reguler melalui konversi JSON lain . Sebagai contoh, penyaringan
`.txtnav@html` Kehabisan `dingdianzww.org`:

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON Didekode, positif sebenarnya adalah `dingdianzww\.org`. `@` [ thekankankankankankankankankankankankankan Ikankankankankankankankankankankankankankankankankankankankankankankankankankankankankankankankan I I I I I I I I I I I I I I I I I I I Ikankankankankan I I I I I Ikankankan I I Ikan I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I, Ikankankankankan I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I
`@` sudah cukup; jangan tulis `\@`, yang bukan konversi hukum JSON.

## Perbezaan antara Daftar dan Rentetan

- lapangan daftar.
- lapangan nilainya mengembalikan banyak string.
- Ketika panggilan internal membutuhkan string tunggal, nilai multiple terhubung dalam dua spasi.
- Jangan bergantung pada JS untuk secara otomatis mengubah elemen objek menjadi JSON . Node HTML yang melintasi batas JS dinyatakan dalam string HTML .
