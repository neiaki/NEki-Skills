# NEki · Checklist FE-001 hingga FE-155

Nama berkas mempertahankan 100 ID dasar. FE-101–140 memperluas skenario lintas platform dan web. FE-141–155 memeriksa desktop dan hybrid. Nomor adalah alamat pemeriksaan, bukan urutan pembangunan atau skor.

**Indeks** · A 001–010 konteks · B 011–020 warna · C 021–030 tipografi · D 031–040 komponen · E 041–050 layout · F 051–060 state · G 061–070 input · H 071–080 motion · I 081–090 akses · J 091–100 runtime · K 101–110 navigasi · L 111–120 transaksi · M 121–130 ketahanan · N 131–140 arsitektur · O 141–155 desktop. Cari judul bagian atau ID persis.

## Cara memilih dan pengecualian

P0 wajib, P1 prioritas perbaikan, P2 penyempurnaan. Penerapan = fitur yang ada × renderer × mode. Awalan W untuk web termasuk WebView, D untuk desktop termasuk host hybrid, H untuk jembatan hybrid. Penanda di tengah kalimat hanya membatasi bagian tersebut. M dan C di awal butir berarti Marketing dan Commerce. Tanpa awalan, gunakan padanan platform sesuai fitur. Judul bagian A–O hanya indeks.

| Mode | Contoh pilihan dan pengecualian |
|---|---|
| M Marketing / Editorial | FE-008 untuk beberapa bagian promosi. Halaman tunggal statis tanpa data dinamis dapat mengecualikan FE-051, 053, 056 dan 091. FE-096 hanya untuk publik. |
| A Dashboard / App | Periksa FE-049, 108, 116–119 bila ada tabel atau grafik. Grid objek setara boleh berulang. Panel internal tanpa indeks publik mengecualikan FE-096. |
| C E-commerce / Catalog | FE-114 berlaku pada perbandingan atau checkout. FE-115 perlu transaksi berisiko. Katalog baca-saja boleh mengecualikan pengiriman transaksi. |
| F Auth / Form | FE-061–070 sesuai field. FE-052 mengecualikan pemulihan nilai privat lewat URL. Larangan memasukkan data sensitif ke URL tetap berlaku. OTP tidak perlu tersimpan setelah gagal. Form satu langkah tanpa wizard mengecualikan FE-112. |

Untuk mode campuran terapkan gabungan pemicu. Pengecualian satu mode tidak membatalkan fitur mode lain. Jika suatu ID memiliki beberapa klausa, uji masing-masing yang relevan. Lewati hanya klausa yang tidak berlaku. Pada desktop tanpa jaringan, cek kegagalan baca lokal tetapi tandai skenario jaringan N/A. Tidak ada dukungan tema gelap berbeda dari tema gelap yang gagal dibuka. Contoh angka gaya adalah titik awal, bukan standar kelulusan. Syarat akses, batas konservatif yang dinyatakan dan kontrak proyek tetap berlaku.


## A · Konteks dan arah

- FE-001 [P0] Periksa instruksi, perubahan lokal, manifest, versi terkunci, titik masuk UI, token dan satu komponen sejenis. Catat berkas yang menjadi dasar keputusan atau kondisi proyek baru.
- FE-002 [P0] Tetapkan renderer dan mode per alur. Sebut pengguna, tugas dan bukti selesai, misalnya kasir memindai SKU hingga total berubah.
- FE-003 [P0] Tolak dekorasi otomatis yang mengaburkan tugas. Matikan glow, blur atau ornamen dominan satu per satu. Pertahankan jika ada fungsi atau alasan merek yang dapat ditunjukkan.
- FE-004 [P0] Tolak kloning templat yang tak sesuai tugas. Periksa asal setiap angka, logo, status dan demo terminal. Tandai simulasi dekat datanya, hapus klaim tanpa dasar.
- FE-005 [P0] Jalankan setiap aksi yang berubah sampai hasilnya. Hapus kontrol kosong atau jelaskan prasyarat saat dinonaktifkan. Simulasi lokal harus berlabel dan tidak boleh mengaku telah mengirim atau menagih.
- FE-006 [P1] Ganti janji abstrak seperti “Revolusikan kerja” dengan objek dan akibat yang terlihat, misalnya “Gabungkan faktur duplikat”.
- FE-007 [P1] Untuk testimoni dan logo, cocokkan atribusi dengan materi yang diberikan. Placeholder hanya untuk prototipe berlabel dan harus hilang dari rilis.
- FE-008 [P1] M · Jika dua bagian berurutan memakai tiga kartu sama, coba versi daftar atau perbandingan. Pertahankan pengulangan hanya jika pembaca membandingkan unit setara.
- FE-009 [P1] Lepas badge dari judul. Jika tidak ada informasi seperti “Draf” yang hilang, hapus badge berulang.
- FE-010 [P1] Lihat screenshot pada skala 25%. Sebut pusat perhatian pertama dan cocokkan dengan tugas FE-002. Di aplikasi, area kerja bisa lebih penting daripada tombol.

## B · Warna, permukaan dan media

