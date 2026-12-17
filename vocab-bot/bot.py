import os
import db

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()  # reads .env so os.getenv can find the token


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Selamat datang! 👋")


async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args)          # "/add kucing = cat" → "kucing = cat"
    if "=" not in text:
        await update.message.reply_text("Use it like this: /add kucing = cat")
        return
    word, translation = [part.strip() for part in text.split("=", 1)]
    db.add_word(update.effective_user.id, word, translation)
    await update.message.reply_text(f"Saved: {word} = {translation} ✅")


async def list_words(update: Update, context: ContextTypes.DEFAULT_TYPE):
    words = db.get_words(update.effective_user.id)
    reply = ""
    if not words:
        await update.message.reply_text("No words to lookup! Try adding some :)")
        return                     
    for word , translation in words:
        reply += word + " = " + translation + "\n"
    await update.message.reply_text(f"WORD LIST: \n" + reply)
    




db.create_tables()
app = ApplicationBuilder().token(os.getenv("TELEGRAM_TOKEN")).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("add", add))
app.add_handler(CommandHandler("list", list_words))
app.run_polling()