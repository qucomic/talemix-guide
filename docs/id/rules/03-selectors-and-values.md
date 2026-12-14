# Selektor dan nilai

Aturan ekstraksi mendukung CSS, XPath, JSONPath, regular, JavaScript, template, hasil penggabungan dan keluar alternatif. Mesin mengkompilasi seluruh ekspresi, dan tidak hanya melakukan global `split("||")` untuk kode sumber JS.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` mungkin akan dihilangkan. Ketika aturan tidak dimulai dengan `//`, `$.` atau prefix eksplisit lainnya, pengobatan baku adalah CSS.

### Ambil Fields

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
| `@text` | Node teks, baku |
| `@html` | Mengonversi node HTML ke teks yang dapat dibaca menghapus skrip dan campur tangan tag murni |
| `@outerHtml` | Node HTML Asli |
| `@href`、`@src`、`@data-src` | Properti Berkorespondensi |
| `@abs:href` | * * * sintaks yang kompatibel * *: Resolusi saat ini adalah `href` atribut, absolut benar URL standardisasi oleh proses alamat / sumber daya berikutnya |

### Membaca teks langsung

Ketika membedakan teks node sendiri dari generasi mendatang, gunakan yang terlihat `@css:`:

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` mengembalikan teks langsung dari elemen itu sendiri, yang tidak berisi teks sub-elemen.
- `@textNodes` mengembalikan node teks langsung dari elemen; hasil dari beberapa elemen yang cocok bergabung sesuai dengan aturan daftar normal.

### CSS Query Hasil Set Operasi

Hasil tertulis setelah pemilihan CSS lengkap dan sebelum pembaca:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Pilih hasil untuk satu angka, dan angka negatif dihitung di akhir.
- `start:end` adalah kisaran dua-akhir yang dapat ditambahkan ke `step`.
- `!` Excludes dispesifikasikan indeks atau range.
- `[-1:0]` Reorder hasilnya.
- Operasi ini dijalankan untuk hasil pencarian lengkap dan karena itu tidak dapat ditulis sebagai `@css:.group@[1]>a`.

CSS dapat digunakan untuk subselektor relatif:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

Ketika bidang dijalankan relatif terhadap node daftar saat ini, pemilihan dimulai dengan `>` berarti bahwa hanya sub- elemen langsung dari titik saat ini cocok, berarti setara dari `:scope > ...` dalam domain node saat ini:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` meminta untuk setiap keturunan masa depan pada setiap kedalaman dalam titik saat ini `a`.
- `>a@text` Query hanya sub- elemen langsung dari titik saat ini `a`
- Kata depan `>` Ikan relatif relatif CSS ekstensi; antara pemilih `>` Masih normal. CSS subset langsung.

### Node daftar saat ini sendiri membutuhkan nilai

Frasa `searchName`, `discoverName`, `chapterName` dijalankan relatif terhadap node daftar saat ini.
Tulisan ini tergantung pada apakah pemilih daftar telah memilih elemen target.

Ketika node daftar adalah paket luar, elemen internal akan dilanjutkan:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

Daftar Node telah menjadi target `<a>`, secara langsung membaca titik saat ini:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Kompabilitas mesin saat ini `@text`、`@html`、`@outerHtml`、`@href` Tunggu petunjuk. `@` Ini ditulis dalam bahasa Inggris.
Tapi aturan baru yang universal digunakan tanpa memimpin. `@` Ini... `text`、`html`、`outerHtml`、`href`。
Pemimpin `@` digunakan terutama untuk akhiran nilai dalam perangkat seleksi lengkap, misalnya. `a@text`.

### Hipotetis Structural

Mesin aturan mendukung hipotesis struktural yang paling umum dalam peramban:

- Lokasi anak-anak: `:first-child`, `:last-child`, `:only-child`, `:nth-child(...)`, `:nth-last-child(...)`
- Tipe yang sama: `:first-of-type`, `:last-of-type`, `:only-of-type`, `:nth-of-type(...)`, `:nth-last-of-type(...)`
- Eksklusi sederhana: `:not(...)`

`nth-*` Tambahan integer, `odd`, `even` dan standar `An+B` formula:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Posisi oleh Elemen Node, baris istirahat dan teks murni dalam HTML tidak akan mengambil nomor seri; `*-of-type`
Menghitung hanya antara elemen label yang sama pada titik induk yang sama.

Peramban saat ini CSS4 tidak lengkap. `:has(...)`, `:is(...)`, `:where(...)`,
Unsur-unsur munafik seperti `:hover`, `:active`, `:checked` dan `::before` tidak tersedia untuk digunakan dalam selektor-rule.
Kasus-kasus ini harus diganti dengan pemilih nama / atribut kelas stabil, menggunakan JavaScript jika tidak mungkin untuk mengekspresikan mereka.

### Leef versi lama CSS

Simpan impor dari aturan lama:

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

Aturan baru memberikan preferensi ke pemilih standar CSS.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` mungkin diabaikan, dan otomatis diidentifikasi pada awal `//`.

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

Mesin saat ini menghasilkan subset dari XPath yang diperlukan untuk resolusi aturan, yang bukan sebuah mesin W3C XPath lengkap. Dukungan kosong:

