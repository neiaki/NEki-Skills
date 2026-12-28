---
name: neki-frontend
description: Rancang, bangun, audit atau perbaiki UI web, desktop dan hybrid lintas bahasa, framework dan sistem gaya. Gunakan untuk pilihan teknologi UI, anti-AI-slop, komponen, UX, aksesibilitas, ikon, motion, state dan QA. Tidak untuk tugas backend atau CLI murni.
---

# NEki Frontend

Pilih aturan dari bukti proyek. Jangan mengganti toolkit, menambah fitur atau memasang dependensi hanya untuk memenuhi checklist. Jika permintaan hanya pertanyaan atau review, jawab atau laporkan temuan tanpa mengedit.

## Step 1 · Repo discovery dan klasifikasi UI

Baca instruksi terdekat, status Git dan perubahan yang perlu dilindungi. Telusuri manifest, lockfile, entry point, satu layar sejenis, primitive, token, tema, skrip dan platform sasaran. Jika hanya ada brief atau screenshot, tulis batas bukti. Jika proyek baru, sebut asumsi yang mengubah pilihan teknis.

**Tentukan renderer dari kode yang menggambar layar, bukan bahasa backend.**

| Jalur | Bukti dan tindakan |
|---|---|
| Web (W) | Halaman statis, template server, komponen browser atau gabungan. Periksa markup, gaya dan perilaku yang benar-benar dikirim. |
| Native desktop (D) | Jendela dan kontrol toolkit OS atau lintas platform. Ikuti API kontrol, layout, aksesibilitas dan event loop toolkit. Jangan tambahkan DOM, ARIA atau CSS web. |
| Hybrid (H) | Shell desktop dengan tampilan web. Terapkan W pada isi web, D pada host dan H pada jembatan. Uji aplikasi terpaket. |

### Pilih teknologi dari kebutuhan

1. **Mulai dari permintaan dan proyek yang ada.** Ikuti pilihan eksplisit pengguna. Jika tidak diminta migrasi, pertahankan arsitektur, bahasa, runtime, pengelola paket, tema dan pustaka UI yang dipakai layar terkait. Jika permintaan tampak bertentangan dengan proyek, periksa apakah ini modul baru atau migrasi sebelum mengganti fondasi.
2. **Pisahkan keputusan.** Telusuri rute → template atau komponen → HTML/widget akhir → sumber gaya → aksi dan respons. Bedakan server, renderer, interaktivitas, CSS, komponen dan alat build. Kehadiran satu paket di lockfile, termasuk dependensi transitif, tidak membuktikan penggunaannya pada layar itu.
3. **Proyek baru tanpa stack pilihan.** Pilih solusi paling sederhana yang memenuhi distribusi, hosting, perubahan konten, akses data, kebutuhan offline dan kompetensi tim. Bila ada beberapa kandidat masuk akal, bandingkan dua secara singkat dengan kriteria yang sama. Sebut alasan dan satu konsekuensi pilihan, lalu lanjutkan. Jangan memilih karena tren, contoh di sini atau kebiasaan generator.
4. **Jangan memasang satu paket teknologi otomatis.** Permintaan “pakai web server” cukup dilayani server statis jika hanya menyajikan file. Cek syarat kompatibilitas framework. Pilih runtime, gaya dan komponen secara terpisah jika ada beberapa opsi. Pertahankan sistem yang ada saat audit. Pada proyek baru gunakan CSS atau kontrol platform yang cukup sebelum menambah dependensi.

| Kebutuhan tanpa batasan lain | Titik awal, bukan kewajiban |
|---|---|
| Satu halaman portabel, sedikit perilaku, tanpa build | HTML/CSS dan skrip seperlunya |
| Banyak halaman berbagi layout, artikel, dokumentasi, konten Markdown atau CMS | Pertimbangkan Astro sebagai pilihan awal untuk situs berorientasi konten. Bandingkan dengan generator atau template server yang sudah tersedia. |
| Form, CRUD, sesi dan validasi dimiliki server | Gunakan template server dari ekosistem tim. Tambahkan interaksi lokal bila perlu. |
| Aplikasi interaktif dengan banyak rute dan data | Tentukan dulu kebutuhan SSR, cache, state URL dan deployment. Pertimbangkan ekosistem tim, misalnya Nuxt untuk Vue, SvelteKit untuk Svelte, Next.js untuk React atau TanStack Start untuk routing bertipe dan fungsi server. Gunakan solusi server yang ada bila mencukupi. |
| Aplikasi desktop | Pilih toolkit menurut OS target, kebutuhan integrasi dan distribusi. Jangan memilih WebView hanya agar bisa memakai CSS. |

