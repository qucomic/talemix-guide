# Autentikasi aturan v1

Protokol ini digunakan untuk akun situs, bukan sistem akun iKan. Hanya satu sesi saat ini disimpan untuk setiap aturan; kata sandi digagalkan dan hanya dienkripsi setelah pengguna telah membukanya sendiri. Sertifikat baru ditulis ke Platform untuk Penyimpanan Aman, Aturan JSON hanya menyimpan metode otentikasi.

## Lokasi Penyunting

Baik konfigurasi ponsel dan desktop dapat menyunting objek otentikasi lengkap dalam "Edit rules login", konfigurasi sertifikat (JSON); tombol bantuan untuk menjelaskan bidang protokol. `auth` secara otomatis akan dibawa, kecuali dengan sunting 'JSON' dan meninggalkan kosong atau mengisi `{}` untuk menghapus konfigurasi. Tidak legal JSON, non- objek, versi protokol yang tidak didukung dan struktur atas yang salah akan mencegah aturan awal dari disimpan dan terawetkan.

Hanya metode otentikasi yang diisi di sini, tanpa sandi sebenarnya atau Token; bukti yang sebenarnya disimpan secara independen melalui Aturan Akses.

## Minimum API login

Di bawah `auth` Objek dapat ditempatkan dalam aturan normal iKan. Contoh menggunakan example.com, dimana alamat sebenarnya perlu dikonfigurasi sesuai dengan lokasi target.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` Dukungan Hanya Saat Ini `1`, versi lain jelas melaporkan errors. Entri adalah `api`、`manual`、`webview`; multiple access points dipilih oleh pengguna.API Tidak diperlukan untuk log masuk `loginUrl`，`fields` Ini... `name` adalah mengirimkan nama field. Permintaan login menggabungkan ruas tabel setelah perhitungan dari header dinamis ke JSON Encoding pengiriman; terlihat Kontent- Tipe mempertahankan nilai asli dan mengisi dengan tipe baku hanya ketika hilang (beberapa situs cek charset case);`encoding: "form"` Ubah UTF-8 Form kode, terus kutipan,`&`, Cina, dll.`request` Gunakan yang ada URL / objek permintaan / `@js:` Sintaks alamat, dukungan `loadJs` dan CryptoJSJangan mengeja kalimat sandi dalam JS.

## Ripping dan pre- meminta

Item ekstrak didukung oleh sertifikat identifikasi internal, `name` dan baku untuk `required` adalah `true`. `persist: false` mengindikasikan bahwa hanya digunakan untuk proses ini; standar untuk penarikan log masuk reguler adalah permanen dan permintaan awal adalah ad hoc.

| `source` | Atur | Sumber |
| --- | --- | --- |
| `body` | `path` | Responder JSON ke permintaan otentikasi klien |
| `header` | `key`, opsional `path` | Header respon otentikasi klien, nama tidak sensitif huruf; `path` parsing header JSON |
| `cookie` | `key` | API Respods to Sets-Cookie, atau dikendalikan WebView ke sumber Cookie yang saat ini diijinkan |
| `localStorage` | `key`, opsional `path` | Mengontrol WebView saat ini sumber yang diijinkan |
| `sessionStorage` | `key`, opsional `path` | Mengontrol WebView saat ini sumber yang diijinkan |
| `manual` | Fields Correplying `name` | Masukan Manual Antar Muka Asli |

`path` Path titik dukungan (% 1)`data.token`dan JSONPath（`$.data.token`Nilai penyimpanan adalah JSON Pertama baca dari string `key`Lagi. `path` Membaca bidang internal. Anda harus menjadi bukti bahwa Anda kosong dan Anda tidak diizinkan untuk log masuk.

Level atas `prepare` adalah permintaan maksimal 5 urutan: masing-masing berisi `request`, opsional `success` dan `extract`. Sebelumnya Cookie meminta disimpan di sesi aturan yang sesuai dan diekstrak nilai sementara dari CSRF dapat disuntikkan ke kepala atau tubuh dari permintaan selanjutnya oleh `{{csrfToken}}`. Referensi tersebut digantikan oleh klien pada akhir script dan tidak disediakan sebagai variabel global JS. Otentikasi selalu memiliki batas waktu.

`manual` Deklarasi entri `fields` dan `extract`Misalnya, satu `name: "accessToken"` . Tipe kode sandi kotak masukan dan masukan ekstrak dengan nama yang sama.`webview` Deklarasi entri `url`Tepat `origins` dengan masukan ekstrak; pengguna klik "Selesai Login" untuk memicu ekstraksi.WebView Baca dalam sumber yang diijinkan untuk mencegah lompat ke sumber yang tidak dideklarasikan. Aturan yang berbeda menggunakan sesi peramban sementara yang terisolasi.iOS/macOS Dari Pribadi Saat Ini WebView Tidak dapat membuka pesan HttpOnly; Android / Windows kini hanya membaca halaman kini dalam Cookie, bukan diekstrak HttpOnlyKlien tidak kembali ke repositori Cookie global. Peramban eksternal dari sistem dan halaman web pihak ketiga bebas biaya.XHR Pesan teks, pemindaian, dan kode otentikasi website dapat diakses oleh pengguna di situs web. API Tantangan multi- langkah adalah di luar lingkup periode saat ini.

## Masukan opsional pendaftaran dan kata sandi akun

Mengkonfigurasi opsi `registration` dalam `auth`, dipisahkan dari login `entries`:

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

Ketika dikonfigurasi valid, halaman log masuk menampilkan "nomor akun register"; itu tersembunyi ketika tidak dikonfigurasi. URL harus berupa alamat absolut HTTPS dalam sumber yang diizinkan; `origins` berisi protokol, nama domain dan port, dan tidak dapat diisi dalam jalur apapun. Daftar sumber terlihat diperlukan ketika verifikasi sumber yang ada diperlukan. Klien tidak menggunakan aplikasi bebas sementara WebView, membatasi navigasi halaman, melarang berkas baru dan tidak menghasilkan berkas yang sudah ada. Klien ini tidak mengkonfirmasi hasil yang tidak secara otomatis, tidak masuk, termasuk pengguna yang masuk.

API Bentuk asli menyediakan dua switch client-end tanpa menambahkan ruas aturan: Ingat pembukaan baku akun dan penutupan default kata sandi. Hanya setelah login berhasil menyimpan field yang digelitiki; sandi disembunyikan dan tidak diterapkan secara otomatis waktu berikutnya hanya prefills. Perubahan dapat segera menghapus ruas disimpan dan tidak menangkap masukan yang tertunda. Nilai field digunakan secara independen. `login-forms` Penyimpanan penyimpanan ruang penamaan, memisahkan entri log masuk dari entri log masuk dan mengikat target log masuk; tidak muncul dalam aturan, berkas ekspor, skrip atau log. Keluar log masuk dan menghapus aturan menghapus semua bentuk memori dari aturan. Halaman web, masuk Token manual tidak menampilkan dua switch.

Persetujuan bawaan sandi masih berlaku, dan pengecualian baru adalah inisiatif pengguna untuk membuka Sandi Ingat; berkas halaman akan berubah dengan switch. Bantuan dari penyunting aturan otentikasi menyelaraskan ruas ini. Setelah memuat kode yang dimutakhirkan, masukkan kembali halaman log masuk untuk menginisialisasi bentuk baru.

## Gunakan dan menyegarkan sertifikat

`inject` Untuk setiap permintaan yang ditentukan, `header`, `template`, HTTPS `origins` dan opsional `pathPrefix`Nilai aslinya adalah `{{accessToken}}`, Pembawa memakai `Bearer {{accessToken}}`, Cookie dapat menggunakan `header: "cookie"` dan templat `sid={{sessionId}}; csrf={{csrfToken}}`. Beberapa sertifikat dapat dikombinasikan dalam template. Hanya dikirim dalam protokol yang dideklarasikan, nama domain, port, dan jangkauan jalur yang diperbolehkan, dan CDN adalah untuk dikonfigurasi secara mandiri. Pengaturan aturan / perubahan sumber akan hilang dan akan membutuhkan masukan ulang.

Urutan eksekusi adalah "Hasilkan permintaan aktual dan tanda tangan dinamis > >. Klien menyuntikkan bukti untuk mengirim. Kepala dinamis menolak untuk mengirim ketika kepala otentikasi adalah sama dengan kepala otentikasi, mencegah diam overlay. Konten / otentikasi reguler HTTP tidak secara otomatis re-direct (termasuk co-source) ketika meminta untuk membawa kepala otentikasi, aturan seharusnya memberikan sebuah akhir HTTPS alamat; bukan-dikonfirmasi lompat dari sumber silang menghapus kepala dari permintaan asli. Pencarian, penemuan, direktori, teks tubuh dan gambar menggunakan UACP saluran; objek gambar hanya akan mendeklarasikan kepala independen bahwa gambar benar-benar perlu dan tidak akan menyalin API Otorisasi.

`check` terdiri dari `request`, `success`; ini hanya disimpan dengan pengujian setelah mengekstrak sertifikat. Kondisi dapat dinyatakan sebagai HTTP `status` atau sebagai responden `path` + `equals` / `nonEmpty`. HTTP non-2x selalu gagal. `expired` menggunakan format kondisi yang sama dan dianggap tidak valid hanya jika itu jelas cocok; jangan mendefinisikan seluruh 403 atau parsing kesalahan seperti tidak login.

Opsional `refresh` Juga termasuk `request`、`success`、`extract`Aturan yang sama dibagi dengan permintaan untuk respon token lama yang menyegarkan dan lama dengan sertifikat yang dimutakhirkan. Otomatis diputar ulang sampai maksimum, hanya sekali GET/HEAD；POST Efek samping dari log masuk, pembelian, dll tidak secara otomatis direset. `retryRequest`, ini adalah aturan alamat permintaan yang bernilai ulang;`result` Ini adalah permintaan asli. `{url, method, headers, body}`, waktu / nonce / signature harus dibuat ulang. Penelepon diminta untuk kembali ketika masukan penandatanganan ulang tidak disediakan. Segarkan tidak melacak; kesalahan jaringan tidak secara langsung menghapus dokumen.

Otentikasi akses online video asli via CIRL: Pemain hanya menerima alamat kapasitas acak dan tidak menerima bukti stasiun. Taut langsung media ke depan Range / If- Range, HEAD dan informasi status oleh stream; HLS daftar master, sublist, fraction, sumber daya inisialisasi dan kunci URL recompited ke agen untuk menyelesaikan path relatif dengan daftar alamat akhir. Setiap sumber daya yang sebenarnya dan setiap re-direction didukung kembali menurut jangkauan sumber yang jelas; HTTPS downgrade ditolak di seluruh sumber. Kanal tidak menulis Token ke media URL, unduh deskripsi atau cache indeks, dan tutup agen ketika pemutar hancur, menukar sumber atau gagal untuk menginisialisasi. Masing-masing saat ini HLS daftar cap 2 MiB, setiap sesi siaran memiliki maksimal 16384 sumber daya; tidak ada dukungan untuk protokol pemain tambahan DRM.

Langsung-link download, HLS list / score / key download dan putar online dari proxy common resources authentication tube line. Streaming resources hanya berbasis pada sebuah clear HTTP,`expired.status` pemicu untuk menyegarkan dan tidak membaca kode penilaian teks biner; konfigurasi gagal dengan kondisi teks tidak memicu menyegarkan dalam saluran ini. Aturan yang sama dibagi, GET/HEADSesungguhnya neraka itu api murni yang bergejolak dan akan melepas kedua tangan, kaki dan seluruh sendimu dengan keras. Neraka itu memanggil nama orang yang berpaling dari kebenaran, tidak taat serta mengumpulkan harta dan menyimpannya tanpa melaksanakan hak Allah di dalamnya. POST tidak otomatis diputar ulang. Tanda tangan dinamis masih tunduk pada aturan yang menyediakan logika permintaan yang dapat dibaca kembali dan tidak dapat dicap di kepala media.

`logout` Permintaan keluar jauh Konfigure. Keluar pertama menghapus sertifikat lokal, sesuai dengan cookie dan sesi halaman web, membatalkan login / refreshing kembali, dan mencoba untuk keluar di ujung remote; gagal menyarankan bahwa sesi remote tidak dapat dicabut. Menghapus aturan juga membersihkan bukti. Penyimpanan Aman dapat melanjutkan sesi setelah restart.

## Aturan lama dan ekspor

The old `cookies` masih dapat diimpor dan digunakan untuk aturan lama, dan field yang kompatibel dipertahankan dengan kode basis data. Cookie dari login web baru disimpan dalam sesi keamanan independen dan tidak ada lagi ditulis dalam aturan. Gunakan tanda penarikan terlihat setelah keluar untuk mencegah preset Cookie lama dari yang otomatis diaktifkan kembali. Aturan terarah ekspor aturan baku penghapusan lama `cookies`, jadi berkas bersama tidak membawa login lama; kode basis data internal secara grafis menyimpan bidang lama untuk menghindari hilangnya status akun asli secara diam-diam. Token baru, Cookie dinamis dan kata sandi yang dipilih pengguna untuk diingat tidak diekspor dari aturan.

Jangan rekam respon otentikasi asli, permintaan tubuh, cookie, otentikasi atau bukti manual di log. Otentikasi gagal mengindikasikan penggunaan informasi yang dikendalikan dan tidak menampilkan teks layanan awal dari sandi echo / Token yang mungkin.

### Menentukan bahwa log masuk diperlukan

`auth.requiredFor` adalah array string opsional. Misalnya, batas pencarian ke:

```json
{"version": 1, "requiredFor": ["search"]}
```

Dukungan `discover` (Penemuan) `search` (search) `detail` (Detail), `chapter` (katalog) `content` (body text) dan `all` (semua). Beberapa operasi dapat dikombinasikan. Omissi atau array kosong terus dengan perilaku lama dan tidak akan secara aktif dicegat. Rincian saat ini dimuat melalui permintaan direktori, sehingga direktori meminta bertemu kedua detail dan permintaan bab. `lock` tidak menambahkan VIP untuk presentasi.

Atur secara bersamaan `auth.entries` Atau tua. `loginUrl` Sebagai titik masuk untuk log masuk. Log masuk halaman web lama hanya dapat dideklarasikan `auth.version`、`requiredFor` dan opsional `registration`, Cookie terus disimpan secara independen oleh klien. Petunjuk klien untuk memperbarui aturan ketika log masuk diminta tapi akses hilang.

Klien memeriksa dokumen login lokal sebelum permintaan; "go login" ditampilkan ketika tidak ada bukti, dan "login" ditampilkan ketika ada kesalahan yang jelas. Ketika login sukses, kembali ke halaman asli dan coba lagi, dan batalkan tidak memicu percobaan ulang. Pencarian multisource hanya menunjukkan sumber yang terpengaruh, dan hasil lain terus muncul. Mereka tidak akan generik 403 atau lebih VIP kunci untuk mengasumsikan login tidak valid; dikonfigurasi `expired` Kondisi ini masih digunakan untuk mengenali sesi sebagai tidak valid.


### Log masuk web terpadu ke auth

Aturan baru tidak lagi mengatur level atas `loginUrl`. Situs kode otentikasi menggunakan sesi Cookie penuh:

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` dan `extract` Cross- crowding; tidak mengisi Cookie yang sebenarnya. HTTPS Laman Web melompat dapat diawetkan; sumber-sumber atau downgrade tidak diperbolehkan untuk membawa sesi login. Nama normal Cookie / localStorage Metode penarikan tetap sama.