- `/` subsumbu, `//` garis keturunan, dan `/html/body/...` jalur absolut;
- `[2]` dan di belakang pengelompokan `(//div)[2]`;
- Atribut seperti `[@id="content"]`, `[@data-type="book"]`;
- Properti termasuk `contains(@class, "item")`;
- Teks berisi `contains(normalize-space(.), "下一章")`;
- `and`, `or` kombinasi dalam istilah;
- `/text()` mengambil teks, `/@href` mengambil properti, `/html()` mengkonversi ke teks yang dapat dibaca, `/only()` menggunakan node inner yang kompatibel untuk membaca.

Jangan menebak bahwa sumbu XPath, fungsi, atau kata kompleks juga dapat bekerja. jika Anda pergi di luar jangkauan di atas, gunakan CSS atau `@js:`, dan verifikasi dengan respon nyata.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` mungkin dihilangkan, prefix tidak sensitif.

Ambil kembali nilai untuk setiap objek JSON dalam daftar:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Nilai reguler

* * Versi lama kompatibel * *: kecocokan regular dapat diperoleh dari teks saat ini dimulai dengan `:`:

```text
:第\d+章
```

Kompleks positif merekomendasikan aturan pengganti atau JSs, yang lebih dapat dibaca.

## Hasil dikombinasikan `&&`

`&&` akan mengimplementasikan semua percabangan dan mengkonsolidasikan hasil:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

Ada dua jenis struktur kartu yang berbeda yang berlaku pada halaman yang sama. Ini bukan "persimpangan" dari CSS, tapi kombinasi dari hasil dari aturan.

## Stagger Merge `%%`

`%%` akan mengambil satu hasil dalam urutan cabang sampai semua cabang habis:

```text
.primary%%.secondary
```

Jika keduanya kembali `[A1, A2]` dan `[B1, B2, B3]` secara terhormat, hasilnya adalah:
`[A1, B1, A2, B2, B3]`Digunakan untuk melestarikan sintaks dari ekspresi terhuyung-huyung Legado, yang tidak setara dengan `&&`.

## Alternatif Kembali `||`

`||` akan mengeksekusi dari kiri ke kanan dan mengembalikan hasil kosong pertama:

```text
.primary-title@text||h1@text||title@text
```

Tidak dalam konflik dengan JS `||`:

```javascript
@js:result.name || "未知名称"
```

Kopiler akan mengidentifikasi pemisah dalam tanda kutip, tanda kurung, objek, array dan kerja rutin dan tidak akan membagi membabi buta.

## Rantai JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Urutan implementasi:

1. `.bookname>a@href` kembali daftar URL pertama.
2. `@js:` eksekusi terpisah untuk masing-masing URL dalam daftar.
3. Setiap JS `result` adalah string tunggal saat ini URL.
4. Nilai kembali dari masing-masing JS bergabung ke dalam daftar akhir.

Jika Anda ingin JS memroses seluruh daftar sekaligus, mulai dengan `@js:`, sebut pemilihan dalam JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

Anda juga dapat melanjutkan untuk memberikan nilai kembali JS ke seorang analis follow- up.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

Urutan eksekusi adalah: JS eksekusi pertama dan kembali string JSON atau objek, maka `@json:$..url`
Ambil semua alamat foto dari nilai kembali ini. Tag pada tahap berikutnya harus terletak di JavaScript lapisan atas; ditulis dalam string,
`@json:` di dalam biasa, objek atau fungsi tidak akan digunakan sebagai pemisah tahap.

## String Template `{{...}}`

```text
作者：{{.author@text}}
```

Nilai daftar multiple dikelompokkan dengan indeks:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

Jika panjang kedua daftar berbeda, hasilnya adalah daftar yang lebih pendek.

## Mengganti `##`

Format:

```text
规则##正则##替换文本##是否只替换第一个
```

Contoh:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- Jangan tulis teks pengganti untuk menghapus kecocokan.
- Paragraf terakhir `true` menunjukkan penggantian hanya yang pertama; `false` atau mengabaikan semua pengganti.
- Ganti teks dalam dukungan dari `$1` dan grup penangkap `${1}`.
- `##` akan dianalisis sebagai tata bahasa atas, dan disarankan untuk diganti dengan JS pada waktu yang sangat kompleks.

Ketika menulis JSON, garis miring negatif dalam aturan reguler melalui konversi JSON yang lain.
`.txtnav@html` dari `dingdianzww.org`:

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON diterjemahkan, positif aktual adalah `dingdianzww\.org`. `@` adalah aturan pemisah Ikan, ditulis langsung
`@` cukup; jangan tulis `\@`, yang bukan konversi hukum JSON.

## Perbedaan antara Daftar dan String

- daftar lapangan.
- Bidang nilai mengembalikan beberapa string.
- Ketika panggilan internal membutuhkan satu string, nilai ganda terhubung dalam dua spasi.
- Jangan mengandalkan JS untuk secara otomatis mengubah objek elemen menjadi JSON. Node HTML yang melintasi batas JS dinyatakan dalam string HTML.