Saat alat atau framework tidak tercantum, gunakan kontrak perilaku FE yang sama dan cari padanan di dokumentasi versi proyek. Jangan menganggap daftar contoh sebagai batas dukungan.

**Tentukan mode per tugas.** Gabungkan mode bila layar campuran. Contoh, kasir memakai A untuk daftar, C untuk total dan F untuk pembayaran. Pilih satu tugas utama saat prioritas bersaing.

| Mode | Bukti selesai | Pengecualian lazim |
|---|---|---|
| M · Marketing / Editorial | Tawaran, contoh produk dan tindakan lanjut terbaca | Artikel boleh tanpa CTA transaksi atau dashboard |
| A · Dashboard / App | Pengguna menemukan objek, mengubahnya dan melihat hasil | Editor boleh memakai kanvas penuh dan toolbar padat |
| C · E-commerce / Catalog | Pengguna membandingkan satuan dan memahami harga akhir | Katalog tanpa penjualan tidak memerlukan pembayaran |
| F · Auth / Form | Pengguna dapat memperbaiki kesalahan dan melanjutkan | Login tak perlu URL berisi data, hero atau penyimpanan rahasia |

## Step 2 · Mandatory P0 hard rules

Setiap P0 berikut wajib dinilai sesuai ruang lingkup. Tanpa pemicu, catat N/A beserta alasan. Bukti kurang berarti belum terverifikasi. W mencakup isi WebView, D mencakup host desktop dan H khusus hybrid. Aturan tanpa kode berlaku lintas platform jika fiturnya ada.

