# Vocab Bot 🇮🇩

A Telegram bot that helps you learn a language through spaced repetition.

It's one of a series of projects I'm building this year to grow my knowledge and capabilities in software engineering, and to build some discipline along the way.

## Commands

| Command | What it does | Example |
|---|---|---|
| `/add` | Add a word and its translation | `/add kucing = cat` |
| `/list` | List all the words you've added | `/list` |
| `/quiz` | Quiz you on a word that's due for review | `/quiz` → reply with the translation |

Each user has their own word list, so several people can use the same bot without seeing each other's words.

## How the learning works

The bot uses a **spaced repetition** model. Every word has a review interval:

- **Correct answer:** the interval doubles (1 → 2 → 4 → 8 days...), so words you know well show up less and less often
- **Wrong answer:** the interval is halved (never below 1 day), so words you struggle with come back sooner

`/quiz` always picks the most overdue word first.

## Running it yourself

1. Create a bot with [@BotFather](https://t.me/BotFather) on Telegram and copy its token
2. Create a `.env` file in this folder: