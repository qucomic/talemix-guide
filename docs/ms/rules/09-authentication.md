# Pengesahan peraturan v1

Protokol ini digunakan untuk akun situs, bukan sistem akun iKan. Hanya satu sesi saat ini yang disimpan untuk setiap aturan; kata sandi distandardisasi dan hanya dienkripsi setelah pengguna membukanya atas inisiatif sendiri. Sertifikat baru ditulis ke Platform for Secure Storage, Rule JSON hanya menyimpan metode autentikasi.

## Lokasi Editor:

Dari segi mobile maupun desktop end dapat menyunting objek autentikasi penuh dalam  Edit aturan login   , konfigurasi certifier ( JSON )  " ; tombol bantuan untuk menjelaskan medan protokol . `auth` akan secara otomatis dibawa masuk, simpan dengan edit ' JSON' dan tinggalkan kosong atau isi pada `{}` untuk menghapus konfigurasi . Ilegal JSON , non-objek, tidak didukung versi protokol dan struktur atas yang salah akan mencegah aturan asli disimpan dan dilestarikan.

Hanya metode autentikasi yang diisi di sini, tanpa password atau Token yang sebenarnya; bukti sebenarnya disimpan secara independen melalui Aturan Akses.

## Login minimum API

Objek Di bawah `auth` dapat ditempatkan dalam aturan normal iKan. Contoh menggunakan contoh.com, di mana alamat sebenarnya perlu dikonfigurasi sesuai dengan situs target.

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

`version` Hanya Dukungan Saat Ini `1`, versi lain jelas melaporkan kesalahan. Entrinya adalah `api`、`manual`、`webview`; multiple access point dipilih oleh pengguna.API Tidak diperlukan untuk log masuk `loginUrl`，`fields` Ini... `name` Nama medan penyerahan. Permintaan log masuk menggabungkan ruas tabel setelah perhitungan header dinamis ke JSON Pengiriman pengekodan: Content-Type yang terlihat mempertahankan nilai asli dan mengisi dengan tipe default hanya ketika hilang (beberapa situs memeriksa kasus set karakter);`encoding: "form"` ♪ Berubah ♪ UTF-8 Form kode, simpan kutipan,`&`, Cina, dll.`request` Penggunaan Use extended URL / objek permintaan / `@js:` Sintaks alamat, dukungan `loadJs` Dan CryptoJSJangan mengeja kata sandi di JS.

## Pemeran dan pra-permintaan

Butir ekstrak didukung oleh sertifikat internal identifikasi, `name` dan baku untuk `required` adalah `true` . `persist: false` menunjukkan bahwa itu hanya digunakan untuk proses ini; baku untuk penarikan log masuk biasa adalah permanen dan pra-request adalah ad hoc.

| `source` | Konfigurkan | Sumber |
| --- | --- | --- |
| `body` | `path` | JSON responden untuk permintaan otentikasi klien |
| `header` | `key` , pilihan `path` | header respon otentikasi klien, nama tidak sensitif huruf besar kecil; `path` header penguraian JSON |
| `cookie` | `key` | API Tanggapan kepada Set-Cookie, atau dikendalikan WebView Vecake ke Cookie sumber yang saat ini diizinkan |
| `localStorage` | `key` , pilihan `path` | Terkendali WebView Sumber yang diizinkan saat ini |
| `sessionStorage` | `key` , pilihan `path` | Terkendali WebView Sumber yang diizinkan saat ini |
| `manual` | `name` Medan yang Berkoresponden | Masukan Manual Antarmuka Pribumi Pribumi |

`path` Jalur titik dukungan Sogison (%1)`data.token`Dan JSONPath（`$.data.token`Nilai penyimpanannya adalah... JSON Pertama dibaca dari string `key`Sekali lagi. `path` Anda harus membuktikan bahwa Anda kosong dan Anda tidak diizinkan log masuk.

Aras top `prepare` adalah maksimum lima permintaan berurutan: masing-masing berisi `request` , opsional `success` dan `extract` . Cookie yang telah diminta sebelumnya disimpan pada sesi aturan yang bersangkutan dan nilai sementara yang diekstrak dari CSRF dapat disuntikkan ke kepala atau badan permintaan berikutnya sebesar `{{csrfToken}}` . Referensi digantikan oleh klien di akhir naskah dan tidak disediakan sebagai variabel global JS. Permintaan otentikasi selalu memiliki batas waktu.