- **FE-001** Periksa instruksi, perubahan lokal, manifest, versi terkunci, titik masuk UI, token dan satu komponen sejenis. Catat berkas yang menjadi dasar keputusan atau kondisi proyek baru.
- **FE-002** Tetapkan renderer dan mode per alur. Sebut pengguna, tugas dan bukti selesai, misalnya kasir memindai SKU hingga total berubah.
- **FE-003** Tolak dekorasi otomatis yang mengaburkan tugas. Matikan glow, blur atau ornamen dominan satu per satu. Pertahankan jika ada fungsi atau alasan merek yang dapat ditunjukkan.
- **FE-004** Tolak kloning templat yang tak sesuai tugas. Periksa asal setiap angka, logo, status dan demo terminal. Tandai simulasi dekat datanya, hapus klaim tanpa dasar.
- **FE-005** Jalankan setiap aksi yang berubah sampai hasilnya. Hapus kontrol kosong atau jelaskan prasyarat saat dinonaktifkan. Simulasi lokal harus berlabel dan tidak boleh mengaku telah mengirim atau menagih.
- **FE-011** Bedakan permukaan yang benar-benar ada. Saat popover terbuka, tepi, isi dan lapisan yang menerima input harus jelas. Jangan menciptakan tiga lapisan pada layar datar.
- **FE-012** Tetapkan peran aksen. Bandingkan aksi utama dengan dekorasi dan bahaya pada layar yang sama. Hilangkan aksen yang memberi kesan tombol palsu. Rasio 60/30/10 hanya sketsa awal.
- **FE-031** Gunakan satu sumber token untuk warna, jarak, radius, tipografi dan bayangan berulang. Ubah satu token di pratinjau dan pastikan seluruh pemakai terkait berubah tanpa mengubah peran lain.
- **FE-032** Uji urutan lapisan aktual, misalnya sticky → menu → dialog → popover dialog. Periksa clipping, fokus dan penerima klik. Pakai peran layer proyek atau primitive OS, bukan angka z global wajib.
- **FE-041** Temukan penyebab luapan, misalnya minimum intrinsik Flex. Perbaiki ukuran atau bungkus isi. Clip hanya dekorasi. Pastikan fokus, sticky dan isi penting tidak terpotong.
- **FE-042** Sesuaikan kepadatan dengan mode. Hitung objek yang perlu terlihat bersamaan, misalnya dua produk untuk dibandingkan atau total dan tombol bayar. Kurangi ruang dekoratif sebelum mengecilkan target.
- **FE-051** Uji setiap keadaan data yang mungkin terjadi, yaitu memuat, kosong awal, gagal, berhasil dan hasil filter kosong. Beri langkah berbeda untuk menambah data, menghapus filter atau memulihkan kegagalan.
- **FE-052** W · Untuk keadaan yang layak dibagikan, buka URL di tab baru, muat ulang dan tekan Back. Pulihkan filter, sort, tab atau halaman yang dijanjikan. Selalu cegah OTP, sandi dan pencarian sensitif masuk ke URL, termasuk saat tidak ada state yang dibagikan. Periksa juga riwayat dan log tanpa mencatat nilainya.
- **FE-061** Beri nama dan label terlihat untuk field. Kaitkan petunjuk, status invalid dan pesan error lewat API toolkit atau `label`, `aria-describedby` dan `aria-invalid` pada web. Uji pembacaan saat fokus.
- **FE-062** Kirim dua kesalahan berjauhan. Pertahankan nilai yang aman, fokuskan ringkasan bertaut atau field gagal pertama. Jika rahasia wajib diisi ulang, jelaskan tanpa menyimpannya.
- **FE-071** Aktifkan pengurangan gerak di platform. Hentikan perpindahan nonesensial termasuk efek JS. Pastikan hasil tetap terbaca secara instan atau dengan fade singkat hingga 150 ms.
- **FE-081** Ukur kontras teks biasa ≥4,5:1, teks besar ≥3:1 (web 18pt atau 14pt tebal), dan isyarat nonteks esensial kontrol aktif atau grafik ≥3:1 terhadap warna sekitar. Dokumentasikan pengecualian.
- **FE-082** Hilangkan warna. Status, seri grafik, pilihan dan error harus masih berbeda melalui teks, pola, bentuk atau ikon bernama.
- **FE-083** Telusuri fokus maju dan mundur. Pertahankan indikator terlihat dan usahakan seluruh kontrol bebas dari header atau footer melekat. Jangan menghapus outline tanpa pengganti.
- **FE-084** Selesaikan alur dengan keyboard sesuai pola kontrol. Hanya modal menahan fokus. Uji batal, pemulihan fokus ke pemicu atau penerus logis, dan akses keluar dari panel nonmodal.
- **FE-085** Pakai peran native sesuai aksi. Pada web gunakan tautan untuk navigasi, tombol untuk aksi, tanpa kontrol interaktif bersarang. Periksa judul utama dan hierarki bagian pada halaman.
- **FE-091** W · Jika ada hidrasi, uji muat dingin dan JS lambat. Samakan markup awal server dan klien untuk waktu, locale, tema dan ID. Input awal tidak hilang dan aksi tidak dijalankan dua kali.
- **FE-092** Jangan kirim rahasia dalam klien. Render data tak tepercaya sebagai teks atau sanitasi sesuai konteks. Validasi tujuan tautan dan isolasi pembuka tab eksternal yang tidak dipercaya.
- **FE-099** Jalankan tes terkait, pemeriksaan tipe, lint dan build rilis yang tersedia. Periksa log runtime, console serta permintaan tak terduga. Pisahkan regresi baru dari masalah awal dan laporkan hambatan.
- **FE-100** Uji alur utama dan pemulihan dengan matriks QA sesuai renderer, tema, ukuran, keyboard dan gerak. Perbaiki P0/P1 dalam lingkup implementasi lalu ulangi kasus gagal dan regresi terkait.
- **FE-115** Untuk transaksi berisiko, simulasikan timeout setelah server mencatat transaksi. Tampilkan hasil belum pasti. Rekonsiliasi status dan pastikan perlindungan duplikasi sebelum retry. Tanpa bukti server, jangan nyatakan aman.
- **FE-125** Hindari strobe. Sebagai batas konservatif NEki, jangan melebihi tiga kilatan dalam jendela satu detik termasuk efek berulang atau video. Hapus efek berisiko jika tak bisa dipastikan.
- **FE-128** Ganti akun dan logout di dua tab atau jendela. Pastikan cache, riwayat internal dan draf privat tidak bocor. Verifikasi hak akses pada lapisan tepercaya per operasi.
- **FE-141** D · Jalankan UI di toolkit atau shell sebenarnya. Periksa nama, peran, nilai, aksi dan urutan fokus pada pohon aksesibilitas OS termasuk kontrol custom. Screenshot atau DOM saja tidak membuktikannya.
- **FE-142** D · Saat operasi berat disimulasikan tiga detik, pindahkan jendela dan aktifkan Batal bila tersedia. Jaga event loop responsif. Tutup jendela saat menunggu dan abaikan hasil untuk view yang sudah tidak ada.
- **FE-143** D · Pada dokumen berubah, coba tutup jendela dan keluar aplikasi. Uji Simpan, Buang, Batal atau pemulihan autosave. Gagalkan simpan dan pastikan isi serta versi sebelumnya tetap aman.
- **FE-153** H · Batasi perintah host dan izin per jendela. Validasi payload di host. Dalam fixture lokal, pastikan perintah di luar izin ditolak walau kontrol UI tidak digunakan.

