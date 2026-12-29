# NEki-Skills

Kumpulan skill yang saya pakai di Codex dan Claude Code. Saya mulai dari frontend karena halaman yang kelihatan rapi masih bisa bikin orang bingung saat mau menyelesaikan tugas.

## Skills

| Skill | Contoh permintaan | Hasil |
|---|---|---|
| [`neki-frontend`](skills/neki-frontend/SKILL.md) | “Audit checkout ini. Coba bayar saat koneksi putus.” | Temuan berdasarkan dampak, bukti dan cara menguji perbaikannya. |

## Instalasi

```bash
git clone https://github.com/neiaki/NEki-Skills.git
cd NEki-Skills
```

Pilih lokasi sesuai agent. Salin seluruh folder agar referensi ikut terpasang. Jika skill sudah ada, periksa perubahan lokal sebelum memperbarui.

```bash
# Codex
mkdir -p ~/.codex/skills
cp -R skills/neki-frontend ~/.codex/skills/

# Claude Code
mkdir -p ~/.claude/skills
cp -R skills/neki-frontend ~/.claude/skills/
```

Jika kedua agent berbagi folder skill, cukup salin sekali ke sumber bersama.

## Cara pakai

Pilih BUILD untuk membuat, AUDIT untuk meninjau tanpa edit, atau FIX untuk memperbaiki. Scope S mencakup P0 yang tersentuh, M mencakup P0 dan bagian terkait, L mencakup seluruh matriks. Total 155 pemeriksaan termasuk 32 P0.

> $neki-frontend FIX scope S. Perbaiki fokus tombol tutup tanpa mengubah tata letak.

> $neki-frontend Rancang layar kasir untuk toko yang memakai pemindai barcode. Bandingkan dua susunan dan jelaskan pilihanmu.

> $neki-frontend Review halaman ini tanpa mengubah kode. Cari bagian yang terasa generik, lalu uji keyboard dan kondisi tanpa hasil.

> $neki-frontend Audit form Laravel Blade dan Bootstrap ini. Pertahankan stack yang ada dan cek validasi server.

> $neki-frontend Pilih cara membuat situs dokumentasi dengan 80 artikel Markdown untuk hosting statis. Bandingkan dua opsi dan jelaskan konsekuensinya.

> $neki-frontend Audit editor JavaFX ini. Uji simpan gagal, perubahan ukuran jendela dan navigasi keyboard.

Mulai dari [panduan utama](skills/neki-frontend/SKILL.md). Satu skill mencakup web, desktop native dan hybrid. Agen memilih aturan berdasarkan toolkit, tugas dan fitur layar.

Skill ini tidak mensyaratkan bahasa, framework, runtime atau pustaka CSS tertentu. Pada proyek yang sudah ada, ikuti stack layar yang diubah. Untuk proyek baru, pertimbangkan hosting, konten dan interaktivitas. Misalnya, halaman portabel cukup dengan HTML/CSS, dokumentasi bisa memakai Astro, dan aplikasi transaksi bisa memakai template server atau framework aplikasi sesuai kebutuhan tim. Lihat [contoh web](skills/neki-frontend/references/adapter-web.md) dan [contoh desktop](skills/neki-frontend/references/adapter-desktop.md).

| Referensi | Isi |
|---|---|
| [Aturan FE-001–140](skills/neki-frontend/references/rules-fe.md) | Pemeriksaan umum dan web |
| [Adapter web](skills/neki-frontend/references/adapter-web.md) | Versi, rendering dan gaya |
| [Adapter desktop](skills/neki-frontend/references/adapter-desktop.md) | FE-141–155 untuk native dan hybrid |
| [Skenario evaluasi](skills/neki-frontend/evals/scenarios.md) | Empat prompt untuk mengevaluasi perilaku agen |
| [Anti-AI-slop](skills/neki-frontend/references/anti-slop-banlist.md) | Contoh sebelum dan sesudah untuk visual, copy dan motion |
| [Template QA](skills/neki-frontend/references/qa-audit-template.md) | Matriks uji, bukti per ID dan cara melaporkan pemeriksaan yang terhalang |

## Kebutuhan

Panduan bisa dibaca tanpa instalasi tambahan. [Pemindai](skills/neki-frontend/scripts/scan.py) dan [pemeriksa struktur](skills/neki-frontend/scripts/check.py) opsional memakai Python 3.9+ dengan pustaka standar. Audit interaksi memerlukan aplikasi yang bisa dijalankan di browser atau sistem operasi sasaran. Dari screenshot saja, agent hanya bisa menilai bagian yang terlihat.
