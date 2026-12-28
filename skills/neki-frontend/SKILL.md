---
name: neki-frontend
description: Gunakan untuk merancang, membangun, mengaudit, atau memperbaiki UI web dan komponen frontend. Checklist 100 poin NEki untuk menghindari AI slop, menguji UX, aksesibilitas, motion, responsivitas, data, dan performa dengan bukti.
---

# NEki Frontend · 100 pemeriksaan

Mulai dari satu kalimat kerja. “Saat stok menipis, pengelola toko perlu menemukan SKU yang akan habis hari ini lalu memesan ulang.” Kalimat ini menentukan apa yang terlihat dulu, apa yang boleh menunggu, dan bagaimana membuktikan tugas selesai.

## Pilih jalur

- **Membangun** — Baca brief, komponen dan token yang ada. Susun isi dengan data representatif sebelum menata gaya. Buat satu alur sampai berhasil dan satu jalan pulih saat gagal. Pertahankan konvensi produk.
- **Audit** — Reproduksi dulu. Urutkan temuan berdasarkan dampak. Pisahkan cacat yang terbukti dari saran selera. Untuk permintaan review saja, berhenti setelah laporan.
- **Memperbaiki** — Catat kondisi awal, ubah bagian penyebab, lalu ulangi skenario yang sama dan cek komponen lain yang berbagi pola tersebut.

Pertimbangkan 01–20 pada setiap tugas sesuai lingkup. Baca modul terkait sebelum implementasi atau penilaian. Gabungkan bila perlu. Untuk audit lengkap, petakan semua 100 termasuk yang tidak berlaku. Jangan menambah fitur hanya agar sebuah poin berlaku.

| Pemicu | Modul |
|---|---|
| Komposisi, merek, teks, tema, media, lokalisasi, desain responsif | [21–40 · Visual dan konten](references/visual.md) |
| Navigasi, dialog, pencarian, form, autentikasi, pembayaran | [41–60 · Interaksi](references/interaksi.md) |
| Gerakan, gestur, video, audio, tabel, grafik, daftar langsung | [61–80 · Motion dan data](references/motion-data.md) |
| API, sesi, cache, keamanan, pengiriman aset, pengujian produksi | [81–100 · Keandalan](references/keandalan.md) |

Contoh pemilihan cepat di luar inti. Untuk tombol salin, cek 46 dan 61–66. Untuk filter pesanan di drawer, cek 41–45, 48–50, 61–66, 73–75 dan 81. Untuk halaman produk, cek 21–40, 59–60, 69–72 dan 91–96 sesuai isi.

## Inti · arah dan uji anti-AI-slop

Di sini *AI slop* berarti hasil generik yang mengabaikan pekerjaan, materi, atau identitas produk. Nilai dampak yang tampak. Jangan menebak pembuatnya dari gaya.

- [ ] **01 · Tugas.** Sebutkan pengguna, pemicu, tindakan dan bukti selesai. Jika brief samar, nyatakan asumsi terkecil yang mengubah desain.
- [ ] **02 · Bahan asli.** Inventarisasi tulisan, aset, komponen dan data yang tersedia. Tandai contoh sebagai simulasi. Jangan karang klien, testimoni, angka dampak atau sertifikasi.
- [ ] **03 · Struktur.** Untuk desain baru, bandingkan dua susunan isi yang benar-benar berbeda. Pilih berdasarkan hal yang perlu dilihat bersamaan dan yang harus tetap terjangkau di ponsel.
- [ ] **04 · Uji tukar logo.** Tutup nama merek. Tunjuk objek, istilah atau alur yang menjelaskan produk. Jika halaman masih cocok untuk tiga bisnis lain, perbaiki isi dan urutannya dulu. Komponen standar boleh tetap familier.
- [ ] **05 · Uji pandangan pertama.** Kecilkan tangkapan layar hingga seperempat ukuran. Temukan pusat perhatian, lalu baca ukuran penuh. Judul, bukti dan aksi yang menonjol harus mendukung tujuan yang sama.
- [ ] **06 · Uji pengurangan.** Matikan satu lapis dekorasi per percobaan, misalnya glow, gradien, kartu bersarang, badge atau animasi masuk. Pertahankan bila memperjelas kelompok, perhatian, respons atau karakter merek.
- [ ] **07 · Jejak produk.** Pilih satu detail yang berasal dari kebutuhan nyata, misalnya garis batas waktu kirim pada antrean. Cek detail itu saat data kosong, padat dan di layar kecil.
- [ ] **08 · Bahasa tindakan.** Baca tombol tanpa paragraf pendamping. Ganti “Mulai sekarang” dengan akibat yang tepat seperti “Buat faktur”. Pakai istilah yang sama hingga konfirmasi.