- FE-011 [P0] Bedakan permukaan yang benar-benar ada. Saat popover terbuka, tepi, isi dan lapisan yang menerima input harus jelas. Jangan menciptakan tiga lapisan pada layar datar.
- FE-012 [P0] Tetapkan peran aksen. Bandingkan aksi utama dengan dekorasi dan bahaya pada layar yang sama. Hilangkan aksen yang memberi kesan tombol palsu. Rasio 60/30/10 hanya sketsa awal.
- FE-013 [P1] Bandingkan netral di dekat warna produk dan foto. Pilih netral sistem jika tint mengubah persepsi objek, misalnya pada editor foto.
- FE-014 [P1] Matikan bayangan sementara. Jika batas input hilang, pulihkan melalui garis atau perbedaan permukaan yang lolos FE-081.
- FE-015 [P1] Untuk sudut konsentris dengan inset seragam, coba radius dalam = maksimum dari 0 dan radius luar dikurangi inset. Contoh 16 dikurangi 6 menjadi 10. Periksa hasil pada zoom 200%.
- FE-016 [P1] Muat dingin tiap tema yang didukung. Periksa frame awal, kontrol native, autofill, bayangan dan logo. Ganti tema lalu buka ulang sesuai kebijakan penyimpanan.
- FE-017 [P1] Pada teks di atas media, ukur area latar terburuk di tiap crop atau adegan. Jika FE-081 gagal, pindahkan teks atau beri lapisan kontras. Untuk video tak terprediksi gunakan alas stabil.
- FE-018 [P1] Cadangkan rasio atau dimensi sebelum unduhan. Uji potret dan lanskap. Pertahankan wajah atau label penting, gunakan gambar utuh jika pemotongan menghilangkan informasi.
- FE-019 [P2] Bandingkan aset dengan objek yang dijelaskan. Ganti ilustrasi stok yang tak membantu keputusan dengan contoh keluaran, diagram atau ruang kosong.
- FE-020 [P2] Coba keadaan normal, ditekan, fokus, hover pada pointer pendukung, dipilih, sibuk dan nonaktif jika tersedia. Bedakan pilihan yang bertahan dari tekanan sesaat.

## C · Tipografi

- FE-021 [P1] Petakan keluarga font ke peran. Mulai dari satu untuk isi, satu untuk judul dan mono jika ada kode. Uji fallback untuk aksara yang tidak dicakup.
- FE-022 [P1] W · Uji font saat cache kosong dan unduhan gagal. Teks tetap tampil dan tombol tidak berpindah baris saat font masuk. Coba font lokal atau loader proyek dan fallback bermetrik serupa.
- FE-023 [P1] Bandingkan judul, isi, label dan metadata dengan token ukuran proyek. Contoh awal web 14px untuk tabel padat dan 16px untuk prosa. Uji FE-090.
- FE-024 [P1] Uji judul satu dan tiga baris dengan aksen serta karakter berekor. Mulai dari tinggi baris 1,1–1,2 untuk display Latin. Longgarkan jika huruf bertumpuk.
- FE-025 [P1] Untuk prosa Latin, coba panjang 55–72ch dan tinggi baris 1,5–1,75. Baca dua paragraf di lebar minimum dan maksimum. Pastikan awal baris berikut mudah ditemukan.
- FE-026 [P1] Ganti 111 menjadi 888 pada kolom angka atau timer. Gunakan angka tabular dan rata ujung atau desimal bila posisi nilai bergeser.
- FE-027 [P1] Uji judul dan paragraf pada dua sisi breakpoint. Coba `text-wrap: balance` atau `pretty` bila kata terakhir terisolasi. Jangan sisipkan pemutus baris yang rusak saat diterjemahkan.
- FE-028 [P1] Bandingkan paragraf empat baris dengan rata awal sesuai arah bahasa. Gunakan rata tengah hanya bila baris pendek tetap mudah diikuti.
- FE-029 [P2] Inventarisasi bobot font. Mulai dengan tiga peran seperti 400, 500, 700. Gabungkan bobot yang tak dapat dibedakan pada font terpasang.
- FE-030 [P2] Potong judul panjang hanya jika versi utuh bisa diakses dengan keyboard dan sentuh, misalnya lewat detail. Jangan sembunyikan pembeda dua file bernama mirip.

## D · Sistem komponen

- FE-031 [P0] Gunakan satu sumber token untuk warna, jarak, radius, tipografi dan bayangan berulang. Ubah satu token di pratinjau dan pastikan seluruh pemakai terkait berubah tanpa mengubah peran lain.
- FE-032 [P0] Uji urutan lapisan aktual, misalnya sticky → menu → dialog → popover dialog. Periksa clipping, fokus dan penerima klik. Pakai peran layer proyek atau primitive OS, bukan angka z global wajib.
- FE-033 [P1] Bandingkan jarak antarlabel dan antarkelompok dengan skala proyek, misalnya 4 atau 8 unit. Beri alasan untuk koreksi optik di luar skala.
- FE-034 [P1] Jika satu komponen menangani akses data, validasi dan tampilan, pisahkan tanggung jawab yang berubah sendiri. Gunakan 200 baris sebagai pemicu inspeksi, bukan batas lulus.
- FE-035 [P1] Dalam satu keputusan, tunjukkan satu aksi yang diutamakan. Contoh dialog keluar membedakan Simpan, Buang, dan Batal. Baris berulang boleh punya aksi setara.
- FE-036 [P1] Bandingkan tiga ikon bersebelahan pada ukuran aktual, misalnya 16/20/24. Samakan gaya, bobot dan warna per peran. Pertahankan ikon platform dan logo yang punya konvensi sendiri.
- FE-037 [P1] Gandakan panjang label di samping ikon. Jaga pusat optis dan rasio ikon. Pada Flex gunakan `flex-shrink: 0` bila ikon tertekan.
- FE-038 [P1] Untuk grafik, uji lebar minimum, sumbu, unit, legenda, nol, kosong, dan akses nilai via fokus serta sentuh. Periksa integritas data di FE-118.
- FE-039 [P2] Bandingkan dua overlay sejenis untuk konsistensi tutup dan padding. Jangan memberi backdrop pengunci pada panel yang perlu mempertahankan akses ke halaman.
- FE-040 [P2] Ubah satu tujuan navigasi atau aturan input dan periksa semua pemakainya. Bagikan definisi per domain jika salinan berbeda mengakibatkan perilaku tidak sama.

## E · Tata letak

