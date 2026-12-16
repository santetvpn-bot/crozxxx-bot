import os
import random
import string
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("CROZXXX BOT ON ✅\nGuna /gen <id> <jumlah>")

async def gen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 2:
        await update.message.reply_text("Cara guna: /gen 888999 1")
        return
    prefix = context.args[0]
    try:
        jumlah = int(context.args[1])
    except:
        jumlah = 1
    keys = []
    for _ in range(jumlah):
        rand = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
        keys.append(f"CROZXXX-{prefix}-{rand}")
    await update.message.reply_text("\n".join(keys))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("gen", gen))
print("Bot is running...")
app.run_polling()
