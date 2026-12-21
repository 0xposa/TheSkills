# TheSkills

Kumpulan semua skill agent dari GitHub 0xposa, publik maupun private, dikumpulkan
jadi satu repo atas perintah pemiliknya.
Tiap folder adalah hasil clone utuh repo asalnya (isi lengkap, tanpa folder `.git` asal
supaya tidak jadi submodule), dengan README, LICENSE, dan atribusi pembuat asli
yang dipertahankan apa adanya di dalam folder masing masing.

## Daftar isi

1. `apple-design-skill` — asal repo 0xposa/apple-design-skill, pembuat asli dickwu.
2. `Auto-clipper-skill` — asal repo 0xposa/Auto-clipper-skill, pembuat asli tutorialunfaed3.
3. `replica-skill` — asal repo 0xposa/replica-skill, pembuat asli Jakeschincariol.
4. `muse-grok-x-search` — asal repo 0xposa/muse-grok-x-search, pembuat asli kgmkm.
5. `muse-skill-hub` — asal repo 0xposa/muse-skill-hub, pembuat asli tutorialunfaed3.
6. `modern-web-guidance-src` — asal repo 0xposa/modern-web-guidance-src, upstream GoogleChrome/modern-web-guidance-src.
7. `TradingAgents` — asal repo 0xposa/TradingAgents, upstream TauricResearch/TradingAgents.
8. `CLI-Anything` — asal repo 0xposa/CLI-Anything, upstream HKUDS/CLI-Anything.
9. `artex-global` — asal repo 0xposa/artex-global, upstream jiwoochris/artex-global.
10. `muse-discord-chat` — asal repo 0xposa/muse-discord-chat, upstream moccalatte/muse-discord-chat.
11. `antigravity-memory-bank` — asal repo private 0xposa/antigravity-memory-bank, buatan 0xposa.
12. `antigravity-switcher` — asal repo private 0xposa/antigravity-switcher, buatan 0xposa.
13. `lasso` — asal repo private 0xposa/lasso, upstream codewithdripzy/lasso.
14. `Concat` — asal repo private 0xposa/Concat, upstream jub0t/Concat.
15. `opencode-termux` — asal repo private 0xposa/opencode-termux, upstream anomalyco/opencode.
16. `raphael-discord-bot` — asal repo private 0xposa/raphael-discord-bot, bot Discord Raphael.
17. `MusangAPI` — asal repo private 0xposa/MusangAPI, upstream Gebang-Studio/MusangAPI,
    pembuat asli Gebang Studio.
18. `awesome-muse-connectors` — asal repo Anil-matcha/awesome-muse-connectors,
    katalog konektor Muse buatan komunitas.
19. `muse-auto-approve` — asal repo homieyangg/muse-auto-approve, ekstensi Chrome
    tidak resmi buatan komunitas untuk auto approve kartu izin muse.ai.
20. `openai-skills` — asal repo openai/skills, repo skill resmi OpenAI untuk Codex.

## Pengelompokan berdasarkan kegunaan

### Desain UI

1. `apple-design-skill` — meninjau dan memperbaiki desain UI/UX iOS, macOS, dan lintas
   platform memakai Apple Human Interface Guidelines, termasuk aksesibilitas, tipografi,
   warna, layout, navigasi, komponen, dark mode, dan Liquid Glass, serta membuat layar
   HTML/CSS bergaya Apple.

### Video

1. `Auto-clipper-skill` — memotong video YouTube menjadi klip vertikal 9:16 berpotensi
   viral dengan teks transkrip terbakar di video dan caption posting siap pakai.
2. `Concat` — editor video desktop Rust dan Slint, pengganti CapCut yang gratis dan
   open source lintas platform. Skill `run-concat` di `.claude/skills` memandu agent
   membangun, menjalankan, dan memverifikasi aplikasinya sesudah perubahan kode.

### Pengembangan aplikasi

1. `replica-skill` — sebelas skill untuk membangun ulang fungsi dan alur sebuah aplikasi
   secara clean room, mulai recon, architect, design, build, backend, test, diff,
   entrepreneur, brand, launch, sampai deploy, tanpa menyalin kode, logo, copy, atau
   konten aslinya.
2. `modern-web-guidance-src` — repo sumber Modern Web Guidance, kumpulan skill yang
   menanamkan keahlian platform web, praktik terbaik, dan data kompatibilitas browser ke
   coding agent supaya agent memakai pola web modern, bukan pola lama. Di dalamnya ada
   15 file SKILL.md.
3. `CLI-Anything` — membuat software jadi agent native lewat CLI harness, dengan
   151 file SKILL.md untuk berbagai software seperti Blender, Audacity, GIMP, dan
   banyak lagi, plus plugin dan katalog CLI Hub.
4. `lasso` — edit kode visual berbantuan AI untuk source code asli: pilih bagian
   aplikasi yang sedang jalan, jelaskan perubahan yang diinginkan, lalu Lasso
   mengubahnya jadi perubahan kode nyata dengan diff yang disetujui dulu. Ada
   2 file SKILL.md di folder `skills`.
5. `opencode-termux` — OpenCode, agent coding AI open source, versi yang disiapkan
   untuk Termux. Skill `effect` di `.opencode/skills` memandu agent bekerja dengan
   kode TypeScript Effect v4 di repo itu, plus 2 SKILL.md fixture tes.

### Pencarian

1. `muse-grok-x-search` — mencari diskusi, reaksi, dan klaim terkini dari X memakai
   Grok Build `x_search`, bersifat read only.

### Katalog skill

1. `muse-skill-hub` — aplikasi Android katalog dan pengelola skill Muse, daftar skill
   diambil dari `skills.json`, tombol pasang menyalin perintah pasang, dan tab tambah
   membuat entri katalog baru.