- FE-041 [P0] Temukan penyebab luapan, misalnya minimum intrinsik Flex. Perbaiki ukuran atau bungkus isi. Clip hanya dekorasi. Pastikan fokus, sticky dan isi penting tidak terpotong.
- FE-042 [P0] Sesuaikan kepadatan dengan mode. Hitung objek yang perlu terlihat bersamaan, misalnya dua produk untuk dibandingkan atau total dan tombol bayar. Kurangi ruang dekoratif sebelum mengecilkan target.
- FE-043 [P1] W · Coba susunan sempit 360–390 CSS px lalu perluas. Uji tepat di bawah dan di atas breakpoint. Pertahankan urutan baca dan akses pada 320 CSS px.
- FE-044 [P1] W · Pada layar penuh, buka dan tutup bilah browser, putar perangkat dan cek safe area. Pilih `svh` untuk tinggi stabil atau `dvh` untuk mengikuti viewport dinamis sesuai kebutuhan.
- FE-045 [P1] W · Buka lalu tutup dialog saat halaman bergulir. Jika konten bergeser karena scrollbar, coba `scrollbar-gutter: stable` pada kontainer terkait.
- FE-046 [P1] Taruh komponen di panel sempit dan ruang utama. Pada web coba Flex untuk satu sumbu, Grid untuk dua sumbu dan container query bila lebar induk menentukan susunan.
- FE-047 [P1] Coba arah baca terbalik. Gunakan properti awal/akhir logis untuk jarak dan teks. Pertahankan arah fisik bila bermakna, misalnya posisi pada peta.
- FE-048 [P1] Uji tepi layar kecil dan ultrawide. Mulai dari gutter 16 CSS px untuk web seluler. Batasi prosa sesuai FE-025, biarkan tabel memanfaatkan lebar.
- FE-049 [P1] Pada tabel sempit, jaga hubungan header dan sel. Uji gulir lokal dua arah dan kolom beku. Ubah ke daftar hanya bila hubungan perbandingan tetap ada.
- FE-050 [P1] W · Ukur sasaran pointer. Utamakan 44×44 CSS px untuk sentuh. Minimum AA 2.5.8 adalah 24×24 CSS px atau pengecualian yang dibuktikan. Uji header melekat di FE-083.

## F · Alur dan data

- FE-051 [P0] Uji setiap keadaan data yang mungkin terjadi, yaitu memuat, kosong awal, gagal, berhasil dan hasil filter kosong. Beri langkah berbeda untuk menambah data, menghapus filter atau memulihkan kegagalan.
- FE-052 [P0] W · Untuk keadaan yang layak dibagikan, buka URL di tab baru, muat ulang dan tekan Back. Pulihkan filter, sort, tab atau halaman yang dijanjikan. Selalu cegah OTP, sandi dan pencarian sensitif masuk ke URL, termasuk saat tidak ada state yang dibagikan. Periksa juga riwayat dan log tanpa mencatat nilainya.
- FE-053 [P1] Untuk muatan tertunda, cocokkan ruang skeleton dengan konten akhir atau pakai progres berlabel. Uji koneksi cepat agar indikator tidak berkedip.
- FE-054 [P1] Tekan Enter dan klik dua kali selama pengiriman. Tampilkan status sibuk segera dan pastikan satu niat tidak menghasilkan dua mutasi.
- FE-055 [P1] Uji Urungkan untuk penghapusan yang dapat dipulihkan. Jangan mengandalkan toast yang keburu hilang. Tampilkan objek dan dampak sebelum tindakan permanen.
- FE-056 [P1] Jika optimistis, tolak perubahan pertama setelah ada perubahan kedua. Batalkan hanya perubahan yang gagal, beri tahu pengguna dan selaraskan ulang data.
- FE-057 [P1] Paksa layanan gagal. Pesan menyebut objek, akibat dan langkah berikut, misalnya “Draf tetap di perangkat. Coba simpan lagi.” Pastikan jaminan itu benar.
- FE-058 [P1] Coba menyelesaikan tugas utama tanpa membuka pengaturan lanjutan. Tampilkan ringkasan opsi tersembunyi yang mengubah biaya atau hasil.
- FE-059 [P2] Baca label aksi tanpa paragraf sekitar. Ganti “OK” dengan “Kirim penawaran” dan gunakan istilah yang sama pada hasil.
- FE-060 [P2] Matikan hover. Harga, peringatan dan tindakan pokok harus tetap dapat ditemukan serta dijalankan dengan sentuh atau keyboard.

## G · Form dan input

- FE-061 [P0] Beri nama dan label terlihat untuk field. Kaitkan petunjuk, status invalid dan pesan error lewat API toolkit atau `label`, `aria-describedby` dan `aria-invalid` pada web. Uji pembacaan saat fokus.
- FE-062 [P0] Kirim dua kesalahan berjauhan. Pertahankan nilai yang aman, fokuskan ringkasan bertaut atau field gagal pertama. Jika rahasia wajib diisi ulang, jelaskan tanpa menyimpannya.
- FE-063 [P1] Coba mengetik sebagian, blur, submit dan koreksi. Hilangkan pesan setelah nilai valid. Jangan menghapus error server yang belum diverifikasi hanya karena satu karakter berubah.
- FE-064 [P1] W · Cocokkan `type`, `inputmode` dan `enterkeyhint` dengan tugas. Uji email, desimal dan kode bernol awal pada keyboard virtual.
- FE-065 [P1] W · Uji autofill dengan token `autocomplete` yang sesuai seperti `email` atau `one-time-code`. Pastikan koreksi otomatis tidak mengubah kode.
- FE-066 [P1] Buka keyboard virtual pada field terakhir. Pastikan input, error dan tombol kirim masih dapat digulir ke area terlihat.
- FE-067 [P1] Gunakan satu konvensi wajib atau opsional. Pastikan status juga terbaca lewat API aksesibilitas tanpa mengandalkan warna bintang.
- FE-068 [P1] Uji pengelola sandi, paste satu OTP penuh, syarat sandi, tombol lihat/sembunyikan dan kode kedaluwarsa. Beri alternatif bila autentikasi memerlukan tes kognitif.
- FE-069 [P2] Tempel angka berformat lokal, ubah digit tengah dan hapus pemisah. Kursor tetap logis dan payload cocok dengan kontrak, termasuk nol awal identitas.
- FE-070 [P2] Ubah field lalu coba keluar, batalkan, simpan dan keluar lagi. Peringatkan hanya saat berisiko kehilangan perubahan. Uji pula simpan gagal.

## H · Motion

