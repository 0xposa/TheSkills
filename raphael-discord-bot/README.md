# Raphael — Bot Discord (otak AI: OpenAI / Claude)

Bot Discord resmi Raphael dengan otak AI (Vikey / OpenAI / Claude), dijalankan Master
sendiri dari Termux/PC. Token bot dan kunci API TIDAK disimpan di repo ini —
keduanya hanya hidup sebagai file lokal di perangkat Master (dikunci lewat
.gitignore).

## Cara jalanin (Termux)

1. Ambil / perbarui repo ini:

   git clone https://github.com/0xposa/raphael-discord-bot.git

   (kalau sudah ada: cd raphael-discord-bot && git pull)

2. Install bahan sekali saja:

   pkg install python git -y

   pip install -U discord.py

3. Buat dua file lokal di folder ini:

   - `token.txt` — TOKEN BOT Discord saja (satu baris, tanpa kata "Bot").
   - `otak.txt` — pengaturan otak, 3 baris: penyedia (vikey / openai / claude),
     kunci API-nya, lalu nama model (boleh dikosongkan = bawaan penyedia).
     Bawaan Vikey: deepseek/deepseek-v4.1-flash (versi standar).

4. Jalankan:

   python raphael_bot.py

   Bot online selama program jalan. Tes: `!ping`, atau tag botnya.
   Berhenti: Ctrl+C.

## Perilaku bot

- Menjawab kalau di-tag atau namanya disebut, memakai persona Raphael
  (pelayan pribadi Master, gaul singkat, jujur bahwa dia bot).
- Ingatan obrolan per kanal: 8 giliran terakhir (hilang saat program mati).
- Semua tag + error API dicatat ke `raphael_bot.log` (lokal, tidak ke repo).

## Catatan keamanan

- Jangan pernah commit `token.txt` / `api_key.txt`.
- Kalau token bot bocor: Reset Token di Discord Developer Portal (aplikasi Raphael > Bot).
- Kalau kunci API bocor: cabut/buat ulang di dashboard penyedia (OpenAI / Claude).
