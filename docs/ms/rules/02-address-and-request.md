# Alamat dan permintaan

Aturan alamat digunakan dalam `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` Tugasnya bukan hanya untuk kembali ke URL, tetapi juga untuk menggambarkan metode, header, tubuh dan kode.

## Templat Normal URL

Alamat yang paling sederhana adalah string:

```text
/search?q=$keyword&page=$page
```

Variabel templat yang didukung:

| Disarankan | Keserasian | Arti |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Kata Pencarian |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Nomor halaman saat ini, dimulai dengan 1 |
| `$pageSize` | `${pageSize}` | Konteks ukuran Halaman, aliran aturan saat ini biasanya 20 |
| `$result` | `${result}` | Hasil hulu sungai, misalnya, rincian atau alamat bab |
| `$lastResult` | `${lastResult}` | Templat alamat ISO sesuai dengan hasil huluan |
| `$host` | `${host}`、`{{host}}` | RANCIS `host` |
| `$baseUrl` | `${baseUrl}` | Alamat Halaman Saat Ini |

Templat ini hanya diganti sekali. Jika `keyword` adalah string `$page` , itu tidak akan diganti sebagai variabel nomor halaman.

### Relatif URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` Xerdon menghurai nama domain saat ini.
- `../page/2.html` Diurai relatif terhadap direktori halaman saat ini.
- `//cdn...` Ini adalah alamat relatif protokol, dan sumber daya fotografi akan disatukan sesuai dengan HTTPS; alamat halaman menyarankan teks lengkap `https://`.

## Objek Yang Diminta Struktur

***Disarankan **Disarankan untuk kembali ke objek ketika POST , header atau kode diperlukan:

```javascript
@js:
(() => {
  return {
    url: "/api/search",
    method: "post",
    headers: {
      "Referer": host,
      "X-Requested-With": "XMLHttpRequest"
    },
    body: {
      keyword: keyword,
      page: page
    },
    requestEncoding: "utf-8",
    responseEncoding: "utf-8"
  };
})()
```

| Ciri-ciri %s | Jenis | Anotasi |
| --- | --- | --- |
| `url` | ♪ ♪ ♪ String | Ini bisa jadi relatif URL. |
| `method` | ♪ ♪ ♪ String | Baku `GET` , yang dikonversi ke huruf besar . |
| `headers` | Subjek | Nilai kunci akan diubah menjadi string, dan nama header akan ditangani oleh case-by-case. |
| `body` | (Inggris) Spring/Object/ List/ JSON | Badan permintaan. String dikirim dengan teks, nilai lain digunakan sebagai pelestarian Data JSON. |
| `requestEncoding` | ♪ ♪ ♪ String | URLPengkodean Permintaan / Permintaan, Dukungan UTFAnd... GBK Seria. |
| `encoding` | ♪ ♪ ♪ String | *** Versi lama kompatibel **: `requestEncoding` aliases, yang tidak berjumlah sebuah response decode. |
| `responseEncoding` | ♪ ♪ ♪ String | Tanggapan yang dipaksakan terhadap kode teks, misalnya `gbk`. |
| `skip` | ♪ ♪ Bool ♪ | that`true` menunjukkan bahwa permintaan saat ini telah dilewati secara signifikan. |

298 JavaScript kembali string URL atau objek tidak lagi diganti dengan `$page` / `${keyword}` template. String template harus digunakan secara langsung di JS untuk menghitung:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Statik JSON Objek yang diminta

Tidak perlu JavaScript atau tuliskan string JSON di bidang alamat:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

Statistik JSON akan dikembalikan ke pengganti template legasi eksekutif; JS mengembalikan objek.

## Permintaan Skip Tanpa Nama

Nilai-nilai kembali berikut menciptakan permintaan "lompat":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

Aturan kosong `""` tidak berarti sama persis dengan mengembalikan `null` : sebuah medan kosong biasanya berarti sebuah alamat baku menggunakan proses; sebuah aturan yang terlihat `null` berarti bahwa sebuah permintaan tidak dikirim.

## Permintaan dan tanggapan untuk GBK

```javascript
@js:
({
  url: `/search.php?key=${keyword}`,
  method: "post",
  body: { searchkey: keyword },
  requestEncoding: "gbk",
  responseEncoding: "gbk"
})
```

- `requestEncoding: "gbk"` Bahasa Cina URL parameter dan permintaan pengkodean.
- Bodi objek dibawah GBK akan dikirim oleh `application/x-www-form-urlencoded; charset=gbk`.
- Xacher `responseEncoding: "gbk"` digunakan untuk menanggapi decoding. Aplikasi yang tidak diisi mengacu pada HTTP set karakter, HTML / XML set karakter deklarasi, UTF - 8 validitas, percobaan terakhir GBK .
- *** Versi lama `encoding: "gbk"` hanya memetakan kode permintaan**. Jika respon harus juga GBK , tulis `responseEncoding` dengan jelas.

<a name="webview-mode"></a>
## WebView Mode

Aturan peringkat atas:

```json
"fetchMode": "webview"
```

Mode ini menggunakan sesi peramban visual untuk memuat halaman dan kembali ke rendering HTMLThat's apa yang saya butuhkan. JavaScript Rendering, Login Cookie atau Site Validation GET page.

Ikatan:

- Hanya navigasi GET yang didukung.
- Tidak dapat menyimpan folder: %s
- Tidak menyelinap kembali ke HTTP ketika WebView tidak dapat menyatakan POST karena akan kehilangan sesi browser yang divalidasi.
- Jangan tulis `@webview:`Penilai alamat saat ini secara tegas menolak awalan `@webview:`, `@web:`, `@http:` Dan `@hetu:`.

## Sesi Cuki & Log Masuk

- 2011=321 HTTP merespon `Set-Cookie` akan memasuki sesi aturan.
- Cookie dipisahkan dengan aturan, nama domain, jalur dan aman dan tidak mengirim nama domain yang tidak terkait.
- WebView Sesi-Sessionis akan tetap menyimpan kuki peramban dan status autentikasinya.
- HANCHA `http.*` di JS juga melewati tingkat permintaan terkontrol yang sama dan bukan merupakan jaringan tidak aktif yang independen.

<a name="javascript-requests"></a>
## Permintaan Pusat JS

```javascript
const text = await http.get("/api/list");
const posted = await http.post("/api/search", { q: keyword }, {
  "X-Requested-With": "XMLHttpRequest"
});
const response = await http.request({
  url: "/api/detail",
  method: "GET",
  headers: { "Referer": host },
  encoding: "gbk"
});
```

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` 2) mengembalikan teks balasan.
- `http.request(options)` returns mengembalikan `{status, url, headers, body, bytes}`.
- `httpByte(url, headers)` 2) mengembalikan array byte. Aturan standar tidak menggunakannya untuk memproses gambar. Dekripsi gambar seharusnya digunakan [Penjelmaan Gambar Berstruktur](06-images-and-transforms.md)。

## Kesalahan Umum

- `url` Tidak dikutip: `var url = https://...` Tidak hukum JS dan harus ditulis `var url = "https://..."`.
- Buat Markdown link a URL : `[https://a.com](https://a.com)` tidak valid `host` ; hanya `https://a.com` harus dipertahankan.
- Dalam JS `$keyword` : JS variabel `keyword` , `$keyword` hanya sebuah templat alamat normal.
- Kode alamat. `@js:` Sumber URL : Ini biasanya menunjukkan bahwa bidang tidak memasukkan proses penilaian alamat atau bahwa pemilih halaman ditulis secara keliru ke bidang alamat.