Tua `loginUrl` secara otomatis diklasifikasikan sebagai `auth.entries` di impor, basis data membaca dan mengedit; bukan-kosong `entries` telah diberikan prioritas, dan migrasi tidak mengubah konfigurasi atau jangkauan penyimpanan Token. Cookie dapat terus digunakan langsung di halaman log masuk dalam penyimpanan aman lama. Aturan lama preset Cookie 's pertama kali digunakan untuk mentransfer penyimpanan aman, dan data yang kompatibel internal disimpan untuk mencegah migrasi dari hilang; prioritas tag keluar diberikan dan tidak pernah memasuki ekspor publik. Halaman penyuntingan hanya menunjukkan auth, tidak ada lagi log masuk independen URL atau kotak masukan Cookie.


### Baku Publik untuk Formulir Log Masuk API

`auth.entries[].fields[].defaultValue` adalah string opsional yang digunakan hanya untuk prefilling formulir login awal untuk API:

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

Segmen tabel di atas portal masih memerlukan aturan yang sebenarnya untuk dikonfigurasi. Sandi akun baku adalah informasi yang dibagikan secara terbuka dengan aturan dan digunakan hanya untuk berbagi akun yang dimaksudkan untuk menyediakan; `secret` menyembunyikan hanya kotak masukan dan tidak mengenkripsi isi aturan. Klien menampilkan "akun yang sama yang disediakan oleh sumber, diubah oleh dirinya sendiri" dan pengguna dapat memodifikasi atau mengosongkannya, dan harus klik pada log masuk. Ini tidak secara otomatis menampilkan "akun yang disediakan oleh sumber".

Formulir pribadi atau tombol memori menetapkan prioritas: Sandi disimpan kosong hanya ketika nomor akun disimpan, dan sandi terbagi tidak dicampur, tidak masuk atau mengisi nilai baku setelah memori ditutup. Baik perubahan, emptys, atau perubahan dalam pengaturan memori pada pemicu halaman saat ini. Otoritas menambahkan atau dimodifikasi defaultValue jangan invalidate bentuk pribadi atau dokumen otentikasi. Nilai baku hanya tersedia untuk UI, dan layanan hanya mengirimkan bentuk yang dikonfirmasi oleh pengguna.
