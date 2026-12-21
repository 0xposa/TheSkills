# TheSkills

Kumpulan semua skill agent publik dari GitHub 0xposa, dikumpulkan jadi satu repo.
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

## Pengelompokan berdasarkan kegunaan

### Desain UI

1. `apple-design-skill` — meninjau dan memperbaiki desain UI/UX iOS, macOS, dan lintas
   platform memakai Apple Human Interface Guidelines, termasuk aksesibilitas, tipografi,
   warna, layout, navigasi, komponen, dark mode, dan Liquid Glass, serta membuat layar
   HTML/CSS bergaya Apple.

### Video

1. `Auto-clipper-skill` — memotong video YouTube menjadi klip vertikal 9:16 berpotensi
   viral dengan teks transkrip terbakar di video dan caption posting siap pakai.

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

### Bot Discord

1. `muse-discord-chat` — gateway bot Discord untuk chat dengan agent Muse pribadi dari
   Discord. Mention bot membuka thread percakapan, balasan di thread diteruskan ke Muse,
   dan Muse menjawab dengan tools, memori, dan file nya. Ada allowlist, secret scan,
   dan self healing. Ini repo gateway bot, bukan file SKILL.md.

## Catatan

1. Isi tiap folder adalah clone utuh repo asal nya, bukan potongan file pilihan.
2. Folder `.git` asal tidak ikut dicommit supaya tidak jadi submodule yang rusak.
3. LICENSE dan atribusi pembuat asli dipertahankan di tiap folder. Hak cipta isi tiap
   folder tetap milik pembuat aslinya sesuai lisensi masing masing.
4. Repo ini hanya kumpulan untuk disimpan dan dipelajari. Tidak ada script atau bot
   dari isi repo ini yang dijalankan oleh pengumpulnya.
