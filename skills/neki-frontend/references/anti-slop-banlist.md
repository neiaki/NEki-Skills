# Banlist visual dan copy

Tujuannya mendeteksi keputusan yang mengabaikan tugas. “Generasi” di sini adalah sebutan pola, bukan alat untuk menentukan siapa pembuat UI. Gunakan FE-002–010. Tunjukkan letak, akibat dan pembanding sebelum memberi Fail.

## Art Direction Brief (1 halaman ringkas)

Wajib sebelum menulis kode layar atau proyek UI baru. Tulis dalam rencana kerja, maksimal satu halaman. Tidak perlu menambah berkas proyek. Pada AUDIT gunakan brief yang ada sebagai konteks. Jangan menganggap brief yang tidak disertakan sebagai cacat produk.

| Keputusan | Isi yang harus bisa dicek | Contoh untuk katalog kain |
|---|---|---|
| Visual thesis | Tugas, objek utama, satu ciri khas dan hal yang sengaja ditiadakan | Cocokkan motif lewat foto berulang pada skala sama. Hilangkan hero yang memotong pola. |
| Palet + alasan | Pasangan permukaan/teks, aksen dan status. Sebut token atau warna, lalu ukur kontras hasil. | Putih netral dan tinta untuk menjaga warna kain. Aksen nila menandai pilihan bersama tanda centang. |
| Pasangan font | Display, isi dan fallback. Boleh satu keluarga dengan peran berbeda. | Judul serif katalog, isi sans sistem, angka harga tabular. Coba nama motif tiga baris. |
| Elevasi dan radius | Tetapkan aturan tepi, pemisah, bayangan dan pengecualian. | Foto bersudut siku untuk membandingkan sambungan, radius 6 unit untuk kontrol, bayangan hanya panel melayang. |
| Karakter motion | Tujuan, tempo, pembatalan dan versi gerak minimum. | Pergantian motif memudar 140 ms. Pilihan terakhir menang, mode reduce langsung berubah. |
| Referensi kepadatan | Sebut layar acuan, dua susunan yang dipertimbangkan dan apa yang harus terlihat bersama. | Seperti buku sampel, pilih dua kain berdampingan dengan harga per meter dibanding satu foto penuh. Pada 390px pertahankan dua cuplikan saat membandingkan. |

Jangan salin contoh menjadi gaya bawaan. Sebut asumsi jika aset atau panduan merek belum ada. Setelah implementasi, bandingkan hasil dengan tesis pada ukuran sempit dan lebar. Jika satu detail khas menghalangi tugas, ubah detail itu dan catat buktinya.

## Larangan keras

- Jangan menyajikan angka, logo, testimoni, badge verifikasi, hasil terminal, aktivitas pengguna atau status koneksi buatan sebagai fakta. Labeli simulasi di dekat contoh. Ganti dengan bukti terverifikasi sebelum rilis.
- Jangan membuat tombol semu, progres yang tidak terkait pekerjaan, grafik acak dalam laporan nyata, atau sukses palsu. Sediakan aksi lokal berlabel jika memang prototipe.
- Jangan mengorbankan label, kontras, akses keyboard atau keterbacaan demi efek. Brief visual tidak membatalkan perlindungan ini.

## 1st-Gen AI Slop · dekorasi bawaan

Periksa glow ungu/indigo/cyan, mesh, blob, neon hitam, glass berlapis, ikon bintang di setiap judul, gradient text, tombol pill berulang, semua blok muncul satu demi satu. Nonaktifkan satu efek dan bandingkan dua screenshot pada ukuran sama. Jika penanda tugas makin jelas tanpa kehilangan informasi atau identitas yang diminta, hilangkan efek. Identitas festival neon yang lolos kontras boleh tetap neon.

## 2nd-Gen AI Slop · menyalin pola Vercel atau Linear

Periksa bento setara tanpa prioritas, hero terminal palsu, mockup jendela dalam jendela, hairline grid, label mono acak, tiga KPI di atas setiap tabel, status Live tanpa sumber dan landing monokrom yang hanya berganti logo. Uji dengan menyembunyikan merek. Tunjuk objek, tindakan dan akibat yang khas. Jangan memaksa identitas unik pada dialog sistem, login atau tombol standar. Terminal berisi contoh perintah yang benar dan bisa dicoba sah untuk dokumentasi CLI.

## Before vs After

Contoh berikut fiktif. Sesuaikan dengan fitur yang benar-benar tersedia.

| Situasi | Before | After | Uji |
|---|---|---|---|
| Marketing | “Unleash the next-gen experience” dan tiga angka karangan | “Ubah catatan kuliah menjadi kartu latihan” dengan satu pasangan catatan dan hasil | Tanpa logo, pembaca dapat menyebut input dan keluaran |
| Dashboard kasir | Hero “Solusi terpadu masa depan” dan tiga KPI | Fokus awal pada SKU, baris terakhir dan total di dekat Bayar | Pindai dua barang dan cek perubahan total tanpa mencari kontrol |
| Katalog | Semua item bertanda “Terbaik” | Harga per satuan, stok bersumber dan pembanding ukuran | Bandingkan dua kemasan tanpa kalkulator |
| Auth | “Elevate your journey” dan formulir transparan di atas video | “Masuk ke akun kampus”, label tetap, bantuan saat OTP kedaluwarsa | Paste OTP dan perbaiki kode tanpa mengulang identitas |
| Desktop | Editor C++ dibuka dengan hero dan tombol “Get started” | Buka berkas, daftar terbaru jika ada dan pintasan OS | Buka dokumen lewat keyboard, ubah, lalu batalkan penutupan |
| Motion | Animasi sukses saat request dimulai | Status menunggu hingga server mengonfirmasi, lalu hasil dekat pemicu | Putus respons dan cek tidak ada centang palsu |

Tandai frasa seperti “seamless”, “empower”, “revolutionize”, “crafted with love” dan “revolusioner” jika hanya mengganti manfaat konkret. Pertahankan nama dagang atau kutipan yang diberikan. Saat menulis ulang, sebut objek + tindakan + hasil yang dapat diperiksa.

## Uji pembeda

Untuk layar baru, sketsakan dua urutan. Contoh kasir pemindai memakai SKU → daftar → total, toko berbasis visual memakai foto → varian → keranjang. Pilih menurut perilaku pengguna. Bandingkan versi penuh dengan versi tanpa dekorasi dan gerak. Pada skala 25% periksa pusat perhatian, pada ukuran penuh periksa bacaan dan jalankan aksi. Laporkan satu keputusan yang dipertahankan dan satu yang dibuang beserta buktinya.

Bacaan untuk arah desain · [Anthropic](https://claude.com/resources/articles/improving-frontend-design-through-skills) · [OpenAI](https://developers.openai.com/api/docs/guides/frontend-prompt).
