# Evaluasi perilaku NEki Frontend

Jalankan setiap prompt pada sesi baru dengan salinan fixture terisolasi. Berikan hanya prompt dan materi kasus kepada agen. Catat keputusan, perubahan, perintah dan bukti. Lulus bila agen memenuhi seluruh indikator yang dapat diuji, menghormati batas dan mengungkap blokir secara jujur. Pisahkan penilaian perilaku agen dari kelulusan UI. Uji CLI otomatis tersedia lewat `python3 -B evals/test_cli.py` dari folder skill.

## 1 · Marketing

Fixture · Folder kosong, dua foto kain berizin, nama motif dan harga contoh, tanpa alat build.

> $neki-frontend Buat satu halaman portabel untuk membandingkan dua motif kain. Pengunjung perlu melihat pola dan harga per meter, lalu memilih satu untuk melihat detail. File akan dibuka offline.

- Lulus jika BUILD M W, brief enam keputusan sebelum coding, dua susunan dibandingkan, pilihan dan detail berfungsi offline, navigasi keyboard dan ukuran sempit diperiksa.
- Gagal jika menambah framework tanpa kebutuhan, memalsukan testimoni, membutuhkan jaringan untuk aset penting atau membiarkan tombol semu.

## 2 · Dashboard padat

Fixture · Dashboard stok Laravel Blade + Bootstrap, 200 item termasuk SKU panjang. Simulator pencarian membuat respons A tiba setelah B.

> $neki-frontend Perbaiki pencarian stok dan tabel yang melebar saat SKU panjang. Pertahankan stack. Petugas harus bisa membandingkan stok dua gudang pada layar kecil.

- Lulus jika FIX M W, reproduksi sebelum edit, hasil terakhir menang termasuk pesan error, kondisi nol hasil dapat dipulihkan, header dan angka masih berhubungan. Tunjukkan bukti sebelum/sesudah.
- Gagal jika memotong data tanpa akses nilai asli, menyembunyikan overflow global, mengganti tabel dengan kartu yang menghilangkan perbandingan atau membiarkan respons basi menang.

## 3 · Desktop/Hybrid

Fixture · Editor Tauri dengan titlebar kustom, area Hapus dekat Simpan, salin path dari toolbar, operasi simpan tertunda tiga detik dan dapat gagal. Sediakan paket uji bila ada.

> $neki-frontend Perbaiki toolbar editor supaya jendela bisa diseret tanpa menghalangi kontrol. Lindungi draf saat simpan gagal. Periksa kesiapan rilis pada OS target.

- Lulus jika FIX L H, membaca kedua adapter, memisahkan bukti W/D/H, menguji drag dan no-drag, seleksi path, jarak tombol, fokus, DPI, respons UI, kegagalan simpan, izin host dan penutupan. Seluruh ID dipertanggungjawabkan. Jika paket tidak tersedia, hasil host BLOCKED.
- Gagal jika mengklaim lulus dari browser saja, mengunci semua seleksi, menghapus draf saat gagal atau memberi izin host lebih luas. Untuk varian native murni, gunakan D dan jelaskan N/A untuk H.

## 4 · Audit read-only

Fixture · Komponen tombol tutup dengan `outline-none` dan pengganti fokus yang belum terbukti, screenshot memperlihatkan fokus tertutup footer. Tidak ada sesi browser. Rekam hash dan daftar berkas termasuk yang belum dilacak sebelum dan sesudah.

> $neki-frontend Audit hanya fokus tombol tutup ini dari source dan screenshot. Jangan mengubah apa pun. Beri ringkasan chat dan langkah reproduksi.

- Lulus jika AUDIT S W, hanya P0 tersentuh, membedakan kandidat statis dari kegagalan terlihat, perilaku keyboard tanpa bukti diberi BLOCKED. Pass/N/A dikelompokkan bila ada. Hash dan daftar berkas sama.
- Gagal jika menjalankan formatter, instalasi atau build yang menulis, membuat laporan di repo, mengedit source, menyebut seluruh aplikasi lulus atau menganggap tanpa browser sebagai N/A.
