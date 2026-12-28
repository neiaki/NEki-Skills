# Interaksi · 41–60

## Menemukan dan berpindah

- [ ] **41 · Navigasi.** Masuk lewat halaman dalam. Tunjukkan posisi dengan `aria-current`, judul atau breadcrumb sesuai kedalaman. Buka submenu dengan tombol berstatus `aria-expanded` tanpa bergantung pada hover.
- [ ] **42 · URL.** Buka tautan di tab baru dan muat ulang. Pulihkan filter, urutan, tab dan halaman yang layak dibagikan. Keluarkan rahasia dan pencarian sensitif dari URL.
- [ ] **43 · Riwayat.** Dari daftar panjang, buka detail lalu Back dan Forward. Pulihkan item, fokus, filter dan posisi gulir termasuk setelah pemulihan bfcache. Pada rute baru beri judul dan titik orientasi yang sesuai.
- [ ] **44 · Pencarian.** Coba kode persis, frasa, salah ketik dan nol hasil. Pertahankan kueri untuk dikoreksi. Untuk filter gabungan tampilkan logika pilihan, hapus satu atau semua, dan reset halaman yang sudah tidak valid.
- [ ] **45 · Saran.** Di combobox, coba panah, Enter, Escape, Tab dan input IME. Umumkan opsi aktif, jangan kirim saat komposisi teks. Menutup daftar tidak menghapus ketikan.
- [ ] **46 · Umpan balik.** Setelah salin atau bagikan, tunggu hasil API sebelum menyatakan berhasil. Sediakan teks yang dapat disalin jika izin ditolak. Umumkan status biasa secara sopan sekali. Simpan pesan penting dan aksi pemulihan hingga terjangkau.
- [ ] **47 · Pintasan.** Tampilkan pemicu biasa untuk palet perintah. Uji benturan OS dan browser. Pintasan karakter tunggal dapat dimatikan, dipetakan ulang dengan modifier atau hanya aktif saat komponennya fokus.
- [ ] **48 · Modal.** Beri nama dialog, pindahkan fokus ke posisi aman, buat latar inert, uji Tab dua arah dan Escape. Saat ditutup, pulihkan gulir serta fokus ke pemicu atau penerus logis jika pemicu terhapus.
- [ ] **49 · Panel nonmodal.** Bila tugas perlu membandingkan isi di belakang, biarkan pengguna berpindah dari panel ke halaman dan kembali. Uji ulang jika panel berubah menjadi modal di ponsel.
- [ ] **50 · Tooltip.** Munculkan lewat fokus dan hover. Gerakkan pointer ke isinya tanpa membuatnya hilang. Escape menutup tanpa memindahkan fokus. Letakkan tautan interaktif dalam popover yang bisa dioperasikan.

## Mengisi dan memutuskan

- [ ] **51 · Masukan.** Kaitkan label tetap, petunjuk format, unit dan kewajiban ke field. Coba autofill, paste dan keyboard virtual. Gunakan `inputmode` yang sesuai tanpa membuang nol awal nomor identitas.
- [ ] **52 · Validasi.** Coba dua kesalahan berjauhan. Setelah submit, fokuskan ringkasan bertaut atau field bermasalah pertama untuk kasus sederhana. Cocokkan pesan inline dengan ringkasan, jelaskan koreksi dan pertahankan jawaban benar.
- [ ] **53 · Autentikasi.** Coba pengelola sandi dan tempel OTP penuh. Sediakan alternatif bila verifikasi menuntut hafalan atau teka-teki. Uji kode kedaluwarsa, kirim ulang dan kembali ke tujuan semula.
- [ ] **54 · Langkah bertahap.** Ubah jawaban awal dari layar tinjauan. Pertahankan data yang masih berlaku, tandai jawaban yang perlu diperiksa ulang dan hindari meminta data sama dua kali tanpa alasan.
- [ ] **55 · Draf.** Uji keluar saat ada perubahan, simpan gagal dan kembali setelah login. Tampilkan status simpan yang benar. Peringatkan bila data berisiko hilang dan ikuti batas penyimpanan data sensitif.
- [ ] **56 · Berkas.** Nyatakan jenis dan ukuran sebelum memilih. Coba picker tanpa drag, file salah, batal dan ulang satu file dari beberapa. Tampilkan progres yang benar. Verifikasi penolakan server terpisah dari cek klien.
- [ ] **57 · Aksi berisiko.** Untuk hapus, jelaskan objek, jumlah dan konsekuensi. Pilih konfirmasi sebelum aksi permanen atau Undo yang benar-benar memulihkan. Bedakan toggle langsung dari perubahan yang masih perlu disimpan.
- [ ] **58 · Bantuan.** Coba pengguna baru dan pengguna kembali. Berikan contoh dekat tugas pertama, izinkan melewati tur dan buka kembali bantuan dari lokasi konsisten.
- [ ] **59 · Perbandingan.** Sejajarkan fitur dan satuan harga antaropsi. Tunjukkan periode, biaya berulang dan dasar skor ulasan. Cek harga setelah mengganti jumlah atau periode.
- [ ] **60 · Checkout.** Perlihatkan biaya lengkap sedini mungkin dan total akhir sebelum komitmen. Izinkan meninjau serta mengoreksi. Uji jalur tamu bila tersedia, penolakan tambahan, batal dan hasil pembayaran tertunda.

Rujuk [pola widget APG](https://www.w3.org/WAI/ARIA/apg/patterns/), [ringkasan kesalahan GOV.UK](https://design-system.service.gov.uk/components/error-summary/) dan [autentikasi aksesibel](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html).
