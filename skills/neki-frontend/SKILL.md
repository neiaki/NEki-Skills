---
name: neki-frontend
description: Rancang, bangun, audit atau perbaiki UI web, desktop dan hybrid lintas bahasa dan framework. Gunakan untuk pilihan teknologi UI, anti-AI-slop, UX, komponen, aksesibilitas, ikon, motion, state dan QA. Tidak untuk backend atau CLI murni.
---

# NEki Frontend

## 1 · Tetapkan mode kerja, scope dan renderer

Sebut kombinasi dan tugas utama dalam satu kalimat. Contoh “FIX · scope S · W · Form — pulihkan fokus setelah dialog ditutup.” Jika hanya diminta penjelasan, jawab tanpa mengubah proyek.

| Mode kerja | Batas tindakan |
|---|---|
| BUILD | Bangun alur baru dari kebutuhan sampai hasil, termasuk jalur gagal dan pemulihan. |
| AUDIT | Hanya baca. Tinjau kode, artefak dan sesi uji yang aman. Jangan edit, instal, format, refresh snapshot, menjalankan build yang menulis, atau mengubah data. Laporkan temuan dan cara verifikasi. Bila butuh tindakan yang dilarang, catat BLOCKED. |
| FIX | Reproduksi dan rekam bukti awal. Ubah penyebab terkecil, ulangi kasus gagal dan cek regresi terdekat. |

| Scope | Pemicu dan cakupan |
|---|---|
| S | Edit mikro atau audit lokal. Hanya P0 yang tersentuh, termasuk dampak langsung dan bukti verifikasi. Contoh perubahan warna fokus memicu FE-081 dan FE-083. |
| M | Komponen atau layar baru, perubahan lintas state atau perilaku bersama. Nilai P0 sesuai platform dan bagian P1/P2 terkait. |
| L | Audit penuh atau calon rilis. Petakan seluruh 155 ID dan matriks penuh sesuai kontrak dukungan. |

Ikuti lingkup eksplisit. Jika dampaknya meluas, jelaskan perubahan tier tanpa memperluas izin edit. Audit satu komponen bisa AUDIT M. Rilis tidak otomatis memberi izin deploy.

- **W** · Browser, termasuk template server, halaman statis dan UI klien. Gunakan [adapter web](references/adapter-web.md) untuk stack, tema dan perilaku browser.
- **D** · Toolkit desktop. Baca [adapter desktop](references/adapter-desktop.md) untuk host, jendela dan FE-141–155. Gunakan API OS atau toolkit, tanpa memaksakan aturan DOM.
- **H** · Hybrid. Gunakan kedua adapter, W untuk isi, D untuk host dan H untuk jembatan. Uji paket nyata. Catat bukti per lapisan.

Klasifikasikan tiap tugas terpisah dari scope. **Marketing** menonjolkan tawaran dan bukti, **App** mempercepat kerja dan perbandingan, **Commerce** menjaga satuan dan total, **Form** menjaga input dan koreksi. Gabungkan bila perlu, misalnya kasir memakai App + Commerce + Form.

## 2 · Indeks P0

Baca definisi lengkap setiap ID terpilih di [aturan FE-001–140](references/rules-fe.md) atau [FE-141–155](references/adapter-desktop.md). Cari per ID atau bagian untuk menghemat konteks. Untuk W murni, FE-141–155 dapat dikelompokkan N/A pada audit penuh. Definisi dan pengecualian di referensi menjadi acuan.

