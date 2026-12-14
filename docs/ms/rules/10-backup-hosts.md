# Hos sandaran (backupHosts)

Hanya menggunakan gambar cermin dari situs yang sama yang sesuai dengan sintaks jalur, ID kerja, bab ID dan antarmuka. Sebuah situs web terpisah dengan templat yang sama tetapi data yang berbeda harus tetap menggunakan aturan yang berbeda.

```json
{
  "host": "https://www.example.com",
  "backupHosts": ["https://mirror.example.net", "https://mirror.example.org"]
}
```

297-4 `backupHosts` dapat diabaikan, hingga 8. Isi dalam sumber HTTP (S) penuh, mengecualikan jalur, parameter, klip, kode akun; nama domain berulang akan ditimbang dan dihapus. HTTPS Stasiun utama tidak mengizinkan HTTP nama domain cadangan. Halaman sunting dapat diisi dengan nama domain untuk setiap baris dan sebuah grup diekspor.

## AutoSelection

- Ketika permintaan untuk di dalam stasiun peluncuran pertama kali diluncurkan, stasiun utama dan nama domain cadangan dikeluarkan dengan cahaya, deteksi yang tidak didukung GET . Gunakan paragraf respon saja, tanpa menyerahkan pencarian, log-in atau bentuk bisnis lainnya, dan tanpa menyimpan Deteksi Cookie. Orang pertama yang kembali ke respon normal dipilih, dan keadaan kesalahan, mengidentifikasi validasi halaman ruang bukan respon normal.
- Aturan yang sama dari pihak atasan juga meminta untuk berbagi alamat. Sesi saat ini menggunakan cache slide 10 menit dan terus meminta perpanjangan; tidak diulang untuk setiap gambar sampai menganggur untuk waktu yang lama, jika cache gagal, atau jika diuji ulang atas inisiatifnya sendiri. Pilih kembali setelah mengaktifkan kembali aplikasi dan menetapkan reservasi secara manual.
- Hanya menghubungkan/menghitung waktu/ TLS kerusakan dan 408, 502, 503, 504 dapat memicu pemilihan kembali dan uji ulang untuk tubuh yang tidak diminta GET / HEAD . 401, 403, 404, 429, kesalahan login/validasi, dan resolusi kosong tidak akan memicu uji ulang.
- Aukui Publik JSON / Form POST A juga dapat diajukan sekali ke domain yang dipilih, tetapi tidak akan diputar ulang secara otomatis akibat kegagalan. Isinya berisi nomor akun, kata sandi, frasa Token, seorang peminta non-transparent dan efek samping lainnya.Alamat asli dipertahankan secara baku dan jelas disahkan di seluruh sumber; itu secara manual tetap dan tidak diacuhkan batas autentikasi. `auth` Alamat pernyataan ditentukan.
- Halaman pertama pendeteksian bukan merupakan validasi dari halaman bisnis: jika halaman pertama telah gagal (misalnya akses membutuhkan kode log-in atau autentikasi), alamat asli dipertahankan untuk mencoba permintaan bisnis; pengguna juga dapat secara manual memperbaiki nama domain yang diketahui. Deteksi hanya mengukur respon saat ini dan tidak menjamin tingkat penyerapan atau konsistensi konten yang diikuti.

## Alamat dan sertifikat

Hanya sumber dalam daftar stasiun/back-up utama yang diminta untuk ditulis ulang, dengan jalur, kode, parameter dan klip yang dipertahankan; link relatif terus dianalisis dari baseUrl saat ini dan lapisan transfer dihapus ke sumber yang dipilih. Pihak ketiga CDN , eksternal API tidak menulis ulang. Gambar in-station dan sumber daya arus tetap pada alamat yang sama; pihak ketiga langsung diakses dalam halaman asli atau sumber daya URL tidak memperluas daftar ini.

Switches sebelum autentikasi disuntikkan. Cookie, Autoration, Host dan header autentikasi yang dinyatakan tidak diteruskan dari sumber asli; header autentikasi dievaluasi kembali sesuai dengan tujuan sebenarnya `auth.inject.origins` dan pathPrefix , dan Cookie disimpan menurut sumber yang bersangkutan. Nama domain cadangan tidak secara otomatis memasuki jangkauan kepercayaan autentikasi. Dimana sebuah kondisi login atau parameter sensitif berada di tempat, pemilihan otomatis mengecualikan sumber lain yang tidak sah dan mempertahankan sumber asli; permintaan sensitif baku untuk mempertahankan alamat asli. Pemilihan manual sumber lain mungkin tidak sah kembali ke stasiun utama atau refini konfigurasi; masukan independen dari sumber yang mungkin diperlukan sumber tetap dan tanda tangan manual ini tidak bergantung pada nama domain asli. Jika tidak dapat memastikan nama domain yang sah dan penggantian nama domain resmi, tidak bergantung pada nama domain asli.

## Pemilihan Manual Odomen

Dalam menu \"More\" yang dikelola oleh aturan, aturan dengan nama domain cadangan akan muncul sebagai \"pemilihan kawat\". Mendukung otomatis, tetap stasiun utama atau nama domain back-up tetap akan menunjukkan baris penggunaan dan alamat saat ini, dan dapat diuji ulang dalam mode otomatis. Tetap dan kemudian tidak melompat secara otomatis. Aturan yang dilindungi terus menyembunyikan nama domain dan menampilkan hanya nomor baris tetap: baris 1 (main station), baris 2 ... .

Pengaturan Manual ghoron disimpan dengan aturan dan konfigurasi nama domain master, dan aturan JSON tidak ditulis kembali.Pemilihan tetap lama tidak diikuti ketika nama domain utama diubah.

## Kebijakan default bagi peraturan autentikasi

`auth` (termasuk log masuk lama yang kompatibel URL) peraturan dikonfigurasi untuk menggunakan stasiun utama secara default, tanpa mendeteksi atau secara otomatis beralih jalur back-up. Pengguna masih dapat menetapkan garis secara manual dalam lines select " lineline select  " ; sertifikat autentikasi harus memenuhi asal target/ pathPrefix Aku tidak akan menyalinnya ke seluruh domain. aturan autentikasi yang tidak dikonfigurasi mempertahankan seleksi kelayakan otomatis.

Hanya dikonfigurasi oleh pengguna saja ketika pengguna telah mengkonfirmasi sistem otentikasi berbagi cermin `auth.allowHostSwitch: true` Dan... `auth.inject[].origins` atau WebView Masuk masuk masuk. `origins` Ini jelas menyatakan sumber alternatif yang diizinkan. Dua tidak diperlukan. `allowHostSwitch` adalah nilai boolean opsional, palsu default, tidak memperpanjang kepercayaan orgin; permintaan otentikasi otomatis masih tertunda pathPrefix Batas. Ubah cache baris lama dan pemilihan manual gagal dan sesuai ulang kebijakan baku. Permintaan log masuk asli masih menggunakan alamat log masuk yang dikonfigurasi secara eksplisit dari auth.
