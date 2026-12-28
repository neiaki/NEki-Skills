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

> $neki-frontend Rancang layar kasir untuk toko yang memakai pemindai barcode. Bandingkan dua susunan dan jelaskan pilihanmu.

> $neki-frontend Review halaman ini tanpa mengubah kode. Cari bagian yang terasa generik, lalu uji keyboard dan kondisi tanpa hasil.

> $neki-frontend Audit form Laravel Blade dan Bootstrap ini. Pertahankan stack yang ada dan cek validasi server.

> $neki-frontend Pilih cara membuat situs dokumentasi dengan 80 artikel Markdown untuk hosting statis. Bandingkan dua opsi dan jelaskan konsekuensinya.

> $neki-frontend Audit editor JavaFX ini. Uji simpan gagal, perubahan ukuran jendela dan navigasi keyboard.

Mulai dari [panduan utama](skills/neki-frontend/SKILL.md). Satu skill mencakup web, desktop native dan hybrid. Agen memilih aturan berdasarkan toolkit, tugas dan fitur layar.

Skill ini tidak mensyaratkan bahasa, framework, runtime atau pustaka CSS tertentu. Pada proyek yang sudah ada, ikuti stack layar yang diubah. Untuk proyek baru, pertimbangkan hosting, konten dan interaktivitas. Misalnya, halaman portabel cukup dengan HTML/CSS, dokumentasi bisa memakai Astro, dan aplikasi transaksi bisa memakai template server atau framework aplikasi sesuai kebutuhan tim. Lihat [contoh web](skills/neki-frontend/references/checklist-100.md#adapter-web) dan [contoh desktop](skills/neki-frontend/references/checklist-100.md#adapter-desktop).

| Referensi | Isi |
|---|---|
| [Checklist](skills/neki-frontend/references/checklist-100.md) | 100 ID dasar, 40 pemeriksaan lanjutan dan 15 pemeriksaan desktop serta hybrid |
| [Anti-AI-slop](skills/neki-frontend/references/anti-slop-banlist.md) | Contoh sebelum dan sesudah untuk visual, copy dan motion |
| [Template QA](skills/neki-frontend/references/qa-audit-template.md) | Matriks uji, bukti per ID dan cara melaporkan pemeriksaan yang terhalang |

## Kebutuhan

Skill ini berisi Markdown. Audit interaksi memerlukan aplikasi yang bisa dijalankan di browser atau sistem operasi sasaran. Dari screenshot saja, agent hanya bisa menilai bagian yang terlihat.
