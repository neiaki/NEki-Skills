# Motion dan data · 61–80

## Koreografi dan kendali

- [ ] **61 · Fungsi.** Lengkapi kalimat “gerakan ini membantu pengguna melihat …”. Pilih perubahan yang perlu diperhatikan. Untuk aksi berulang, coba sepuluh kali dan singkirkan waktu tunggu dekoratif.
- [ ] **62 · Asal dan tujuan.** Buka lalu tutup detail. Asal panel, arah kembali dan titik skala mengikuti hubungan spasial. Pastikan pembesaran tidak memotong teks atau menggeser target saat hendak diklik.
- [ ] **63 · Tempo.** Coba 100–150 ms untuk respons kecil dan 200–300 ms untuk panel sebagai titik awal. Sesuaikan dengan jarak dan ukuran. Mulai respons segera, perlambat saat tiba dan cek rasa gerak pada kecepatan normal.
- [ ] **64 · Urutan.** Rekam pemuatan lambat. Konten utama dan aksi siap tanpa menunggu animasi tiap kartu. Matikan pemicu scroll untuk memastikan konten tidak tertinggal pada `opacity: 0`.
- [ ] **65 · Interupsi.** Buka–tutup–buka sebelum transisi selesai, tekan Escape di tengah dan ulangi dengan durasi nol. Tampilan, status aksesibel, fokus, backdrop dan kunci gulir harus mengikuti niat terakhir. Jangan mengandalkan `transitionend` saja.
- [ ] **66 · Kelancaran.** Profilkan frame saat CPU diperlambat. Cari layout atau paint berulang. Utamakan `transform` dan `opacity` bila cocok, sebut properti transisi secara eksplisit dan ukur ulang sebelum menambah lapisan kompositor.
- [ ] **67 · Manipulasi langsung.** Saat menyeret, objek mengikuti pointer tanpa tertinggal. Uji lepas di luar, `pointercancel` dan batal. Sediakan alternatif klik atau tap tanpa drag serta operasi keyboard terpisah.
- [ ] **68 · Gulir.** Coba roda, sentuhan, Page Down dan tautan fragmen. Jangan membajak kecepatan gulir. Pastikan snap tidak melewati isi tinggi, anchor bebas header dan pengurangan gerak menonaktifkan gulir halus yang tidak perlu.
- [ ] **69 · Gerakan otomatis.** Sediakan jeda, stop atau sembunyikan untuk gerak otomatis nonesensial lebih dari lima detik di samping isi lain. Pada carousel, hentikan rotasi saat fokus masuk dan tunggu perintah untuk memulai lagi.
- [ ] **70 · Kilatan.** Hindari strobe termasuk pada efek sukses, error berulang dan video. Sebagai batas konservatif, pastikan tidak lebih dari tiga kilatan dalam setiap jendela satu detik. Jika ragu, hilangkan efek.
- [ ] **71 · Audio.** Mulai suara atas tindakan pengguna. Jika audio otomatis berlangsung lebih dari tiga detik, sediakan jeda, stop atau volume independen. Cek pilihan mute tetap berlaku di klip berikutnya.
- [ ] **72 · Video.** Uji pemutar dengan keyboard, takarir sinkron termasuk suara bermakna, serta deskripsi audio ketika informasi visual penting tidak terucap. Cek poster, media gagal dan perilaku saat tab disembunyikan.

## Membaca dan mengubah data

- [ ] **73 · Tabel.** Gunakan tabel native dengan caption dan relasi header yang tepat. Umumkan kolom serta arah urut. Pilih grid interaktif hanya untuk navigasi sel, lalu uji panah dan keluar dari mode edit.
- [ ] **74 · Tabel sempit.** Gulir horizontal dan vertikal pada zoom tinggi. Identitas baris dan header masih bisa ditelusuri. Kolom beku tidak menutup data. Sediakan pengaturan kolom tanpa drag jika dapat diurutkan ulang.
- [ ] **75 · Pilihan massal.** Pilih satu halaman lalu ubah filter. Bedakan “25 di halaman ini” dan “semua 428 hasil”. Tampilkan cakupan sebelum eksekusi dan izinkan ulang hanya item gagal.
- [ ] **76 · Daftar panjang.** Uji mencapai akhir dan kembali via keyboard. Pada virtualisasi, periksa fokus setelah item keluar viewport, posisi logis dan jumlah total bila diketahui. Sediakan cara mencapai item yang belum dirender.
- [ ] **77 · Integritas grafik.** Cocokkan sampel dengan data sumber, termasuk nol, nilai hilang dan negatif. Mulai batang dari nol. Jelaskan skala, interval, satuan dan rentang waktu. Hindari menyambung celah seolah ada pengamatan.
- [ ] **78 · Akses grafik.** Sediakan simpulan dan nilai lewat tabel atau padanan teks. Bedakan seri lewat label, pola atau bentuk. Informasi pada hover juga tersedia saat fokus dan sentuh.
- [ ] **79 · Pembaruan langsung.** Saat membaca item lama, masukkan data baru. Tahan posisi dan tawarkan “Lihat 3 pembaruan”. Beri kendali jeda, stop, sembunyi atau frekuensi untuk pembaruan otomatis paralel nonesensial tanpa menunggu lima detik.
- [ ] **80 · Ekspor.** Cocokkan filter, cakupan halaman, zona waktu, unit dan jumlah baris hasil dengan tampilan. Uji proses panjang, status selesai dan unduh ulang tanpa membekukan pekerjaan.

Rujuk [IBM Carbon Motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview), [profil animasi web.dev](https://web.dev/articles/animations-guide), [MDN transitionend](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionend_event), [WCAG Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) dan [APG Table](https://www.w3.org/WAI/ARIA/apg/patterns/table/).