- FE-071 [P0] Aktifkan pengurangan gerak di platform. Hentikan perpindahan nonesensial termasuk efek JS. Pastikan hasil tetap terbaca secara instan atau dengan fade singkat hingga 150 ms.
- FE-072 [P1] Nyatakan apa yang dapat dilacak pengguna karena gerakan, misalnya baris yang berpindah. Ulangi tindakan sepuluh kali. Hapus jeda yang memperlambat tugas.
- FE-073 [P1] Profilkan frame lambat. Pada web utamakan `transform` dan `opacity`, tentukan properti eksplisit. Ukur paint pada `clip-path`, blur atau perubahan layout sebelum memilih.
- FE-074 [P1] Coba 120–180 ms untuk toggle, 160–220 ms untuk menu dan 220–320 ms untuk panel. Bandingkan waktu keluar lebih singkat. Terima durasi lain bila sesuai jarak atau konvensi OS.
- FE-075 [P1] Periksa rekaman masuk dan keluar. Perlambat saat tiba, hindari pantulan melewati sasaran. Gerak linear boleh untuk progres yang mewakili waktu nyata.
- FE-076 [P1] Uji roda, sentuhan dan Page Down. Jangan paksa kecepatan gulir atau sembunyikan konten utama sampai animasi selesai. Coba tanpa pemicu scroll.
- FE-077 [P1] Jika memakai stagger, coba sela 25–45 ms dan batasi penundaan item terakhir hingga 350 ms. Aksi utama tetap tersedia segera.
- FE-078 [P1] Buka dan tutup panel yang sama. Periksa arah kembali ke asal serta indikator tab tetap sesuai pilihan, termasuk saat perpindahan instan.
- FE-079 [P2] Hentikan pulse dekoratif. Simulasikan koneksi putus dan pastikan indikator koneksi mengganti status, bukan terus menandakan aktif.
- FE-080 [P2] W · Bandingkan layer sebelum dan setelah lima siklus animasi. Lepas `will-change` setelah selesai atau batal bila tidak diperlukan.

## I · Aksesibilitas dan bahasa

- FE-081 [P0] Ukur kontras teks biasa ≥4,5:1, teks besar ≥3:1 (web 18pt atau 14pt tebal), dan isyarat nonteks esensial kontrol aktif atau grafik ≥3:1 terhadap warna sekitar. Dokumentasikan pengecualian.
- FE-082 [P0] Hilangkan warna. Status, seri grafik, pilihan dan error harus masih berbeda melalui teks, pola, bentuk atau ikon bernama.
- FE-083 [P0] Telusuri fokus maju dan mundur. Pertahankan indikator terlihat dan usahakan seluruh kontrol bebas dari header atau footer melekat. Jangan menghapus outline tanpa pengganti.
- FE-084 [P0] Selesaikan alur dengan keyboard sesuai pola kontrol. Hanya modal menahan fokus. Uji batal, pemulihan fokus ke pemicu atau penerus logis, dan akses keluar dari panel nonmodal.
- FE-085 [P0] Pakai peran native sesuai aksi. Pada web gunakan tautan untuk navigasi, tombol untuk aksi, tanpa kontrol interaktif bersarang. Periksa judul utama dan hierarki bagian pada halaman.
- FE-086 [P1] W · Navigasi dengan landmark dan lewati blok berulang via skip link atau mekanisme setara. Gunakan landmark sesuai isi, misalnya `main` tunggal yang aktif.
- FE-087 [P1] Periksa pohon aksesibilitas. Nama memuat label terlihat, ikon aksi memiliki nama, hiasan diabaikan dan gambar informatif punya alternatif setara.
- FE-088 [P1] Picu perubahan hasil tanpa memindahkan fokus. Status dibaca sekali melalui API platform atau `role="status"`. Batasi alert mendesak agar tidak memotong semua pembacaan.
- FE-089 [P1] Uji ID dan EN dengan label +35%, bentuk jamak dan format lokal. Terjemahkan kalimat utuh. Cek tanggal serta mata uang dengan formatter platform.
- FE-090 [P2] Perbesar teks 200% bila didukung. Cek label, error, nilai dan tombol tanpa tumpang tindih. Bedakan uji ukuran teks dari zoom halaman dan skala monitor.

## J · Runtime dan bukti

- FE-091 [P0] W · Jika ada hidrasi, uji muat dingin dan JS lambat. Samakan markup awal server dan klien untuk waktu, locale, tema dan ID. Input awal tidak hilang dan aksi tidak dijalankan dua kali.
- FE-092 [P0] Jangan kirim rahasia dalam klien. Render data tak tepercaya sebagai teks atau sanitasi sesuai konteks. Validasi tujuan tautan dan isolasi pembuka tab eksternal yang tidak dipercaya.
- FE-093 [P1] W · Identifikasi LCP per viewport. Jangan lazy-load gambar LCP. Tetapkan ukuran, format, `srcset` dan `sizes` sesuai kebutuhan. Prioritaskan hanya aset kritis yang dibuktikan oleh jejak jaringan.
- FE-094 [P1] W · Bandingkan transfer JS dan rantai permintaan sebelum/sesudah. Kirim kode klien hanya untuk interaksi yang memerlukannya. Tunda editor atau grafik berat bila tidak diperlukan sejak awal.
- FE-095 [P1] Balik urutan respons A lalu B sehingga A datang terakhir. Jaga hasil, error dan indikator milik B. Bersihkan listener, timer dan permintaan. Coba debounce 250–400 ms hanya untuk pencarian yang sesuai.
- FE-096 [P1] W · Untuk halaman publik, periksa HTML awal, judul unik, deskripsi, canonical, favicon, pratinjau berbagi dan data terstruktur yang relevan. Jangan membuka indeks halaman privat.
- FE-097 [P1] Uji tujuan hilang, komponen gagal dan jaringan putus. Isolasi kegagalan dan sediakan jalan pulih tanpa reload berulang.
- FE-098 [P1] Untuk laporan atau struk, pratinjau dua halaman pada ukuran kertas tujuan. Hilangkan navigasi, pertahankan header, unit dan total. Jangan pisahkan label dari nilai.
- FE-099 [P0] Jalankan tes terkait, pemeriksaan tipe, lint dan build rilis yang tersedia. Periksa log runtime, console serta permintaan tak terduga. Pisahkan regresi baru dari masalah awal dan laporkan hambatan.
- FE-100 [P0] Uji alur utama dan pemulihan dengan matriks QA sesuai renderer, tema, ukuran, keyboard dan gerak. Perbaiki P0/P1 dalam lingkup implementasi lalu ulangi kasus gagal dan regresi terkait.

