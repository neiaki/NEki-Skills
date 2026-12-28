# QA · Catatan audit NEki

Catat lingkup perubahan atau review, revisi, alur, mode, renderer, OS, toolkit/browser, tema yang didukung, perintah awal dan batas lingkungan. Gunakan data uji tanpa PII. Untuk mutasi berisiko gunakan fixture atau sandbox transaksi.

## Matriks uji

- **Web** · Uji 390, 768 dan 1440 CSS px pada light dan dark yang didukung. Jika dua tema didukung ada enam kombinasi. Di tiap kombinasi, buka layar, jalankan tugas utama, satu kondisi gagal dan pulihkan. Uji Tab maju/mundur, fokus, aktivasi dan Escape sesuai widget. Simpan screenshot atau bukti inspeksi per kombinasi. Tambahkan 320 CSS px untuk reflow dan uji pembesaran teks 200% terpisah. Catat tinggi viewport, browser dan emulasi.
- **Desktop** · Pakai aplikasi nyata di OS sasaran. Uji minimum yang didukung, ukuran normal dan maksimum/restore untuk tiap tema. Uji skala 100/150/200% atau padanan yang tersedia. Catat unit logis, toolkit dan versi. Uji keyboard, aksesibilitas OS, perubahan jendela, dialog, I/O lambat dan keluar. Jangan menilai native dari viewport web.
- **Hybrid** · Periksa host dan WebView terpaket. Uji ukuran web yang didukung jendela. Bila ukuran lebih kecil dari batas produk, catat N/A untuk ukuran itu dan uji batas minimum. Jika UI juga dikirim sebagai situs, jalankan matriks web penuh di browser terpisah.
- **Semua** · Bandingkan gerak normal dan reduced motion, cek nama/peran/nilai dengan alat aksesibilitas dan coba pembaca layar yang tersedia. Simulasikan timeout, kosong atau data ekstrem sesuai fitur. Uji interupsi, fokus setelah tutup dan satu jalur regresi berdekatan.
- **Build dan runtime** · Ikuti skrip proyek dan package manager terkunci. Rekam perintah, kode keluar, ringkasan, console, request gagal tak terduga atau log aplikasi. Pisahkan kegagalan sengaja dari regresi. Contoh, HTML statis tanpa build memakai pemeriksaan markup/JS yang tersedia dan uji browser. Tidak perlu menambahkan npm. Untuk desktop periksa paket rilis bila termasuk target.

## Tabel kerja

Isi baris sesuai temuan. Gandakan ID untuk kondisi yang berbeda. Pada audit penuh sertakan semua ID. Untuk audit terbatas sebut rentang yang dinilai, catat semua P0, lalu temuan dan bukti terkait. Dalam ringkasan, kelompokkan ID dengan status dan bukti sama. Pisahkan setiap kegagalan. Hapus baris contoh saat melaporkan.

| ID | Status Pass/Fail/N/A | Catatan Bukti |
|---|---|---|
| FE-084 | Pass | Contoh simulasi · Chromium 390×844 light · Esc menutup modal lalu fokus kembali ke Bayar · rekaman kasus A |
| FE-083 | Fail | Contoh simulasi · 768×1024 dark · Tab dari alamat menempatkan fokus di bawah footer · koreksi inset lalu uji ulang |
| FE-091 | N/A | Contoh simulasi · Swing murni, tidak ada hidrasi |
| FE-141 | | BLOCKED · Contoh simulasi · runner tanpa sesi grafis sehingga pohon aksesibilitas OS belum diperiksa |

- **Pass** hanya setelah ada bukti yang sesuai. Screenshot tidak membuktikan keyboard, runtime atau performa lapangan.
- **Fail** berarti pelanggaran teramati. Sertakan langkah reproduksi, dampak dan bukti. Setelah perbaikan simpan hasil awal dan hasil ulang.
- **N/A** hanya jika fitur, platform atau kondisi memang di luar kontrak. Sebut alasannya. Tema tunggal yang disengaja tidak perlu ditambah.
- **Status kosong + BLOCKED** berarti belum diuji. Sebut hambatan dan pemeriksaan tersisa. Ketiadaan akses, perangkat, sampel atau alat tidak sama dengan N/A. Bila sebagian bukti hilang, pecah baris per kondisi.

## Putusan

Laporkan P0 dan P1 yang gagal atau belum diuji lebih dulu. Jangan mengklaim lulus jika masih ada P0/P1 yang berlaku tanpa bukti lulus. Bedakan “selesai mengaudit” dari “UI lulus”. Sebut saran P2 terpisah. Dalam review saja, berikan rekomendasi tanpa mengubah kode. Dalam implementasi, perbaiki penyebab dan ulangi matriks terdampak serta satu alur di sebelahnya. Jangan menghitung skor rata-rata yang menyembunyikan kegagalan kritis.
