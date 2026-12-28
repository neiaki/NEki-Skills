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

Ada 20 pemeriksaan inti dan 80 pemeriksaan sesuai kebutuhan. Mulai dari [panduan utama](skills/neki-frontend/SKILL.md), lalu pilih modul yang relevan.

| Poin | Modul |
|---|---|
| 01–20 | [Tugas, anti-AI-slop dan akses dasar](skills/neki-frontend/SKILL.md) |
| 21–40 | [Visual dan konten](skills/neki-frontend/references/visual.md) |
| 41–60 | [Interaksi dan formulir](skills/neki-frontend/references/interaksi.md) |
| 61–80 | [Motion dan data](skills/neki-frontend/references/motion-data.md) |
| 81–100 | [Keandalan dan performa](skills/neki-frontend/references/keandalan.md) |

## Kebutuhan

Skill ini berisi Markdown. Audit interaksi memerlukan aplikasi yang bisa dijalankan dan akses browser. Dari screenshot saja, agent hanya bisa menilai bagian yang terlihat.

Struktur repo terinspirasi dari [tstack](https://github.com/t3dotgg/tstack).