`manual` deklarasi masukan `fields` Dan `extract`Sebagai contoh, satu `name: "accessToken"` Kotak masukan jenis sandi dan masukan ekstrak dengan nama yang sama.`webview` deklarasi masukan `url`Unik `origins` FOIN dengan entri ekstrak; klik pengguna " Selesai log masuk " untuk memicu ekstraksi.WebView Bacalah dalam sumber yang diizinkan untuk mencegah melompat ke sumber yang tidak dinyatakan. Aturan yang berbeda menggunakan sesi penjelajah sementara yang terisolasi.iOS/macOS Terserah dari Pribadi Sekarang WebView Simpan sebagai VCard HttpOnly);Android/Windows saat ini hanya membaca halaman saat ini di Cookie, tidak dapat diekstrak HttpOnlyKlien tidak kembali ke repositori Cookie global. peramban eksternal sistem dan halaman web pihak ketiga bebas biaya.XHR SMS, scan, dan kode autentikasi website dapat diakses oleh pengguna di situs web. API Tantangan multi-langkah adalah di luar lingkup periode saat ini.

## Kata sandi masukan dan akun pendaftaran opsional

Konfigurasi pilihan `registration` di `auth`, dipisahkan dari login `entries` :

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

Bila dikonfigurasi valid, halaman login menampilkan nomor akun register  " ; disembunyikan ketika tidak dikonfigurasi. URL Harus mutlak HTTPS Alamat di dalam sumber yang diizinkan; `origins` Protokol, nama domain, dan port secara akurat, dan tidak dapat diisi dalam jalur apapun. Daftar sumber yang dapat dilihat diperlukan ketika verifikasi lintas-sumber diperlukan. Klien menggunakan sebuah sementara yang independen WebView, membatasi navigasi halaman, melarang jendela baru dan tidak menyuntik dokumen log masuk yang ada; tidak mencegat atau mengekstrak respon jaringan pendaftaran, tidak membaca kata sandi pendaftaran, tidak secara otomatis menentukan keberhasilan, tidak log masuk, tidak masuk secara otomatis, dan pengguna kembali ke log masuk setelah selesai. Konfigurasi ini tidak termasuk sumber yang terdaftar dalam jangkauan injeksi Token. Ketika halaman web terdaftar tidak dikonfirmasi, tidak membuat link terdaftar.

Formulir Asal Zolia API menyediakan dua client-end switches tanpa menambahkan medan aturan: Ingat akun default pembukaan dan penutupan kata sandi. Hanya setelah login berhasil menyimpan medan capcked; password disembunyikan dan tidak diserahkan secara otomatis waktu berikutnya hanya prefill. Perubahan switch dapat segera menghapus medan tersimpan dan tidak menangkap input tertunda. Nilai lapangan digunakan secara independen. `login-forms` Penyimpanan aman dari ruang penamaan, memisahkan entri log masuk dari entri log masuk dan mengikat target log masuk; tidak muncul dalam aturan, berkas ekspor, skrip, atau log. Keluar log masuk dan menghapus aturan bersih semua bentuk memori. Halaman web tidak menampilkan daftar masuk.

Perjanjian lalai kata sandi masih berlaku, dan satu-satunya pengecualian baru adalah inisiatif pengguna untuk membuka Kata Laluan Ingat; berkas halaman akan berubah dengan switch. Bantuan dari aturan autentikasi mensinkronisasi medan ini. Setelah memuat kode yang diperbarui, masukkan kembali halaman log masuk untuk menginisialisasi bentuk baru.

## Keperluan dan penyegaran sertifikat

`inject` Untuk setiap permintaan tertentu, `header`, `template`, HTTPS `origins` ORANG dan opsional `pathPrefix`Nilai aslinya adalah `{{accessToken}}`, Bearer menggunakan `Bearer {{accessToken}}`, Cookie dapat menggunakan `header: "cookie"` nama dan template `sid={{sessionId}}; csrf={{csrfToken}}`Sertifikat ganda dapat digabungkan dalam template. Hanya dikirim dalam protokol, nama domain, port dan jangkauan jalur yang diijinkan, dan CDN Akan dikonfigurasi secara independen. Konfigurasi peraturan/perubahan sumber akan hilang dan akan membutuhkan masuk kembali.

Urutan eksekusi adalah " Hasilkan permintaan aktual dan tanda-tangan dinamik > > > . Klien menyuntikkan bukti untuk dikirim. Kepala dinamis menolak untuk mengirim ketika kepala autentikasi sama dengan kepala autentikasi, mencegah overlay diam. Kontensi/authentikasi reguler HTTP BAHASA tidak secara otomatis mengarahkan kembali (termasuk co-sources) ketika meminta untuk membawa kepala autentikasi, peraturan harus memberikan final HTTPS Alamat; lompat cross-source yang tidak dikonfirmasi menghapus kepala permintaan asli. Cari, penemuan, direktori, teks tubuh dan gambar menggunakan UACP Saluran BAHASA; objek gambar hanya akan menyatakan kepala independen yang benar-benar dibutuhkan gambar dan tidak akan menyalin API Otorisasi otorisasi.