### Keuangan dan trading

1. `TradingAgents` — framework riset keuangan agentik multi agent, dengan 16 skill
   analisis di `specs/skills` seperti snapshot perusahaan, valuasi DCF, review laporan
   keuangan, analisis teknikal, dan penilaian risiko.

### Keamanan

1. `artex-global` — sistem penetration testing otonom berbasis multi agent LLM edisi
   global, dengan 3 skill di folder `skills` yaitu api-recon, playwright-cli, dan
   scopesentry. Untuk penggunaan yang sah, defensif, dan deteksi saja.

### Memori dan konteks agent

1. `antigravity-memory-bank` — sistem memori persisten dan pelacakan konteks untuk
   Google Antigravity. Skill `memory-bank` mengelola memori proyek, kesinambungan
   sesi, dan konteks aktif supaya identitas, preferensi, dan progres tidak hilang
   antar sesi tanpa menghabiskan konteks token.

### Manajemen akun Antigravity

1. `antigravity-switcher` — pengelola multi akun dan rotasi otomatis saat limit
   untuk Google Antigravity CLI (`agy`), dengan 2 file SKILL.md di folder `skills`
   yaitu antigravity-switcher dan switcher-account.

### Bot Discord

1. `muse-discord-chat` — gateway bot Discord untuk chat dengan agent Muse pribadi dari
   Discord. Mention bot membuka thread percakapan, balasan di thread diteruskan ke Muse,
   dan Muse menjawab dengan tools, memori, dan file nya. Ada allowlist, secret scan,
   dan self healing. Ini repo gateway bot, bukan file SKILL.md.
2. `raphael-discord-bot` — bot Discord Raphael dengan otak AI, dijalankan sendiri
   dari Termux atau PC. Token bot dan kunci API tidak disimpan di repo, hanya
   sebagai file lokal di perangkat pemiliknya. Ini repo bot, bukan file SKILL.md.

### API dan integrasi Muse

1. `MusangAPI` — GemuseAPI oleh Gebang Studio, pembungkus sesi web muse.ai menjadi
   API yang kompatibel dengan OpenAI. Cara kerjanya menjalankan Chrome headless,
   masuk memakai cookie akun muse pemiliknya, lalu mengendalikan halaman web muse
   lewat Chrome DevTools Protocol. Ini bukan API key resmi Muse dan bukan proyek
   resmi Meta atau muse.ai, sesuai peringatan di README asalnya. Pemakaian nya
   menjadi tanggung jawab pemilik akun sesuai ketentuan layanan muse.ai.

### Katalog konektor Muse

1. `awesome-muse-connectors` — katalog integrasi dan skill konektor Muse yang
   dikelola komunitas, bukan repo resmi Meta dan tidak terafiliasi dengan Meta.
   Isinya daftar skill konektor komunitas salinan proyek berlisensi MIT, lengkap
   dengan keterangan kemampuan, autentikasi, dan izin, plus template workflow
   agent. Skill konektor komunitas berbeda dari konektor bawaan resmi Muse,
   jadi izin dan kematangannya harus ditinjau dulu sebelum dipakai.

### Alat bantu Muse

1. `muse-auto-approve` — ekstensi Chrome tidak resmi buatan komunitas, bukan dari
   Meta dan tidak terafiliasi dengan Meta. Fungsi nya mengklik Allow pada kartu
   izin muse.ai secara otomatis supaya tugas tidak berhenti menunggu persetujuan,
   dengan mode hanya yang dipercaya atau izinkan semua. Kartu checkout dan
   pembayaran tidak pernah disetujui otomatis apa pun pengaturan nya. Sudah
   diaudit Uriel pada 2026-12-21 dan bersih dari pencurian data: izin manifest
   hanya storage, content script hanya jalan di muse.ai, tidak ada pengiriman
   data ke luar, dan tidak ada pembacaan cookie, token, atau password. Risiko
   utama nya adalah melewati cek manual pemilik akun, jadi mode hanya yang
   dipercaya yang disarankan.

### Skill resmi OpenAI untuk Codex

1. `openai-skills` — repo skill resmi OpenAI untuk Codex, berisi 44 file SKILL.md
   di folder `skills/.system`, `skills/.curated`, dan `skills/.experimental`.
   Enam skill yang diminta pemilik repo ini adalah `skill-creator` (agent membuat
   skill sendiri dari kerjaan berulang), `imagegen` (membuat dan mengedit gambar),
   `speech` (mengubah teks menjadi suara), `playwright` (mengendalikan browser),
   `hatch-pet` (membuat hewan peliharaan digital bergerak dari foto), dan
   `define-goal` (mengubah target kabur menjadi target konkret yang terukur).
   Keterangan jujur: skill ini aslinya dibuat untuk Codex, jadi sebagian perlu
   diadaptasi dulu sebelum dipakai agent lain seperti Muse, dan sebagian
   memanggil API OpenAI yang berbayar. Repo asalnya sendiri sudah dinyatakan
   deprecated oleh OpenAI dan diarahkan ke repo openai/plugins.

## Catatan

1. Isi tiap folder adalah clone utuh repo asal nya, bukan potongan file pilihan.
2. Folder `.git` asal tidak ikut dicommit supaya tidak jadi submodule yang rusak.
3. LICENSE dan atribusi pembuat asli dipertahankan di tiap folder. Hak cipta isi tiap
   folder tetap milik pembuat aslinya sesuai lisensi masing masing.
4. Repo ini hanya kumpulan untuk disimpan dan dipelajari. Tidak ada script atau bot
   dari isi repo ini yang dijalankan oleh pengumpulnya.
