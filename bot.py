import os
import json
import random
import string
import threading
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
FILE = "keys.json"

# Load kunci yang sudah simpan
if os.path.exists(FILE):
    try:
        with open(FILE, "r") as f:
            KEYS = json.load(f)
    except:
        KEYS = {}
else:
    KEYS = {}

def save_keys():
    try:
        with open(FILE, "w") as f:
            json.dump(KEYS, f)
    except:
        pass

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running")
    def log_message(self, *args):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("CROZXXX BOT ON ✅\nGuna /gen <id> <jumlah> <hari>\nContoh: /gen 888999 1 30\n\nCek kunci: /check <kunci>\nContoh: /check CROZXXX-888999-ABC123")

async def gen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 2:
        await update.message.reply_text("Cara guna: /gen <id> <jumlah> <hari>\nContoh: /gen 888999 1 30")
        return
    prefix = context.args[0]
    try:
        jumlah = int(context.args[1])
    except:
        jumlah = 1
    try:
        hari = int(context.args[2]) if len(context.args) >= 3 else 30
    except:
        hari = 30

    expired = datetime.now() + timedelta(days=hari)
    expired_str = expired.strftime("%d %b %Y")

    keys = []
    secret = int(os.environ.get("SECRET_CODE", "0"))
    for _ in range(jumlah):
        date_str = expired.strftime("%Y%m%d")
        hash_val = (int(prefix) + expired.year*3 + expired.month*7 + expired.day*11 + secret) % 10000
        key = f"CROZXXX-{prefix}-{date_str}-{hash_val}"
        KEYS[key] = {"id": prefix, "expired": expired_str, "expired_ts": expired.timestamp(), "hari": hari}
        keys.append(f"{key} | Exp: {expired_str}")
    save_keys()

    header = f"ID: {prefix}\nExpired: {expired_str} ({hari} hari)\n\n"
    await update.message.reply_text(header + "\n".join(keys))

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 1:
        await update.message.reply_text("Cara guna: /check <kunci>\nContoh: /check CROZXXX-888999-ABC123")
        return
    key = context.args[0].strip()
    data = KEYS.get(key)
    if not data:
        await update.message.reply_text(f"❌ Kunci tidak dijumpai:\n{key}\n\nMungkin salah taip atau kunci lama sebelum update check.")
        return
    now = datetime.now().timestamp()
    baki = int((data["expired_ts"] - now) / 86400)
    if now > data["expired_ts"]:
        await update.message.reply_text(f"❌ Kunci SUDAH EXPIRED\n\nKunci: {key}\nID: {data['id']}\nExpired: {data['expired']}")
    else:
        if baki < 0:
            baki = 0
        await update.message.reply_text(f"✅ Kunci MASIH HIDUP\n\nKunci: {key}\nID: {data['id']}\nExpired: {data['expired']}\nBaki: {baki} hari lagi")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("gen", gen))
app.add_handler(CommandHandler("check", check))
print("Bot is running...")
threading.Thread(target=keep_alive, daemon=True).start()
import asyncio
asyncio.set_event_loop(asyncio.new_event_loop())
app.run_polling()
