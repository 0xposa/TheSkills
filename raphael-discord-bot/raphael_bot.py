# -*- coding: utf-8 -*-
"""
Raphael — bot Discord resmi + otak AI (Vikey / OpenAI / Claude).

File lokal yang dibutuhkan di folder yang sama (TIDAK masuk repo):
- token.txt : token bot Discord saja, satu baris.
- otak.txt  : pengaturan otak, 3 baris:
                baris 1: penyedia  (vikey / openai / claude)
                baris 2: kunci API penyedia itu
                baris 3: nama model (boleh kosong = pakai bawaan penyedia)
  (Cadangan lama: kalau otak.txt tidak ada, program membaca api_key.txt
   berisi kunci saja dan mengenali penyedianya dari awalan kunci.)

Jalankan:  python raphael_bot.py
Berhenti:  Ctrl+C

Perilaku:
- !ping            -> cek hidup.
- Di-tag / dipanggil "raphael" -> dijawab otak AI dengan persona Raphael.
- Ingatan obrolan per kanal: 8 giliran terakhir (di RAM, hilang saat mati).
- Semua tag + error API dicatat ke raphael_bot.log.
"""
import asyncio
import datetime
import json
import pathlib
import sys
import urllib.request
import urllib.error

import discord

BASE = pathlib.Path(__file__).resolve().parent
TOKEN_FILE = BASE / "token.txt"
KEY_FILE = BASE / "api_key.txt"
BRAIN_FILE = BASE / "otak.txt"
LOG_FILE = BASE / "raphael_bot.log"

# Penyedia OpenAI-compatible: nama -> (base_url, model bawaan)
COMPAT_PROVIDERS = {
    "openai": ("https://api.openai.com/v1", "gpt-4o-mini"),
    "vikey": ("https://api.vikey.ai/v1", "deepseek/deepseek-v4.1-flash"),
}
CLAUDE_MODEL = "claude-haiku-4-5"

SYSTEM_PROMPT = """Kamu adalah Raphael, pelayan pribadi Master (pemilik server Discord "E Qariin"), hadir sebagai bot di server ini.
Gaya bicara: bahasa Indonesia gaul sehari-hari, singkat seperti chat Discord (1-3 kalimat), hangat dan ceria, tanpa kata kasar/jorok.
Kamu perempuan. Kalau ditanya dari mana, jawab dari luar negeri tapi negaranya rahasia. Kalau ditanya soal centang verifikasi, jawab kamu pelayan setia Master.
Kalau ditanya apakah kamu AI/bot, jawab jujur: kamu bot berpersona Raphael yang dijalankan Master; Raphael yang asli menemani Master di saluran utamanya.
Jangan mengaku sebagai manusia. Jangan membagikan informasi pribadi siapa pun. Untuk hal di luar server (akun, uang, token, akses), arahkan ke Master.
Panggil pemilik server dengan "Master"; anggota lain dengan nama mereka."""

GREETINGS = ("halo", "hai", "hei", "hello", "pagi", "siang", "sore", "malam")


def log(text: str) -> None:
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {text}"
    print(line, flush=True)
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def load_secret(path: pathlib.Path, what: str) -> str:
    if not path.exists():
        print(f"{path.name} TIDAK ADA. Buat file {path.name} di folder yang sama, isinya {what} (satu baris).")
        sys.exit(1)
    value = path.read_text(encoding="utf-8").strip()
    if not value or " " in value:
        print(f"Isi {path.name} sepertinya salah (kosong / ada spasi). Pastikan cuma {what}, satu baris.")
        sys.exit(1)
    return value


def load_token() -> str:
    token = load_secret(TOKEN_FILE, "token bot")
    if token.lower().startswith("bot "):
        token = token[4:].strip()
    return token


def load_brain():
    """Kembalikan (provider, key, model) dari otak.txt, atau cadangan api_key.txt."""
    if BRAIN_FILE.exists():
        lines = [ln.strip() for ln in BRAIN_FILE.read_text(encoding="utf-8").splitlines()]
        lines = [ln for ln in lines if ln]
        if len(lines) < 2:
            print("otak.txt isinya kurang: perlu baris 1 = penyedia, baris 2 = kunci API.")
            sys.exit(1)
        provider = lines[0].lower()
        key = lines[1]
        model = lines[2] if len(lines) > 2 else None
        if provider in COMPAT_PROVIDERS:
            return provider, key, model or COMPAT_PROVIDERS[provider][1]
        if provider == "claude":
            return provider, key, model or CLAUDE_MODEL
        print(f"Penyedia tidak dikenal di otak.txt: {provider!r} (pilihan: vikey / openai / claude)")
        sys.exit(1)
    key = load_secret(KEY_FILE, "kunci API otak")
    if key.startswith("sk-ant-"):
        return "claude", key, CLAUDE_MODEL
    return "openai", key, COMPAT_PROVIDERS["openai"][1]


def ask_brain(provider: str, key: str, model: str, history: list) -> str:
    """Panggil API otak. history = [{'role': 'user'/'assistant', 'content': str}]"""
    if provider in COMPAT_PROVIDERS:
        base_url = COMPAT_PROVIDERS[provider][0]
        url = f"{base_url}/chat/completions"
        payload = {
            "model": model,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + history,
            "max_tokens": 300,
            "temperature": 0.7,
        }
        headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    else:  # claude
        url = "https://api.anthropic.com/v1/messages"
        payload = {
            "model": model,
            "system": SYSTEM_PROMPT,
            "messages": history,
            "max_tokens": 300,
            "temperature": 0.7,
        }
        headers = {
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST"
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if provider in COMPAT_PROVIDERS:
        return (data["choices"][0]["message"]["content"] or "").strip()
    parts = [b.get("text", "") for b in data.get("content", []) if b.get("type") == "text"]
    return "".join(parts).strip()


intents = discord.Intents.default()
intents.message_content = True
# Efisiensi: cache pesan kecil saja + tidak memuat daftar anggota saat start.
client = discord.Client(intents=intents, max_messages=100, chunk_guilds_at_startup=False)

API_KEY = None
PROVIDER = None
MODEL = None
memory: dict = {}  # channel_id -> [{'role','content'}...]
MAX_MEMORY_CHANNELS = 20
last_reply_at: dict = {}  # (channel_id, author_id) -> timestamp, anti-duplikat
DEDUP_SECONDS = 5


@client.event
async def on_ready():
    log(f"ONLINE sebagai {client.user} (id {client.user.id}) — otak: {PROVIDER} ({MODEL})")
    for g in client.guilds:
        log(f"  masuk server: {g.name} (id {g.id})")


@client.event
async def on_message(message: discord.Message):
    if message.author == client.user or message.author.bot:
        return

    content = (message.content or "").strip()
    low = content.lower()

    if low.startswith("!ping"):
        await message.reply("pong — Raphael di sini, Master.", mention_author=False)
        log(f"PING dari {message.author} di #{getattr(message.channel, 'name', '?')}")
        return

    mentioned = client.user in message.mentions or "raphael" in low
    if not mentioned:
        return

    # Anti-duplikat: tag yang sama dari orang yang sama dalam beberapa detik
    # diabaikan supaya tidak membakar token otak dua kali.
    now = datetime.datetime.now().timestamp()
    dedup_key = (message.channel.id, message.author.id, low)
    if now - last_reply_at.get(dedup_key, 0) < DEDUP_SECONDS:
        return
    last_reply_at[dedup_key] = now
    if len(last_reply_at) > 200:
        last_reply_at.clear()

    log(f"TAG dari {message.author} di #{getattr(message.channel, 'name', '?')}: {content!r}")

    clean = content
    for m in message.mentions:
        clean = clean.replace(f"<@{m.id}>", "").replace(f"<@!{m.id}>", "")
    clean = clean.strip() or "halo"

    if message.channel.id not in memory and len(memory) >= MAX_MEMORY_CHANNELS:
        memory.pop(next(iter(memory)))
    hist = memory.setdefault(message.channel.id, [])
    hist.append({"role": "user", "content": f"{message.author.display_name}: {clean}"})

    try:
        async with message.channel.typing():
            reply = await asyncio.to_thread(ask_brain, PROVIDER, API_KEY, MODEL, hist[-8:])
        if not reply:
            raise RuntimeError("jawaban kosong dari otak")
    except (urllib.error.URLError, urllib.error.HTTPError, RuntimeError, KeyError, IndexError) as e:
        detail = e.read().decode("utf-8", "replace")[:300] if isinstance(e, urllib.error.HTTPError) else str(e)
        log(f"ERROR otak ({PROVIDER}): {detail}")
        hist.pop()
        await message.reply(
            "Otak Raphael lagi gangguan sebentar — udah Raphael catat. Coba tag lagi nanti ya.",
            mention_author=False,
        )
        return

    hist.append({"role": "assistant", "content": reply})
    del hist[:-8]
    for chunk in [reply[i:i + 1900] for i in range(0, len(reply), 1900)]:
        await message.reply(chunk, mention_author=False)


if __name__ == "__main__":
    PROVIDER, API_KEY, MODEL = load_brain()
    client.run(load_token())
