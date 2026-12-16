import os
import random
import string
import threading
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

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
    await update.message.reply_text("CROZXXX BOT ON ✅\nGuna /gen <id> <jumlah> <hari>\nContoh: /gen 888999 1 30")

async def gen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 2:
        await update.message.reply_text("Cara guna: /gen <id> <jumlah> <hari>\nContoh: /gen 888999 1 30")
        return
    prefix = context.args[0]
    try:
        jumlah = int(context.args[1])
    except:
        jumlah = 1
    # Hari - kalau kau tidak taip, auto 30 hari
    try:
        hari = int(context.args[2]) if len(context.args) >= 3 else 30
    except:
        hari = 30

    expired = datetime.now() + timedelta(days=hari)
    expired_str = expired.strftime("%d %b %Y")

    keys = []
    for _ in range(jumlah):
        rand = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
        keys.append(f"CROZXXX-{prefix}-{rand} | Exp: {expired_str}")

    header = f"ID: {prefix}\nExpired: {expired_str} ({hari} hari)\n\n"
    await update.message.reply_text(header + "\n".join(keys))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("gen", gen))
print("Bot is running...")
threading.Thread(target=keep_alive, daemon=True).start()
import asyncio
asyncio.set_event_loop(asyncio.new_event_loop())
app.run_polling()