`check` * terdiri dari * `request`, `success`Ini hanya disimpan oleh pengujian setelah mengekstrak sertifikat. Syarat dapat dinyatakan sebagai HTTP `status` [ Gambar di hlm. `path` + `equals` / `nonEmpty`. HTTP Ongkos non-2x selalu gagal. `expired` Namun, tidak mendefinisikan semua 403 atau kesalahan penguraian sebagai tidak log masuk.

UMUM `refresh` Juga termasuk `request`、`success`、`extract`Aturan yang sama dibagikan dengan permintaan untuk respon Token yang segar dan terlambat dengan sertifikat yang diperbarui. Secara otomatis diputar ulang hingga maksimum, hanya sekali GET/HEAD；POST Efek samping dari log masuk, pembelian, dll tidak ditetapkan ulang secara otomatis. `retryRequest`, itu adalah aturan alamat permintaan bahwa nilai-ulang;`result` Ini permintaan asli. `{url, method, headers, body}`, waktu/nonce/signature harus dibuat ulang. Pemanggil diminta untuk kembali ketika entri resigning tidak disediakan. Refresh tidak melacak ulang; kesalahan jaringan tidak secara langsung menghapus dokumen.

Otentikasi akses daring video asli via CIRLPemain hanya menerima alamat kapasitas acak dan tidak menerima bukti stasiun. HEAD Informasi status berdasarkan aliran; HLS Daftar induk, subdaftar, pecahan, inisialisasi sumber daya dan kunci URL Semua sumber dan setiap re-direction didukung kembali sesuai dengan jangkauan sumber yang jelas; HTTPS Penurunan turun ditolak di sumber. Saluran tidak menulis Token ke media URL, muat turun kembali deskripsi atau indeks cache, dan tutup agen ketika pemain menghancurkan, beralih sumber atau gagal untuk menginisialisasi. individu saat ini HLS list list list cap 2 MiB, setiap sesi siaran memiliki maksimum 16384 sumber daya; tidak ada dukungan untuk protokol pemain tambahan DRM.

Pemunduhan lurus-link, HLS Daftar/score/kunci download dan online play dari proksi jalur autentikasi sumber daya umum tabung. Sumber daya streaming hanya didasarkan pada jelas HTTP,`expired.status` Pemicu untuk menyegarkan dan tidak membaca kode bisnis penilaian teks biner; konfigurasi kegagalan dengan kondisi teks tidak memicu menyegarkan dalam saluran ini. Aturan yang sama dibagikan, GET/HEADYang disegarkan dan diputar ulang sekaligus, dan Range; POST Tidak diputar ulang secara otomatis. Tanda-tangan dinamis masih tunduk pada aturan yang memberikan logika permintaan yang dapat direklamasi dan tidak dapat dicap ke kepala media.

Lupa `logout` Konfigur permintaan keluar jauh. Keluar pertama kali menghapus sertifikat lokal, sesuai dengan cookies dan sesi halaman web, membatalkan login/ refreshing kembali, dan mencoba untuk keluar di ujung jauh; kegagalan menyarankan bahwa sesi jauh tidak boleh dibatalkan. Menghapus aturan juga membersihkan bukti. Penyimpanan aman dapat melanjutkan sesi setelah memulai kembali.

## Peraturan lama dan ekspor

♪ The Old ♪ `cookies` Saat ini masih dapat diimpor dan digunakan untuk aturan lama, dan medan yang kompatibel dipertahankan dengan kode basis data. Cookie dari web log masuk baru disimpan dalam sesi keamanan independen dan tidak ada lagi ditulis dalam aturan. Gunakan tanda penarikan tampak setelah keluar untuk mencegah preset Cookie lama secara otomatis diaktifkan kembali. Aturan berorientasi pengguna mengekspor penghapusan baku lama `cookies`, sehingga berkas yang dibagikan tidak membawa log masuk lama; kode basis data internal secara grafis menjaga bidang lama untuk menghindari hilangnya diam dari status akun asli. Token baru, Cookie dinamis dan password yang pengguna pilih untuk diingat tidak diekspor dari aturan.

Jangan rekam tanggapan autentikasi asli, badan permintaan, cookie, autentikasi atau bukti manual dalam log. Autentikasi gagal menunjukkan penggunaan informasi terkontrol dan tidak menunjukkan teks service-end asli dari kata sandi gema/Token yang mungkin.

### deklares bahwa log masuk diperlukan

`auth.requiredFor` Misalnya, pencarian batas ke:

```json
{"version": 1, "requiredFor": ["search"]}
```

Sodium Dukungan `discover` (Kemuliaan), `search` (pencarian), `detail` Pericial (perincian), `chapter` (katalog), `content` ( teks tubuh) dan `all` Operasi berganda dapat digabungkan. Omisi atau array kosong dilanjutkan dengan perilaku lama dan tidak akan dicegat secara aktif. Rincian saat ini dimuat melalui permintaan direktori, sehingga permintaan direktori memenuhi baik detail dan permintaan bab. `lock` McFince tidak menambahkan VIP Untuk presentasi.

Konfigur secara serentak `auth.entries` or old. `loginUrl` Sebagai titik masuk untuk log masuk. Login halaman web lama hanya dapat dinyatakan `auth.version` 、 `requiredFor` dan opsional `registration` , Cookie terus disimpan secara independen oleh klien. Petunjuk klien untuk memperbarui aturan ketika log masuk diminta tetapi akses hilang.

Klien memeriksa dokumen log masuk lokal sebelum permintaan; " pergi login" ditampilkan ketika tidak ada bukti, dan " login" ditampilkan ketika ada lapse yang jelas. Ketika login berhasil, kembali ke halaman asli dan coba lagi, dan batal tidak memicu retry. Pencarian multisource hanya menunjukkan sumber yang terpengaruh, dan hasil lain terus ditampilkan. Mereka tidak akan generik 403 atau lebih VIP kunci untuk menganggap log masuk tidak sah; dikonfigurasi `expired` Kondisi tersebut masih digunakan untuk mengenali sesi tersebut sebagai tidak valid.


### Login web unified untuk auth

Peraturan baru tidak lagi mengkonfigurasi peringkat teratas `loginUrl` . Situs kode autentikasi menggunakan sesi Cookie penuh:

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

Vocake `cookieMode: "all"` dan `extract` Cross-crowsing; tidak mengisi Cookie aktual. HTTPS Lompatan halaman-web dapat diawetkan; cross-sources atau downgrades tidak diperbolehkan untuk membawa sesi log masuk. Nama normal adalah Cookie/ localStorage Metode penarikan tetap sama.

Cuche Lama `loginUrl` secara otomatis diklasifikasikan sebagai `auth.entries` di impor, pembacaan dan penyuntingan basis data; non-kosong `entries` telah diberi prioritas, dan migrasi tidak mengubah konfigurasinya atau jangkauan penyimpanan Token. Cookie dapat terus digunakan secara langsung pada log masuk halaman di penyimpanan aman lama. Aturan lama preset Cookie pertama kali digunakan untuk memindahkan penyimpanan aman, dan data kompatibel internal disimpan untuk mencegah migrasi dari hilang; prioritas tag keluar diberikan dan tidak pernah masuk ke dalam ekspor publik. Halaman sunting hanya menunjukkan authentikasi, tidak ada lagi log masuk independen URL atau kotak input Cookie.


### TAMBAHAN LEMBARAN NEGARA REPUBLIK INDONESIA NOMOR API

'%1' `auth.entries[].fields[].defaultValue` adalah string pilihan yang hanya digunakan untuk prefilling awal dari formulir log masuk untuk API :

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

Segmen tabel di atas dalam portal masih memerlukan aturan yang sebenarnya untuk dikonfigurasi. Sandi akun default adalah informasi yang secara terbuka dibagikan dengan aturan dan hanya digunakan untuk akun bersama yang diinginkan oleh penulis untuk menyediakan; `secret` menyembunyikan hanya kotak masukan dan tidak mengenkripsi isi aturan. Klien menampilkan "akun bersama yang disediakan oleh sumber, dimodifikasi dengan sendirinya" dan pengguna dapat memodifikasi atau mengosongkannya, dan harus klik pada log masuk. Tidak secara otomatis log masuk, juga tidak menyuntikkan nilai baku ke dalam web.

Formulir pribadi yang disimpan atau switch memori ditetapkan prioritas: password disimpan hanya kosong ketika nomor rekening disimpan, dan kata sandi bersama tidak dicampur; baik re-masuk maupun isi dalam nilai baku setelah memori ditutup. Tidak ada perubahan, kosong, atau perubahan dalam pengaturan memori pada halaman saat ini pemicu isi ulang. Penulis menambahkan atau memodifikasi defaultValue tidak menodai formulir pribadi atau dokumen otentikasi yang ada. Nilai baku hanya tersedia untuk penggunaan UI, dan layanan otentikasi hanya mengirimkan nilai formulir yang dikonfirmasi oleh pengguna ini.
