# Desktop · D dan H

Gunakan [aturan umum](rules-fe.md) yang relevan bersama bagian O. D berlaku untuk jendela native dan host hybrid. H juga memerlukan [adapter web](adapter-web.md). Uji pada toolkit dan OS sasaran.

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

### Pemeriksaan tambahan bila kontrol dibuat sendiri

- **FE-144 / bilah judul** · Seret ruang kosong untuk memindahkan jendela. Klik tombol minimalkan, maksimalkan, tutup dan menu, lalu coba drag dari field. Kontrol tetap menerima input tanpa menyeret jendela. Ulangi setelah restore dan perubahan DPI. Di Electron batasi `app-region: drag` ke pegangan dan gunakan `app-region: no-drag` untuk kontrol. Di toolkit lain pakai hit testing atau API wilayah drag setempat. [Electron](https://www.electronjs.org/docs/latest/tutorial/custom-window-interactions)
- **FE-147 / seleksi** · Batasi `user-select: none` atau padanannya pada chrome nonteks atau label pegangan. Uji seleksi dan salin alamat, ID dan pesan error nonrahasia dengan pointer dan keyboard. Teks data tidak boleh ikut terkunci.
- **FE-147 / toolbar padat** · Kelompokkan Hapus terpisah dari Simpan. Ikuti pedoman OS, atau mulai dari celah 8 unit logis antartepi area klik bila tak ada pedoman. Uji klik dekat batas pada skala berbeda, pastikan tidak ada hitbox bertumpuk. Jika ruang habis, pindah ke menu. Verifikasi perlindungan aksi permanen di FE-055.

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