## Step 3 · Discover → Tokenize → Build → Verify & Self-Fix Loop

### Discover

- Sebelum implementasi atau audit, wajib buka [checklist lengkap](references/checklist-100.md). Gunakan indeks untuk membaca bagian terkait. Audit penuh harus menilai semua ID. Untuk perubahan kecil, nilai P0 dan ambil hanya bagian yang menyentuh perubahan dan dependensinya.
- Untuk visual baru, perubahan copy, desain ulang atau audit tampilan, wajib buka [banlist dan contoh](references/anti-slop-banlist.md) sebelum menentukan layout. Bandingkan dua urutan informasi untuk layar baru. Pilih berdasarkan tugas dan ruang, lalu ulang uji pengurangan saat melihat hasil.
- Jika brief hanya menyebut bahasa, cek entry point, penangan rute atau pembuat jendela dan impor dulu. Tanyakan toolkit bila tidak ada bukti dan pilihannya mengubah implementasi secara material.

### Tokenize

- Telusuri satu komponen dari token ke pemakaian. Petakan permukaan/teks, aksi, bahaya, fokus, jarak, radius, ikon, huruf dan gerak. Pakai sistem yang tersedia termasuk default OS. Buat token baru hanya untuk peran yang belum terwakili.
- Untuk setiap UI web, wajib baca bagian relevan dari **Adapter web** di [checklist](references/checklist-100.md#adapter-web) sebelum mengubah konfigurasi atau primitive.
- Untuk native atau hybrid, wajib baca **Adapter desktop** di [checklist](references/checklist-100.md#adapter-desktop) dan bagian O sebelum desain teknis. Untuk hybrid baca pula adapter web.

### Build

- Pada implementasi, buat satu jalur ujung ke ujung beserta jalur gagal. Tentukan pemilik state, kapan data dianggap tersimpan dan apa yang terjadi saat pengguna membatalkan. Pertahankan primitive aksesibel dan konvensi OS.
- Pada review, reproduksi masalah dan hubungkan ke ID, lokasi, akibat dan langkah uji. Bedakan fakta, risiko dan saran desain. Jika hanya screenshot, jangan simpulkan perilaku dari tampilan.

### Verify & Self-Fix Loop

- Sebelum QA dan setiap review, wajib buka [template audit](references/qa-audit-template.md). Rekam baseline dan bukti per lingkungan. P0 memblokir kelulusan bila gagal atau belum diuji. P1 harus ditangani sebelum menyatakan pekerjaan tuntas. P2 adalah penyempurnaan sesuai konteks.
- Dalam tugas implementasi, perbaiki P0 lalu P1 dalam lingkup. Jalankan ulang kasus gagal dan regresi terkait. Jika gagal sama dua kali tanpa bukti baru, hentikan percobaan identik, isolasi penyebab dan ganti pendekatan. Bila benar-benar terhalang, lanjutkan pemeriksaan independen dan jelaskan sisanya. Jangan mengubah tes atau menandai N/A untuk meloloskan hasil.
- Laporkan dampak tertinggi dulu, hasil sesudah perbaikan, perintah persis, platform, bukti, dan pengujian yang tersisa. Jangan menyimpulkan kepatuhan penuh WCAG atau dukungan semua OS dari satu sampel.