## K · Akses dan navigasi

- FE-101 [P1] W · Uji reflow pada 320 CSS px atau viewport 1280 pada zoom 400%. Batasi gulir dua arah pada isi yang perlu susunan 2D seperti peta.
- FE-102 [P1] W · Pada prosa Latin terapkan serentak tinggi baris 1,5, jarak paragraf 2em, huruf 0,12em dan kata 0,16em. Pastikan isi dan aksi utuh.
- FE-103 [P1] Aktifkan kontras tinggi sistem atau `forced-colors` bila tersedia. Periksa batas, fokus dan pilihan tanpa bayangan atau warna latar buatan.
- FE-104 [P1] Coba nama dua kali panjang biasa, URL tanpa spasi, nilai negatif, miliaran, gambar gagal dan nol. Bedakan nol dari nilai kosong.
- FE-105 [P1] Uji teks dua arah dengan ID Latin dan angka dalam antarmuka RTL. Isolasi bagian campuran. Periksa bahasa dokumen dan bagian yang berganti bahasa.
- FE-106 [P1] Uji tanggal lahir, akhir bulan dan kejadian dekat tengah malam di dua zona. Jangan menggeser tanggal kalender lewat konversi UTC. Tampilkan zona kejadian lintas wilayah.
- FE-107 [P1] Dari daftar panjang buka detail lalu kembali. Pulihkan item, fokus dan posisi. W · Ulangi dengan Back, Forward dan pemulihan bfcache. Tandai halaman aktif.
- FE-108 [P1] Cari kode persis, frasa, typo dan nol hasil. Hapus satu filter lalu semua. Reset halaman tidak valid dan tunjukkan logika gabungan, misalnya merah ATAU biru.
- FE-109 [P1] Pada saran pencarian coba panah, Enter, Escape, Tab dan IME. Jangan submit di tengah komposisi. Opsi aktif terbaca dan Escape mempertahankan ketikan.
- FE-110 [P1] Uji tooltip dengan fokus dan hover. Pindahkan pointer ke tooltip tanpa membuatnya hilang. Tutup via Escape. Gunakan popover untuk isi interaktif.

## L · Tugas, transaksi dan data

- FE-111 [P1] Salin atau bagikan lalu tolak izin. Jangan mengumumkan sukses sebelum API berhasil. Berikan cara manual menyalin teks.
- FE-112 [P1] Ubah jawaban awal dari halaman tinjauan. Pertahankan data yang masih valid dan tandai yang perlu diperiksa ulang. Jangan meminta data sama dua kali tanpa alasan.
- FE-113 [P1] Uji pengguna baru dan kembali. Sediakan contoh dekat tugas pertama. Tur opsional dapat dilewati dan bantuan dapat dibuka ulang.
- FE-114 [P1] C · Bandingkan dua produk pada unit dan periode sama. Ubah jumlah dan periksa pembulatan, biaya berulang, pilihan tambahan, total akhir, koreksi dan batal sebelum membayar.
- FE-115 [P0] Untuk transaksi berisiko, simulasikan timeout setelah server mencatat transaksi. Tampilkan hasil belum pasti. Rekonsiliasi status dan pastikan perlindungan duplikasi sebelum retry. Tanpa bukti server, jangan nyatakan aman.
- FE-116 [P1] Uji tabel dengan pembaca layar. Kaitkan header dan sel, umumkan urutan sortir. Gunakan grid interaktif hanya bila perlu navigasi sel dan uji keluar dari mode edit.
- FE-117 [P1] Pilih satu halaman lalu ganti filter. Bedakan “25 di halaman ini” dari “semua 428 hasil”. Coba kegagalan parsial dan ulang hanya item gagal.
- FE-118 [P1] Cocokkan sampel grafik dengan sumber termasuk nilai hilang dan negatif. Mulai batang dari nol. Sediakan simpulan dan tabel atau teks setara. Jangan menyambung celah tanpa penjelasan.
- FE-119 [P1] Daftar virtual harus bisa mencapai akhir dan kembali lewat keyboard. Pertahankan fokus dan umumkan posisi serta total jika diketahui saat item dilepas dari tampilan.
- FE-120 [P1] Pada impor atau unggah, uji jenis dan ukuran salah, batal satu file dan ulang satu file. Pada ekspor cocokkan filter, jumlah, zona, unit dan unduh ulang. Pisahkan validasi server bila ada.

## M · Gerak, media dan ketahanan

- FE-121 [P1] Buka–tutup–buka, batalkan di tengah lalu coba durasi nol. Fokus, status, latar dan kunci gulir harus mengikuti aksi terakhir tanpa bergantung pada event akhir animasi.
- FE-122 [P1] Uji drag, lepas di luar dan pembatalan. Sediakan operasi klik atau tap tanpa drag untuk tindakan yang tidak secara esensial memerlukan drag serta jalur keyboard terpisah.
- FE-123 [P1] Untuk gerak otomatis nonesensial lebih dari lima detik berdampingan dengan konten lain, sediakan jeda, stop atau sembunyi. Hentikan rotasi carousel saat fokus masuk hingga pengguna memulai lagi.
- FE-124 [P1] Pertahankan posisi baca saat data baru masuk. Izinkan jeda, stop, sembunyi atau pengaturan frekuensi pembaruan otomatis paralel nonesensial tanpa ambang lima detik.
- FE-125 [P0] Hindari strobe. Sebagai batas konservatif NEki, jangan melebihi tiga kilatan dalam jendela satu detik termasuk efek berulang atau video. Hapus efek berisiko jika tak bisa dipastikan.
- FE-126 [P1] Uji pemutar via keyboard, takarir sinkron dan deskripsi informasi visual penting. Mulai suara atas tindakan pengguna. Jika otomatis lebih dari tiga detik, beri kontrol jeda, stop atau volume independen.
- FE-127 [P1] Putuskan koneksi saat menyunting. Pulihkan tanpa menghapus draf. Saat kembali online periksa konflik versi, kejadian terlewat atau ganda dan indikator kesegaran.
- FE-128 [P0] Ganti akun dan logout di dua tab atau jendela. Pastikan cache, riwayat internal dan draf privat tidak bocor. Verifikasi hak akses pada lapisan tepercaya per operasi.
- FE-129 [P1] Untuk sesi berbatas waktu, cek opsi mematikan, menyesuaikan, memperpanjang atau pengecualian. Pada jalur perpanjangan WCAG 2.2.1 beri ≥20 detik untuk merespons dan minimal sepuluh kesempatan.
- FE-130 [P1] Untuk izin atau pelacakan berbasis persetujuan, periksa aktivitas sebelum memilih, setelah menolak dan setelah mencabut. Sediakan penolakan setara dan akses ulang pengaturan.