**Contoh keputusan.** Pada kasir, bandingkan grid produk dengan daftar hasil pindai. Bila kasir memakai pemindai, biarkan fokus di input SKU, sorot baris terakhir dan tampilkan total di tombol bayar. Bila pelanggan memilih kue dari foto, grid foto dan ukuran porsi lebih berguna. Keduanya bisa memakai warna serta font yang sama.

## Inti · pengalaman yang dapat dibuktikan

- [ ] **09 · Alur nyata.** Jalankan aksi utama, sekunder dan kembali hingga hasilnya terlihat. Hilangkan tautan kosong dan tombol palsu. Nyatakan batas prototipe secara eksplisit.
- [ ] **10 · Keadaan kontrol.** Bandingkan normal, hover bila tersedia, fokus, ditekan, dipilih, sibuk dan nonaktif. Bedakan pilihan menetap dari tekanan sesaat. Jelaskan cara membuka aksi terkunci.
- [ ] **11 · Keadaan isi.** Coba muat lambat, nol, satu, banyak dan gagal. Jaga ruang saat memuat. Bedakan penggunaan pertama dari hasil filter kosong dan kegagalan layanan. Beri langkah lanjut yang sesuai.
- [ ] **12 · Semantik.** Periksa pohon aksesibilitas. Gunakan tautan untuk tujuan, tombol untuk aksi, judul bertingkat dan landmark untuk halaman. Sediakan jalur melewati navigasi berulang.
- [ ] **13 · Nama dan status.** Pastikan nama aksesibel memuat label terlihat. Beri nama kontrol ikon, sembunyikan ikon dekoratif, dan verifikasi peran, nilai serta status berubah di pembaca layar.
- [ ] **14 · Keyboard.** Selesaikan alur dengan Tab, Shift+Tab, aktivasi dan tombol pola terkait. Fokus terlihat, urut, bisa keluar, dan tidak tertutup header atau bilah bawah.
- [ ] **15 · Kontras.** Ukur pasangan aktual termasuk di atas foto. Target AA teks biasa 4,5:1, teks besar 3:1, petunjuk visual esensial kontrol aktif dan grafik 3:1 terhadap warna bersebelahan. Tambah isyarat selain warna.
- [ ] **16 · Sasaran.** Ukur area yang menerima klik. Utamakan 44×44 CSS px untuk sentuhan. WCAG 2.2 AA 2.5.8 menetapkan 24×24 CSS px atau pengecualian terdokumentasi seperti jarak yang memenuhi syarat.
- [ ] **17 · Reflow.** Cek 320 CSS px atau lebar awal 1280 pada zoom 400%, serta pembesaran teks 200% secara terpisah. Batasi gulir dua arah pada isi yang memerlukannya seperti peta.
- [ ] **18 · Tekanan isi.** Masukkan nama dua kali panjang biasa, URL tanpa spasi, nilai nol dan angka miliaran. Nilai penting tetap dapat dibaca utuh, tombol tetap terjangkau.
- [ ] **19 · Gerak minimum.** Aktifkan `prefers-reduced-motion: reduce`. Hilangkan perpindahan nonesensial di CSS dan JS. Hasil, orientasi dan umpan balik tetap jelas tanpa animasi.
- [ ] **20 · Bukti.** Ulang alur utama dan jalur gagal di browser. Untuk halaman, tinjau 320, 768, 1440 CSS px serta lebar saat susunan berubah. Untuk komponen, uji juga dalam wadah tersempit. Bandingkan tangkapan layar ponsel dan desktop.

## Menutup pekerjaan

Jalankan skrip proyek yang relevan dari tes terdekat hingga lint, pemeriksaan tipe dan build sesuai dampak. Catat perintah dan hasil. Jika hanya tersedia gambar, nilai yang tampak. Tandai perilaku, ukuran, dan metrik yang belum diukur sebagai **belum diuji**.

Laporkan **ID · status · lokasi dan kondisi · bukti · dampak · perbaikan atau uji ulang**. Gunakan *lulus*, *gagal*, *belum diuji*, atau *tidak berlaku* beserta alasan. Dahulukan kehilangan data, hambatan tugas dan akses, lalu masalah keterbacaan dan polesan. Jangan merata-ratakan kegagalan kritis menjadi skor tinggi.

> 14 · gagal · Checkout, 320 px, Tab setelah alamat · bilah Bayar menutup fokus kode pos · pengguna keyboard kehilangan posisi · tambah ruang gulir bawah dan ulangi Tab dua arah.

Landasan untuk penilaian visual dan aksesibilitas tersedia di [Anthropic](https://claude.com/resources/articles/improving-frontend-design-through-skills), [OpenAI](https://developers.openai.com/api/docs/guides/frontend-prompt) dan [WCAG 2.2](https://www.w3.org/TR/WCAG22/). Uji desain NEki adalah heuristik. Checklist ini tidak membuktikan kepatuhan WCAG penuh.
