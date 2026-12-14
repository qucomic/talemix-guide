# Host cadangan (backupHosts)

Gunakan hanya gambar cermin dari situs yang sama yang sesuai dengan sintaks path, ID kerja, ID bab dan antarmuka. Sebuah situs web terpisah dengan template yang sama tapi data yang berbeda harus tetap menggunakan aturan yang berbeda.

```json
{
  "host": "https://www.example.com",
  "backupHosts": ["https://mirror.example.net", "https://mirror.example.org"]
}
```

`backupHosts` dapat dibuang, hingga 8. Isi dalam sumber penuh HTTP (S), jalan yang tidak termasuk, parameter, klip, kode akun; nama domain berulang akan ditimbang dan dihapus. HTTPS stasiun utama tidak mengijinkan HTTP nama domain backup. Halaman penyuntingan dapat diisi dengan nama domain untuk setiap baris dan sebuah grup diekspor.

## AutoSelection

- Ketika permintaan untuk dalam stasiun peluncuran pertama kali diluncurkan, stasiun utama dan nama domain backup dikeluarkan dengan cahaya, deteksi tidak didukung dari GET. Gunakan paragraf respon hanya, tanpa mengirimkan pencarian, log, atau bentuk lain dari bisnis, dan tanpa menyimpan deteksi Cookie. Orang pertama yang kembali ke respon normal dipilih, dan keadaan kesalahan, diidentifikasi validasi halaman ruang bukan respon normal.
- Aturan yang sama juga meminta berbagi alamat. Sesi saat ini menggunakan cache slide 10 menit dan terus meminta ekstensi; ini tidak diulang untuk setiap gambar sampai itu menganggur untuk waktu yang lama, jika cache gagal, atau jika itu diuji ulang pada inisiatif sendiri. Pilih kembali setelah re-enacting aplikasi dan mengatur reservasi secara manual.
- Hanya menghubungkan / timeout / TLS malfungsi dan 408, 502, 503, 504 dapat memicu seleksi ulang dan tes ulang untuk tubuh yang tidak diminta GET / HEAD. 401, 403, 403, 429, login / validasi error, dan resolusi kosong tidak akan memicu tes ulang.
- Publik JSON/ Bentuk POST Sebuah query juga dapat diajukan sekali ke domain yang dipilih, tetapi tidak akan otomatis dimainkan kembali sebagai hasil dari kegagalan. Ini berisi nomor akun, sandi, frasa Token, sebuah permintaan non-transparan dan efek samping lainnya. Alamat asli dipertahankan secara baku dan secara jelas diotorisasi di seluruh sumber; ini secara manual tetap dan tidak mempengaruhi batas otentikasi. `auth` Alamat dari pernyataan dispesifikasikan.
- Halaman pertama deteksi bukan validasi dari halaman bisnis: jika halaman pertama telah gagal (misalnya akses memerlukan log -in atau kode otentikasi), alamat asli dipertahankan untuk mencoba permintaan bisnis; pengguna juga dapat secara manual memperbaiki nama domain yang dikenal. Ukuran deteksi hanya respons saat ini dan tidak menjamin tingkat penyerapan selanjutnya atau konsistensi konten.

## Alamat dan sertifikat

Hanya sumber dalam daftar stasiun / back- up utama diminta untuk ditulis ulang, dengan path, kode, parameter, dan klip yang ditahan; link relatif terus dianalisis dari saat ini baseUrl dan lapisan transfer dihapus ke sumber yang dipilih. Ketiga pihak CDN, eksternal API jangan tulis ulang. In-station gambar dan sumber daya saat ini tetap pada alamat yang sama; pihak ketiga langsung diakses dalam halaman asli atau sumber daya URL jangan memperluas daftar ini.

Swinters sebelum otentikasi disuntikkan. Cookie, Autoration, Host dan header otentikasi yang dinyatakan tidak diteruskan dari sumber asli; header otentikasi dievaluasi kembali menurut tujuan yang sebenarnya `auth.inject.origins` dan pathPrefix, dan Cookie disimpan menurut sumber masing-masing. Nama domain backup tidak secara otomatis memasuki jangkauan trust. Di mana parameter login atau sensitif ada di tempat, pemilihan otomatis tidak termasuk sumber yang tidak sah dan mempertahankan sumber asli; permintaan ganti nama asli ke mode yang tidak dapat dikembalikan ke alamat asli. Nama asli yang tidak dapat dipertahankan pada berkas asli.

## Pemilihan Manual

Dalam aplikasi lain yang dikelola oleh aturan, aturan dengan nama domain backup akan muncul sebagai pilihan Casterwire. Mendukung otomatis, stasiun utama tetap atau tetap nama domain akan menampilkan baris penggunaan saat ini dan alamat, dan dapat diuji ulang dalam mode otomatis. Tetap dan kemudian tidak melompat secara otomatis. Aturan yang dilindungi terus menyembunyikan nama domain dan menampilkan hanya nomor baris tetap: baris 1 (stasiun utama), baris 2....

Pengaturan manual disimpan oleh aturan dan konfigurasi nama domain utama, dan aturan JSON tidak ditulis kembali. Pilihan tetap lama tidak diikuti ketika nama domain utama diubah.

## Kebijakan baku bagi aturan otentikasi

`auth` (termasuk aturan login lama yang kompatibel URL) yang dikonfigurasi untuk menggunakan stasiun utama secara baku, tanpa mendeteksi atau mengubah baris back-up. Pengguna masih dapat mengatur baris secara manual dalam "seleksi baris"; sertifikat otentikasi harus memenuhi asal target / pathPrefix batas, dan Cookie tidak akan menyalin seluruh domain. Aturan auth yang tidak dikonfigurasi mempertahankan pemilihan otomatis.

Atur hanya ketika pengguna telah mengkonfirmasi sistem otentikasi berbagi cermin `auth.allowHostSwitch: true` Dan... `auth.inject[].origins` atau WebView masuk Login. `origins` Ini jelas menyatakan sumber alternatif diperbolehkan. Dua tidak diperlukan. `allowHostSwitch` adalah sebuah pilihan nilai boolean, default false, tidak memperpanjang kepercayaan orgins; permintaan otentikasi otomatis masih tertunda pathPrefix Limit. Ubah cache baris lama dan seleksi manual untuk gagal dan menerapkan ulang permintaan log masuk yang asli. Permintaan secara baku masih tertunda. Permintaan secara otomatis masih tertunda. Permintaan log masuk secara otomatis masih tertunda.
