import os
import db
import scheduling
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram.ext import MessageHandler, filters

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

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await ask_next_word(update,context)


    
async def check_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word_info =context.user_data.pop("current_quiz",None)
    if word_info is None:
         await update.message.reply_text("No open quiz! Use /quiz to open one")
         return
    word_id, translation, interval = word_info
    if update.message.text.strip().lower() == translation.strip().lower():
         db.update_word(word_id,scheduling.next_interval(interval,True))
         await update.message.reply_text("Correct!")
         await ask_next_word(update,context)
         return
    db.update_word(word_id,scheduling.next_interval(interval,False))
    await update.message.reply_text("Incorrect :(.. The correct translation is '" + translation + "'")
    await ask_next_word(update,context)

async def ask_next_word(update: Update, context: ContextTypes.DEFAULT_TYPE):
    due_word = db.get_due_word(update.effective_user.id)
    if due_word is None:
        await update.message.reply_text("All done! :)")
        return
    word_id , word, translation, interval = due_word
    context.user_data["current_quiz"] = (word_id,translation,interval)
    await update.message.reply_text("What does "+ word + " mean?")

async def stop_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word = context.user_data.pop("current_quiz",None)
    if word is None:
         await update.message.reply_text("No quiz ongoing")
         return
    await update.message.reply_text("Quiz stopped")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_msg = "Here's what I can do:\n/add word = translation – save a new word\n/list – see all your words\n/quiz – practise your due words\n/stop – stop the current quiz"
    await update.message.reply_text(help_msg)

db.create_tables()
app = ApplicationBuilder().token(os.getenv("TELEGRAM_TOKEN")).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("add", add))
app.add_handler(CommandHandler("list", list_words))
app.add_handler(CommandHandler("stop", stop_quiz))
app.add_handler(CommandHandler("quiz", quiz))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer))
app.run_polling()