- FE-001 · Bukti proyek dan versi.
- FE-002 · Renderer, tugas dan hasil yang diharapkan.
- FE-003 · Dekorasi yang menghalangi tugas.
- FE-004 · Kloning templat dan bukti klaim.
- FE-005 · Aksi nyata dan batas simulasi.
- FE-011 · Pemisahan permukaan aktif.
- FE-012 · Fungsi warna aksen.
- FE-031 · Sumber token bersama.
- FE-032 · Urutan lapisan dan penerima input.
- FE-041 · Sumber luapan dan isi terpotong.
- FE-042 · Kepadatan sesuai tugas.
- FE-051 · Keadaan data dan jalur pulih.
- FE-052 · W · State yang boleh dibagikan dan kerahasiaan URL.
- FE-061 · Label dan kaitan pesan error.
- FE-062 · Pemulihan isian yang aman.
- FE-071 · Preferensi pengurangan gerak.
- FE-081 · Kontras terukur.
- FE-082 · Isyarat selain warna.
- FE-083 · Fokus terlihat tanpa tertutup.
- FE-084 · Keyboard, modal dan pemulihan fokus.
- FE-085 · Peran dan struktur semantik.
- FE-091 · W · Konsistensi hidrasi bila digunakan.
- FE-092 · Rahasia dan data tak tepercaya.
- FE-099 · Pemeriksaan proyek dan log.
- FE-100 · Bukti QA sesuai scope dan mode.
- FE-115 · Transaksi berisiko dengan hasil belum pasti.
- FE-125 · Batas kilatan.
- FE-128 · Isolasi akun dan otorisasi.
- FE-141 · D · Aksesibilitas OS.
- FE-142 · D · Respons saat I/O dan penutupan.
- FE-143 · D · Perlindungan dokumen.
- FE-153 · H · Izin per jendela dan validasi host.

## 3 · Jalankan sesuai mode

### Discover

Baca instruksi, status Git, manifest, lockfile, skrip, target dan satu contoh UI sejenis. Telusuri rute → template atau widget → gaya → aksi → respons. Identifikasi renderer dari kode aktif. Jika hanya ada gambar atau brief, nyatakan batas bukti.

Pertahankan pilihan pengguna dan arsitektur proyek. Untuk proyek baru, pisahkan keputusan server, runtime, renderer, CSS dan komponen. Bandingkan dua opsi yang layak menurut hosting, konten, interaksi dan kebutuhan tim bila pilihan terbuka. Halaman portabel bisa cukup dengan HTML/CSS. Pertimbangkan Astro untuk koleksi konten, template server untuk form dan sesi, framework aplikasi untuk state lintas rute, serta toolkit OS untuk integrasi desktop. Jangan memasang stack karena tren.

### Tokenize

Untuk perubahan visual, copy atau audit desain, wajib baca [banlist](references/anti-slop-banlist.md). **Sebelum menulis kode layar atau proyek baru**, susun Art Direction Brief di sana. Bandingkan dua urutan konten lalu pilih berdasarkan tugas. Ikuti token, kontrol native dan aksesibilitas proyek. Telusuri satu komponen dari sumber tema ke pemakaian.

### Build atau inspeksi

Dalam BUILD/FIX, tentukan pemilik state, kondisi tersimpan, batal, lambat dan gagal. Dalam AUDIT, inspeksi saja. Untuk source web yang relevan, gunakan [pemindai opsional](scripts/scan.py) sesuai [petunjuk QA](references/qa-audit-template.md). Konfirmasi kandidat secara manual sebelum memberi status.

### Verify dan perbaikan

Buka [template audit](references/qa-audit-template.md) untuk setiap review atau verifikasi. Pada BUILD/FIX perbaiki P0 lalu P1 dalam lingkup. Uji ulang kasus gagal dan alur terkait. Bila kegagalan sama muncul dua kali tanpa bukti baru, isolasi penyebab dan ubah pendekatan. Bila terhalang, lanjutkan pemeriksaan lain dan catat sisanya. Jangan mengubah baseline demi meluluskan hasil.

Laporkan dampak, lokasi, bukti, perintah beserta hasil, dan batas cakupan. Jangan klaim kelulusan di luar scope atau saat masih ada P0/P1 relevan yang gagal atau belum diuji.

## Perawatan skill

Setelah mengubah skill ini, jalankan `python3 -B scripts/check.py` dari folder skill untuk memeriksa ID, indeks P0 dan tautan. Gunakan [skenario evaluasi](evals/scenarios.md) untuk menilai perilaku agen ketika instruksi berubah.