## N · Arsitektur dan performa

- FE-131 [P1] Petakan pemilik tiap state, misalnya draf lokal, akun bersama dan total turunan. Ubah item di detail lalu periksa daftar, ringkasan dan cache setelah refresh. Hindari dua salinan yang dapat ditulis sendiri.
- FE-132 [P1] Uji dua editor mengubah objek sama. Simulasikan penolakan versi, misalnya `If-Match`. Pertahankan kedua sumber agar pengguna bisa memilih atau menggabungkan.
- FE-133 [P1] Render kombinasi varian sibuk, berikon, teks panjang dan terkunci. Hilangkan keadaan mustahil seperti “berhasil” sekaligus “gagal” dari kontrak komponen.
- FE-134 [P1] W · Ukur p75 lapangan per kelompok seluler dan desktop. Sasaran baik LCP ≤2,5 dtk, INP ≤200 ms dan CLS ≤0,1. Catat periode dan sampel. Hasil lab tidak membuktikan p75.
- FE-135 [P1] Rekam mengetik, membuka menu dan sortir daftar besar. Laporkan input, waktu sampai perubahan terlihat dan pekerjaan terlama. Bandingkan dengan baseline pada perangkat dan beban sama.
- FE-136 [P1] W · Telusuri pergeseran saat font, banner dan media masuk. Rekam elemen pemicu. Bandingkan CLS lab sebelum dan sesudah pada rute yang sama.
- FE-137 [P1] W · Simulasikan aset versi lama hilang setelah deploy dan skrip pihak ketiga gagal. Pulihkan bagian terdampak tanpa loop muat ulang atau hilangnya draf.
- FE-138 [P1] W · Tinjau cookie sesi, kebijakan CSP, tujuan redirect dan konten unggahan sesuai arsitektur. Periksa bukti konfigurasi server terpisah. Samarkan nilai rahasia dalam laporan.
- FE-139 [P1] Uji shortcut saat mengetik dan saat fokus di luar input. Karakter tunggal harus bisa dimatikan, dipetakan ulang dengan modifier atau terbatas saat komponen fokus. Sediakan pemicu biasa.
- FE-140 [P1] Untuk regresi berulang, buktikan kegagalan sebelum perbaikan. Gunakan tes per peran dan nama, stabilkan data, font serta waktu untuk snapshot. Jangan menerima baseline baru sebelum meninjau selisih.

## O · Desktop native dan host hybrid

- FE-141 [P0] D · Jalankan UI di toolkit atau shell sebenarnya. Periksa nama, peran, nilai, aksi dan urutan fokus pada pohon aksesibilitas OS termasuk kontrol custom. Screenshot atau DOM saja tidak membuktikannya.
- FE-142 [P0] D · Saat operasi berat disimulasikan tiga detik, pindahkan jendela dan aktifkan Batal bila tersedia. Jaga event loop responsif. Tutup jendela saat menunggu dan abaikan hasil untuk view yang sudah tidak ada.
- FE-143 [P0] D · Pada dokumen berubah, coba tutup jendela dan keluar aplikasi. Uji Simpan, Buang, Batal atau pemulihan autosave. Gagalkan simpan dan pastikan isi serta versi sebelumnya tetap aman.
- FE-144 [P1] D · Uji ukuran minimum, normal, maksimum lalu restore. Pindahkan splitter ke kedua batas. Tombol tutup, aksi utama dan isi panel tetap terjangkau.
- FE-145 [P1] D · Coba skala tampilan 100%, 150%, 200% atau padanan OS yang didukung. Pindahkan jendela antarmonitor. Periksa teks, ketajaman ikon, koordinat pointer dan posisi popup.
- FE-146 [P1] D · Buka ulang setelah monitor dilepas atau resolusi menyusut. Batasi posisi tersimpan ke area kerja yang tersedia. Bilah judul dan dialog dapat dicapai.
- FE-147 [P1] D · Uji menu, shortcut dan menu konteks untuk perintah sama. Cocokkan status enabled dengan seleksi dan gunakan konvensi Ctrl atau Command OS. Uji Undo dan Redo saat editor teks fokus.
- FE-148 [P1] D · Buka dua dokumen. Uji dialog milik jendela kedua, Escape dan perpindahan aplikasi. Fokus kembali ke pemilik yang benar. Modal dokumen tidak boleh memblokir dokumen lain tanpa alasan.
- FE-149 [P1] D · Uji pemilih berkas native dengan batal, nama non-ASCII, lokasi hanya baca, file hilang dan timpa. Pertahankan path pilihan terakhir hanya bila diizinkan.
- FE-150 [P1] D · Uji pembukaan file lewat menu dan drop, termasuk format salah dan banyak file. Sampaikan hasil per file dan jangan jalankan konten dari file sebagai perintah.
- FE-151 [P1] D · Uji perubahan tema, ukuran teks dan pengurangan animasi OS saat aplikasi berjalan atau setelah restart sesuai dukungan. Jika preferensi gerak tak tersedia, gunakan opsi aplikasi atau UI statis.
- FE-152 [P1] D · Uji paket rilis dari direktori kerja berbeda dan profil pengguna baru. Pastikan aset, font, resource terjemahan serta plugin ditemukan tanpa direktori pengembangan.
- FE-153 [P0] H · Batasi perintah host dan izin per jendela. Validasi payload di host. Dalam fixture lokal, pastikan perintah di luar izin ditolak walau kontrol UI tidak digunakan.
- FE-154 [P1] H · Jalankan WebView terpaket pada OS target. Uji fokus menyeberang host, pintasan ganda, tautan eksternal dan koneksi host putus. Cegah dua eksekusi untuk satu shortcut.
- FE-155 [P1] D · Uji tutup, sembunyikan ke tray bila ada, buka kembali dan keluar penuh. Pastikan worker, timer, lock berkas dan ikon tray berakhir sesuai kontrak.

