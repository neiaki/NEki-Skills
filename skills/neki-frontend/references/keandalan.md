# Keandalan · 81–100

Gunakan lingkungan uji dan data sintetis untuk mutasi atau gangguan jaringan. Jika hanya punya akses ke frontend, nyatakan jaminan server yang masih perlu diverifikasi.

## Jaringan dan kepercayaan

- [ ] **81 · Balapan respons.** Buat kueri A lambat dan B cepat, lalu selesaikan A terakhir. Batalkan atau abaikan hasil usang. Isi, error dan indikator sibuk tetap milik B.
- [ ] **82 · Pengiriman ganda.** Uji Enter dan klik beruntun. Cegah duplikasi selama menunggu. Untuk transaksi yang timeout, periksa status dan dukungan idempotensi server sebelum mengulang. Jangan menyatakan gagal jika hasil belum diketahui.
- [ ] **83 · Optimisme.** Paksa mutasi optimistis ditolak setelah perubahan kedua. Pulihkan hanya perubahan gagal dan selaraskan dengan server. Tunda klaim sukses untuk dampak yang sulit dibalik.
- [ ] **84 · Koneksi buruk.** Bedakan lambat, putus, dan kegagalan layanan berdasarkan bukti. Tampilkan data yang masih layak dipakai, tindakan yang tersedia dan cara mencoba lagi tanpa menghapus input.
- [ ] **85 · Cache.** Ubah detail lalu kembali ke daftar dan ringkasan. Invalidasi semua tampilan terkait. Tampilkan usia data bila menentukan keputusan. Uji refresh manual dan isolasi cache antar akun.
- [ ] **86 · Konflik.** Edit objek sama dari dua tab. Tangani konflik versi seperti `If-Match` yang ditolak tanpa menimpa diam-diam. Setelah koneksi real-time pulih, cek kejadian terlewat atau ganda.
- [ ] **87 · Sesi.** Uji login ulang dan logout lintas tab. Bersihkan informasi privat dan pulihkan draf yang aman hanya untuk pemiliknya. Untuk batas waktu, cek opsi mematikan, menyesuaikan atau memperpanjang serta pengecualian WCAG 2.2.1. Pada opsi perpanjangan, beri peringatan dengan waktu respons ≥20 detik dan izinkan setidaknya sepuluh perpanjangan.
- [ ] **88 · Hak akses.** Bandingkan akun uji dengan peran berbeda. Sembunyikan aksi yang tidak berlaku atau jelaskan syaratnya. Periksa bukti otorisasi server per permintaan. Menyembunyikan tombol saja tidak menjamin akses.
- [ ] **89 · Batas kepercayaan.** Tinjau bundle untuk rahasia, rendering HTML atau SVG tak tepercaya, validasi tujuan pengalihan, kebijakan CSP dan atribut cookie sesi sesuai arsitektur. Hindari menyalin nilai sensitif ke laporan.
- [ ] **90 · Privasi.** Minta izin saat fungsi dipakai dan uji penolakan. Untuk pelacakan berbasis persetujuan, periksa jaringan sebelum memilih, setelah menolak dan setelah mencabut izin. Beri pilihan terima dan tolak setara serta akses ulang preferensi.

## Pengiriman dan pengukuran

- [ ] **91 · LCP.** Identifikasi elemen aktual per viewport. Untuk gambar LCP, pastikan ditemukan awal, ukuran file tepat, `srcset` dan `sizes` sesuai serta tanpa lazy loading. Gunakan prioritas tinggi atau preload hanya jika jejak jaringan mendukungnya.
- [ ] **92 · Stabilitas.** Muat dingin dengan font dan media lambat. Cadangkan ukuran gambar, iklan dan skeleton. Cocokkan metrik font fallback. Temukan sumber pergeseran lewat rekaman layout shift.
- [ ] **93 · Respons interaksi.** Rekam mengetik, membuka menu dan mengurutkan daftar besar. Pisahkan waktu menunggu thread utama, handler dan render. Pecah pekerjaan berat dan ukur ulang pada perangkat setara.
- [ ] **94 · Anggaran rute.** Bandingkan transfer JS, tugas panjang dan rantai permintaan dengan baseline proyek. Muat fitur berat saat perlu, hindari waterfall yang bisa paralel. Cek dampak skrip pihak ketiga dan anggaran CI bila tersedia.
- [ ] **95 · Hydration.** Perlambat JS, ketik dan aktifkan kontrol sebelum hidrasi selesai. Nilai tetap utuh, aksi tidak hilang atau dijalankan dua kali. Cek perbedaan markup server dan klien karena waktu, tema atau locale.
- [ ] **96 · Identitas halaman.** Untuk halaman publik, periksa judul unik, heading utama, deskripsi, canonical, favicon dan pratinjau berbagi dari HTML yang diterima crawler. Cocokkan data terstruktur dengan isi terlihat bila dipakai.
- [ ] **97 · Isolasi gagal.** Simulasikan widget gagal, skrip pihak ketiga tak tersedia dan chunk lama setelah rilis. Bagian lain tetap bekerja. Beri cara pulih tanpa siklus reload atau hilangnya draf.
- [ ] **98 · Metrik lapangan.** Nilai p75 terpisah untuk seluler dan desktop. Sasaran baik LCP ≤2,5 dtk, INP ≤200 ms, CLS ≤0,1. Sebut sumber, rentang dan kecukupan sampel. Jika hanya ada hasil lab, tandai p75 lapangan belum diuji.
- [ ] **99 · Matriks manual.** Ikuti dukungan browser proyek. Uji alur berisiko pada mesin browser berbeda, perangkat sentuh, keyboard dan pembaca layar yang tersedia. Catat kombinasi nyata, emulasi serta celah cakupan.
- [ ] **100 · Regresi.** Reproduksi masalah sebelum perbaikan. Tambahkan tes perilaku dengan role dan nama bila bermanfaat. Stabilkan waktu, font dan data untuk perbandingan visual. Tinjau selisih sebelum memperbarui baseline. Lengkapi pemindai aksesibilitas dengan pengujian manual.

Rujuk [Web Vitals](https://web.dev/articles/vitals), [optimasi LCP](https://web.dev/articles/optimize-lcp), [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) dan [WCAG Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html).
