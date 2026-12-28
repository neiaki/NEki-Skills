# Visual dan konten · 21–40

## Komposisi dan tipografi

- [ ] **21 · Kerangka.** Tarik garis pada tepi judul, isi dan aksi. Rapikan pergeseran kecil yang tidak menandai perubahan kelompok. Periksa pusat optis ikon bersama teks.
- [ ] **22 · Kedekatan.** Hilangkan garis pemisah sementara. Label harus tampak lebih dekat ke nilai miliknya daripada ke nilai tetangga. Gunakan skala jarak proyek.
- [ ] **23 · Bentuk informasi.** Coba daftar atau tabel bila pengguna membandingkan atribut yang sama. Pakai kartu bila setiap objek perlu dibaca atau dipilih sebagai satu unit. Periksa tiga item dengan panjang berbeda.
- [ ] **24 · Kepadatan.** Hitung berapa objek yang perlu dibandingkan tanpa menggulir bolak-balik. Pada alat kerja, kurangi ruang judul sebelum mengecilkan huruf atau target.
- [ ] **25 · Skala huruf.** Bandingkan judul, isi, label dan catatan pada ukuran aktual. Gunakan ukuran relatif dan bobot yang tersedia. Uji judul satu hingga tiga baris tanpa pemenggalan janggal.
- [ ] **26 · Membaca panjang.** Mulai dengan lebar sekitar 50–75ch untuk prosa Latin. Baca dua paragraf di layar sempit dan lebar. Sesuaikan bila mata sulit menemukan awal baris berikutnya.
- [ ] **27 · Spasi pengguna.** Terapkan sekaligus tinggi baris 1,5, jarak sesudah paragraf 2em, huruf 0,12em dan kata 0,16em pada teks Latin. Pastikan teks dan kontrol tidak terpotong.
- [ ] **28 · Angka.** Sejajarkan nilai yang dibandingkan pada ujung atau desimal. Coba `tabular-nums` untuk angka berubah. Pastikan minus, unit, nol dan data hilang tetap berbeda.

## Identitas dan sistem

- [ ] **29 · Warna berdasarkan peran.** Petakan permukaan, teks, aksi, seleksi dan bahaya ke token proyek. Ganti warna merek sementara. Semantik bahaya harus tetap terbaca.
- [ ] **30 · Tema.** Uji tema yang didukung sejak pemuatan pertama, termasuk `color-scheme`, autofill, kontrol native, logo transparan, gambar berlatar putih dan pilihan tersimpan.
- [ ] **31 · Kontras paksa.** Di `forced-colors: active`, cek fokus, pilihan dan batas input ketika bayangan atau warna latar hilang. Gunakan outline atau warna sistem bila diperlukan.
- [ ] **32 · Ikonografi.** Bandingkan ukuran optis, ketebalan garis dan makna ikon antarhalaman. Sertakan teks untuk simbol ambigu. Jangan memberi bentuk tombol pada hiasan.
- [ ] **33 · Komposisi komponen.** Render varian pendek, panjang, berikon dan sibuk berdampingan. Gunakan slot dan token yang ada. Jika kombinasi properti menghasilkan keadaan mustahil, batasi API komponennya.

## Layar, bahasa dan media

- [ ] **34 · Wadah.** Taruh komponen di sidebar dan halaman lebar. Coba `min-width: 0`, `minmax(0,1fr)`, pembungkusan atau container query sesuai penyebab. Hindari menyembunyikan luapan seluruh halaman.
- [ ] **35 · Ruang bergerak.** Putar perangkat, buka keyboard virtual dan gulir sampai bilah browser berubah. Input dan tombol akhir tetap terlihat. Cek safe area, `dvh` dan bilah melekat.
- [ ] **36 · Gambar.** Pilih gambar yang memperlihatkan objek atau hasil spesifik. Cek titik fokus pada setiap crop, gunakan `picture` bila komposisi berubah. Simulasikan gambar gagal. Beri alternatif sesuai fungsi atau `alt=""` untuk dekorasi.
- [ ] **37 · Bahasa.** Setel `lang` dokumen dan bagian yang berganti bahasa. Coba ID dan EN, bentuk jamak serta kalimat lengkap. Hindari merangkai potongan terjemahan yang mengunci urutan kata.
- [ ] **38 · Arah tulisan.** Untuk RTL, uji `dir`, properti logis dan isolasi ID campuran dengan `bdi`. Balik panah navigasi yang mengikuti arah baca. Pertahankan orientasi logo.
- [ ] **39 · Tanggal dan uang.** Uji tengah malam di dua zona dan batas bulan. Jaga tanggal kalender seperti ulang tahun tanpa konversi zona. Tampilkan zona untuk kejadian lintas wilayah. Gunakan `Intl` dan cocokkan pembulatan total dengan sumber transaksi.
- [ ] **40 · Cetak.** Pratinjau struk atau PDF pada lebar kertas tujuan dan dua halaman. Hilangkan navigasi, pertahankan identitas, unit dan total. Cek pergantian halaman tanpa memisahkan label dari nilai.

Rujuk [WCAG tentang spasi teks](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) dan [pohon keputusan teks alternatif](https://www.w3.org/WAI/tutorials/images/decision-tree/).
