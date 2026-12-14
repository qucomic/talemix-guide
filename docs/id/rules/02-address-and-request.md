# Alamat dan permintaan

Aturan alamat ini digunakan pada `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` dan bagian dari istirahat halaman tugas ini bukan hanya untuk kembali ke URL, tetapi juga untuk menggambarkan metode, header, tubuh dan kode.

## Templat normal URL

Alamat paling sederhana adalah string:

```text
/search?q=$keyword&page=$page
```

Variabel template yang didukung:

| Disarankan | Kompatibilitas | Artinya |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Cari Kata |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Nomor halaman saat ini, dimulai dengan 1 |
| `$pageSize` | `${pageSize}` | Ukuran konteks halaman, arus aturan saat ini biasanya 20 |
| `$result` | `${result}` | hasil upstream, misalnya, rincian atau alamat bab |
| `$lastResult` | `${lastResult}` | Templat alamat sesuai dengan hasil upstream |
| `$host` | `${host}`、`{{host}}` | Aturan `host` |
| `$baseUrl` | `${baseUrl}` | Alamat Halaman Saat Ini |

Template diganti hanya sekali. Jika `keyword` adalah string `$page`, itu tidak akan diganti sebagai sebuah variabel nomor halaman.

### Relatif URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` parsing nama domain saat ini.
- `../page/2.html` Parsed relatif terhadap direktori halaman saat ini.
- `//cdn...` adalah alamat relatif dari protokol, dan sumber daya fotografi akan bersatu menurut HTTPS; alamat halaman menunjukkan teks lengkap dari `https://`.

## Objek Terstruktur Yang Diminta

* * Disarankan * * Disarankan untuk kembali ke objek ketika POST, header atau kode dibutuhkan:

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

| Properti | Tipe | Anotasi |
| --- | --- | --- |
| `url` | String | Ini bisa relatif URL. |
| `method` | String | Nilai asli `GET`, yang diubah menjadi huruf besar. |
| `headers` | Subjek | Nilai kunci akan dikonversi ke string, dan nama header akan ditangani oleh case- by- case. |
| `body` | Spring / Object / List / JSON | Meminta tubuh. String dikirim dengan teks, nilai lain digunakan sebagai JSON data pelestarian. |
| `requestEncoding` | String | URL / Permintaan Encoding, Dukungan UTFAnd... Seri GBK. |
| `encoding` | String | * * Old versi kompatibel * *: `requestEncoding` alias, yang tidak jumlah ke decode respon. |
| `responseEncoding` | String | Respon dipaksa untuk decode teks, misalnya. `gbk`. |
| `skip` | Bool | `true` menunjukkan bahwa permintaan saat ini telah diabaikan secara signifikan. |

JavaScript mengembalikan string URL atau objek tidak lagi diganti dengan `$page` / `${keyword}` template. String template harus digunakan langsung di JS untuk menghitung:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Statik JSON Perlu objek

Tidak perlu JavaScript atau menulis string dari JSON di daerah alamat:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

String di Static JSON akan dikembalikan ke pengganti templat warisan eksekutif; JS mengembalikan objek.

## Lewati Permintaan

Nilai pengembalian berikut membuat "permintaan lompat":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

Aturan kosong `""` tidak berarti persis sama dengan mengembalikan `null`: field kosong biasanya berarti alamat baku menggunakan proses; sebuah aturan yang terlihat `null` berarti bahwa permintaan tidak dikirim.

## GBK Permintaan dan tanggapan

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

- `requestEncoding: "gbk"` Untuk Cina URL parameter dan permintaan pengkodean.
- Tubuh objek di bawah GBK akan dikirim oleh `application/x-www-form-urlencoded; charset=gbk`.
- `responseEncoding: "gbk"` digunakan untuk menanggapi decoding. Aplikasi yang tidak diisi mengacu ke HTTP charset, HTML / XML charset deklarasi, UTF - 8 validitas, percobaan terakhir GBK.
- * * Versi lama `encoding: "gbk"` hanya memetakan kode permintaan * *. Jika respon harus juga menjadi GBK, tulis `responseEncoding` dengan jelas.

<a name="webview-mode"></a>
## Mode WebView

Tingkat atas aturan:

```json
"fetchMode": "webview"
```

Mode ini menggunakan sesi peramban visual untuk memuat halaman itu dan kembali ke render HTMLThat yang saya butuhkan. JavaScript Rendering, Login Cookie atau Site Validasi GET page.

Ikatan:

- Hanya navigasi GET yang didukung.
- Tidak dapat menutup folder sementara:% s
- Tidak menyelinap kembali ke HTTP ketika WebView tidak dapat mengekspresikan POST karena akan kehilangan sesi peramban validasi.
- Jangan tulis `@webview:`. alamat saat ini Penastian secara tegas menolak prefiks dari `@webview:`, `@web:`, `@http:` dan `@hetu:`.

## Sesi Log Masuk Cookie

- HTTP menanggapi `Set-Cookie` akan memasuki sesi aturan.
- Cookie dipisahkan oleh aturan, nama domain, jalur dan Aman dan tidak mengirim nama domain yang tidak berhubungan.
- WebView Sessions menyimpan Cookie peramban dan status otentikasi.
- `http.*` di JS juga melewati tingkat permintaan yang sama dan bukan jaringan independen yang tidak aktif.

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

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` mengembalikan teks respon.
- `http.request(options)` kembali `{status, url, headers, body, bytes}`.
- `httpByte(url, headers)` mengembalikan array byte. Aturan standar tidak menggunakannya untuk memroses gambar. Dekripsi gambar harus digunakan [Transformasi Gambar Terstruktur](06-images-and-transforms.md)。

## Galat Umum

- `url` Undikutip: `var url = https://...` tidak legal JS dan harus ditulis `var url = "https://..."`.
- Buat Markdown menghubungkan URL: `[https://a.com](https://a.com)` tidak valid `host`; hanya `https://a.com` yang harus dipertahankan.
- Dalam JS `$keyword`: JS variabel `keyword`, `$keyword` hanya sebuah template alamat normal.
- Kode alamat. `@js:` Sumber URL: Hal ini biasanya mengindikasikan bahwa daerah tersebut tidak memasuki proses penilaian alamat atau bahwa pemilih halaman ditulis secara salah ke daerah alamat.