## Adapter web

Baca hanya jalur yang cocok dengan layar. Pada monorepo, satu rute bisa berasal dari template server dan rute lain dari aplikasi klien. Periksa versi terpasang serta file yang digunakan, lalu uji keluaran di browser. Gunakan [pola widget APG](https://www.w3.org/WAI/ARIA/apg/patterns/) bila membuat kontrol nonstandar.

### Cara halaman dihasilkan

| Jalur dan bukti | Uji yang membedakan |
|---|---|
| HTML statis, generator dokumen, CMS · file keluaran dan konfigurasi publikasi | Buka halaman dalam langsung, uji aset dari subdirektori dan tautan relatif di hasil terbit. Jangan menambah proses hidrasi untuk konten statis. |
| [Astro](https://docs.astro.build/en/concepts/islands/) · `astro.config.*`, `src/pages`, `.astro` | Bedakan prerender dan render per permintaan. Cek artikel dan navigasi dasar sebelum JS. Periksa kapan setiap island interaktif siap, misalnya `client:visible` pada galeri di luar layar. Uji tombol penting dengan jaringan lambat. Jangan mengasumsikan React. |
| PHP biasa atau [Laravel Blade](https://laravel.com/docs/13.x/blade) · `composer.json`, rute, `resources/views`, `.blade.php` | Ikuti respons controller sampai form yang dirender. Kirim nilai invalid, periksa pesan per field dan pengisian ulang nilai aman. Jika Livewire memperbarui fragmen, pastikan fokus dan handler tidak hilang atau berlipat. Untuk Inertia periksa komponen klien aktual. |
| Ruby on Rails · `Gemfile`, `config/routes.rb`, `app/views`, [Action View](https://guides.rubyonrails.org/action_view_overview.html) | Uji ERB atau template yang dipakai. Jika ada [Turbo](https://guides.rubyonrails.org/working_with_javascript_in_rails.html), bandingkan muat penuh dan penggantian frame, error form, Back dan inisialisasi ulang Stimulus. Satu klik harus tetap menghasilkan satu aksi. |
| Python Django/Jinja, ASP.NET Razor, Java Thymeleaf, Go templates atau [Express dengan view engine](https://expressjs.com/en/guide/using-template-engines.html) | Temukan handler, layout, partial dan sumber aset. Coba teks panjang, escaping, pesan server dan kirim ulang setelah error. Jika server hanya API, telusuri konsumen UI. |
| Angular, Vue/Nuxt, Svelte/SvelteKit, Ember, React, Solid atau komponen web | Periksa router, binding form dan siklus hidup sesuai pustaka. Masuk lewat tautan dalam, pindah rute dua kali, lalu kembali. Pastikan listener, fokus dan state tersinkron. FE-091 hanya pada bagian yang dihidrasi. |
| [TanStack Start](https://tanstack.com/start/latest) · paket Start dan konfigurasi route/server | Bedakan Start dari penggunaan [Router](https://tanstack.com/router/latest) atau [Query](https://tanstack.com/query/latest) saja. Uji parameter URL invalid, loader lambat, batas error dan pemulihan Back. Untuk fungsi server periksa validasi dan otorisasi di server. Jika ada Query, periksa invalidasi cache setelah mutasi. |
| [Next.js](https://nextjs.org/docs) · rute di `app/` atau `pages/` termasuk di `src/` | Pada App Router jaga rahasia di server dan letakkan `'use client'` di batas interaktif. Uji navigasi langsung dan sisi klien, fallback, data hilang dan error. Pertahankan Pages Router bila digunakan. |

### Runtime, gaya dan komponen

- **Server dan alat** · [Node.js](https://nodejs.org/en/about) dan [Bun](https://bun.sh/docs/runtime) adalah runtime. Express menangani HTTP dan dapat merender template. Periksa skrip, lockfile dan CI untuk membedakan alat instalasi, build, dev server dan runtime produksi. Misalnya proyek PHP yang memanggil Vite untuk CSS tetap dapat melayani halaman lewat PHP. Jangan mengharuskan Node pada hosting yang hanya menerima file statis.
- **CSS biasa, Sass, CSS Modules atau desain internal** · Ikuti urutan stylesheet, cakupan selector, variabel, mixin dan layer yang dimuat. Uji dua komponen bersama agar gaya lokal tidak bocor. Gunakan properti logis dan state native bila cukup.
- **[Bootstrap](https://getbootstrap.com/docs/5.3/customize/css-variables/), Bulma, Foundation atau utility CSS lain** · Periksa versi, tema dan impor. Untuk Bootstrap 5.3 telusuri variabel `--bs-*` atau sumber Sass. Uji [modal](https://getbootstrap.com/docs/5.3/components/modal/), collapse dan dropdown jika ada. Pastikan hanya satu pengendali JS mengelola tiap interaksi. Jangan menumpuk reset dari framework kedua.
- **Komponen siap pakai** · Untuk Material UI, Angular Material, PrimeVue, Ant Design, Chakra, komponen internal atau padanan, ikuti API tema, slot dan overlay yang terpasang. Buka dialog dari menu lalu uji fokus, portal dan tema. Jangan mengganti pustaka demi menyamai contoh visual.
- **Next.js khusus versi** · Untuk font ikuti loader proyek seperti `next/font`. Uji `not-found` dan batas error di App Router. Pada Next 16 `priority` deprecated. Untuk LCP pilih strategi gambar sesuai kebutuhan, jangan gabungkan preload dengan loading atau fetchPriority pada gambar sama. Periksa `sizes` dan dimensi induk untuk `fill`. Jalankan lint terpisah sesuai proyek. [Image](https://nextjs.org/docs/app/api-reference/components/image) · [Next 16](https://nextjs.org/docs/app/guides/upgrading/version-16).
- **Tailwind v3** · Baca `tailwind.config.*`, `content`, `theme.extend`, plugin dan CSS `@tailwind`. Bila proyek memetakan `background` ke `hsl(var(--background))`, pastikan nilai variabel berisi kanal yang cocok. Jangan bungkus token warna lengkap dua kali. [Tema v3](https://v3.tailwindcss.com/docs/theme).
- **Tailwind v4** · Cek `@import "tailwindcss"`, `@theme` dan CSS global. Untuk alias yang merujuk variabel lain, contoh `@theme inline { --color-surface: var(--surface) }`. Definisikan `--surface` per tema. Konfigurasi JS lama perlu dimuat eksplisit dengan `@config` bila dipakai. Pada kedua versi uji class hasil build produksi, gunakan peta class lengkap untuk varian dinamis. [Tema v4](https://tailwindcss.com/docs/theme) · [Migrasi](https://tailwindcss.com/docs/upgrade-guide).
- **shadcn/ui** · Baca `components.json`, alias, `tailwind.css`, `cssVariables` dan sumber primitive lokal. Konfigurasi Tailwind kosong pada v4 bisa valid. Jika variabel aktif, pasangkan `primary` dengan `primary-foreground` serta `popover` dengan `popover-foreground`. Jika tidak, pertahankan strategi kelas proyek. Periksa varian, portal, penamaan dialog dan pengembalian fokus setelah komposisi. Jangan menimpa komponen yang disesuaikan. [Konfigurasi](https://ui.shadcn.com/docs/components-json) · [Tema](https://ui.shadcn.com/docs/theming).

## Adapter desktop

Cari bukti di manifest **dan** kode yang membuat jendela. Gunakan contoh berikut hanya bila toolkit itu terpasang. Untuk toolkit lain temukan API ekuivalen dalam versi proyek. Uji FE-141–155 yang berlaku.

| Bukti | Cara menerapkan |
|---|---|
| JavaFX · `pom.xml`, Gradle, FXML, `Application` | Ikuti kontrol, layout panes dan stylesheet JavaFX. Jalankan I/O di `Task` atau worker, terapkan hasil di JavaFX Application Thread. Periksa labelFor, fokus dan accessible text. [Task](https://openjfx.io/javadoc/21/javafx.graphics/javafx/concurrent/Task.html) |
| Swing · `JFrame`, `JPanel` | Gunakan layout manager, UI defaults dan Action bersama. Kerja berat di SwingWorker, perbarui widget di Event Dispatch Thread. Uji mnemonic dan AccessibleContext. [EDT](https://docs.oracle.com/javase/tutorial/uiswing/concurrency/dispatch.html) |
| C++ Qt · CMake, `QApplication`, Widgets atau QML | Ikuti layout dan palette/style proyek. Gunakan signals/slots dengan penerima GUI dan queued delivery lintas thread. Periksa lifetime penerima serta nama aksesibel kontrol custom. [Qt](https://doc.qt.io/qt-6/threads-qobject.html) |
| Rust native · `Cargo.toml`, Slint, egui/eframe atau iced | Identifikasi event loop. Pada Slint kirim hasil dengan `invoke_from_event_loop` dan tangani jendela yang sudah hilang. Pada UI immediate mode, simpan state lintas frame dan jangan mulai ulang I/O pada setiap redraw. Uji integrasi aksesibilitas aktual. [Slint](https://docs.slint.dev/latest/docs/rust/slint/fn.invoke_from_event_loop) |
| Python · [PySide/PyQt](https://doc.qt.io/qtforpython-6/), Tkinter atau GTK | Periksa binding toolkit, loop utama dan loader resource. Untuk Qt ikuti aturan GUI thread yang sama dengan Qt C++. Uji callback setelah jendela ditutup. |
| C#/.NET · [WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/overview/), [WinUI](https://learn.microsoft.com/en-us/windows/apps/winui/winui3/) atau Avalonia | Periksa XAML atau view berbasis kode, binding, command dan resource tema. Uji perubahan nilai, validasi, status tombol dan navigasi fokus setelah penggantian view. |
| Swift · [SwiftUI](https://developer.apple.com/documentation/swiftui) atau AppKit di macOS | Uji menu Command, dokumen aktif, aksi per jendela dan VoiceOver. Pastikan pintasan berlaku ke jendela yang benar. |
| Dart · [Flutter desktop](https://docs.flutter.dev/platform-integration/desktop) atau Kotlin Compose Desktop | Uji resize tanpa kehilangan state, roda mouse, keyboard, semantik OS dan skala teks. Gunakan jalur D untuk UI toolkit meski menggambar kontrol sendiri. |
| Tauri · `src-tauri`, `tauri.conf.*`, WebView | Cocokkan versi host dan plugin. Pada v2 periksa capabilities, izin per window/webview dan validasi payload command Rust di host. Bandingkan DOM browser dengan perilaku WebView paket. [Proses](https://v2.tauri.app/concept/process-model/) · [Capabilities](https://v2.tauri.app/security/capabilities/) |
| Electron · main, preload, renderer | Periksa isolasi konteks, batas API preload dan validasi IPC di proses utama. Uji shortcut menu dan renderer agar tidak menjalankan perintah ganda. [Keamanan Electron](https://www.electronjs.org/docs/latest/tutorial/security) |

## Dasar penilaian

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) berlaku untuk web. [WCAG2ICT](https://www.w3.org/TR/wcag2ict-22/) adalah panduan informatif untuk nonweb. Pada native gunakan persyaratan OS dan target kontras internal yang setara untuk teks biasa, kecuali bukti ukuran besar tersedia. FE-083 menargetkan kontrol terlihat penuh, lebih ketat dari minimum [2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html). Periksa [ukuran target](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), [Web Vitals](https://web.dev/articles/vitals), [profil animasi](https://web.dev/articles/animations-guide) dan [otorisasi](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) bila fitur terkait muncul.
