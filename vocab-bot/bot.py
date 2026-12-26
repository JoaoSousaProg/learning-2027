import os
import vocab_core.db as db
import scheduling
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram.ext import MessageHandler, filters

load_dotenv()  # reads .env so os.getenv can find the token


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Selamat datang! 👋")


async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lines = update.message.text.removeprefix("/add").splitlines()
    words_saved = 0
    duplicates = 0
    for line in lines:        # "/add kucing = cat" → "kucing = cat"
        if "=" not in line:
            continue
        word, translation = [part.strip() for part in line.split("=", 1)]
        if translation and word:
            if db.add_word(update.effective_user.id, word, translation):
                words_saved+=1
            else : duplicates +=1
    if words_saved == 0 and duplicates == 0:
        await update.message.reply_text("No words saved. Try like this - /add kucing = cat")
        return
    word_or_words = "word" if words_saved == 1 else "words"
    await update.message.reply_text(f"Saved {words_saved} {word_or_words} | {duplicates} skipped ✅")



async def delete(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if "current_quiz" in context.user_data:
        await update.message.reply_text("Please finish your quiz before deleting a word")
        return
    word = " ".join(context.args)
    if not word:
        await update.message.reply_text("No word inserted - Try /delete kucing")
        return
    if db.delete_word(update.effective_user.id,word) == 1:
        await update.message.reply_text(f"Deleted word {word} ✅")
        return
    await update.message.reply_text(f"{word} has not been found")
    


async def list_words(update: Update, context: ContextTypes.DEFAULT_TYPE):
    words = db.get_words(update.effective_user.id)
    reply = ""
    if not words:
        await update.message.reply_text("No words to lookup! Try adding some :)")
        return                     
    for item in words:
        reply += f"{item["word"]} = {item["translation"]}\n"
    await update.message.reply_text(f"WORD LIST: \n{reply}")

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await ask_next_word(update,context)

async def rquiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await ask_next_word(update,context,True)

    
async def check_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word_info =context.user_data.pop("current_quiz",None)
    if word_info is None:
         await update.message.reply_text("No open quiz! Use /quiz or /rquiz to open one")
         return
    word_id, answer, interval, reversed = word_info
    if update.message.text.strip().lower() == answer.strip().lower():
         db.update_word(word_id,scheduling.next_interval(interval,True))
         await update.message.reply_text("Correct!")
         await ask_next_word(update,context,reversed)
         return
    db.update_word(word_id,scheduling.next_interval(interval,False))
    await update.message.reply_text(f"Incorrect :(.. The correct answer is '{answer}'")
    await ask_next_word(update,context,reversed)

async def ask_next_word(update: Update, context: ContextTypes.DEFAULT_TYPE, reverse=False):
    due_word = db.get_due_word(update.effective_user.id)
    if due_word is None:
        await update.message.reply_text("All done! :)")
        return
    word_id , word, translation, interval = due_word
    if not reverse:
        context.user_data["current_quiz"] = (word_id,translation,interval,reverse)
        await update.message.reply_text(f"What does {word} mean?")
        return
    context.user_data["current_quiz"] = (word_id,word,interval,reverse)
    await update.message.reply_text(f"What is the translation for {translation}?")

async def stop_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word = context.user_data.pop("current_quiz",None)
    if word is None:
         await update.message.reply_text("No quiz ongoing")
         return
    await update.message.reply_text("Quiz stopped")

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    total = db.count_words(update.effective_user.id)
    due = db.count_due_words(update.effective_user.id)
    await update.message.reply_text(f"📚 {total} words · ⏰ {due} due today")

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
app.add_handler(CommandHandler("rquiz", rquiz))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("delete", delete))
app.add_handler(CommandHandler("stats", stats))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer))
app.run_polling()