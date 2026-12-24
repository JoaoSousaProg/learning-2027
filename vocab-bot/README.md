# Vocab Bot 🇮🇩

A Telegram bot for learning vocabulary with **spaced repetition**. Add words, get quizzed, and the bot decides when you should see each word again.

Built to learn Indonesian, but it works for any language.

## Commands

| Command | What it does |
|---|---|
| `/start` | Welcome message |
| `/add word = translation` | Save a word (see bulk add below) |
| `/list` | Show all your words |
| `/quiz` | Start a quiz with the words that are due today |
| `/stop` | Stop the current quiz |
| `/delete word` | Delete a word from your list |
| `/stats` | Show how many words you have and how many are due today |
| `/help` | Show the list of commands |

### Adding words

One word:
```
/add kucing = cat
```

Several words at once, one per line:
```
/add
kucing = cat
anjing = dog
selamat pagi = good morning
```

- Lines without `=`, or with an empty word or translation, are ignored.
- Words you already have are skipped (no duplicates per user).
- The bot replies with how many words were saved and how many were skipped.

### Quizzing

`/quiz` asks you the meaning of a word that is due. Type your answer as a normal message. The bot tells you if you were right and moves straight on to the next due word, until there are none left or you send `/stop`.

Answers are compared ignoring capital letters and extra spaces.

You can't delete words while a quiz is running. Finish the quiz or use `/stop` first.

## How spaced repetition works

Every word has an **interval** (in days) and a **due date**.

- ✅ **Correct answer:** the interval doubles (1 → 2 → 4 → 8 days…)
- ❌ **Wrong answer:** the interval is halved, with a minimum of 1 day

The new due date is today plus the interval. Words you know well show up less and less often; words you struggle with come back soon.

## Tech

- Python 3.13, managed with [uv](https://docs.astral.sh/uv/)
- [python-telegram-bot](https://python-telegram-bot.org/) (async)
- SQLite for storage (`UNIQUE (user_id, word)` prevents duplicates)
- pytest for tests

## Project structure

```
vocab-bot/
├── bot.py               # Telegram handlers and app setup
├── db.py                # SQLite queries
├── scheduling.py        # Spaced repetition rule
├── test_scheduling.py   # Tests for the scheduling rule
├── pyproject.toml
└── .env                 # Your bot token (not committed)
```

## Setup

1. Create a bot with [@BotFather](https://t.me/BotFather) on Telegram and copy the token.
2. Create a `.env` file in this folder:
   ```
   TELEGRAM_TOKEN=your-token-here
   ```
3. Install dependencies and run the bot:
   ```bash
   uv sync
   uv run bot.py
   ```

The database file `vocab.db` is created automatically on first run.

## Tests

```bash
uv run pytest
```

## Coming next

- 🤖 AI features: example sentences for each word, and smarter grading that accepts synonyms
- 🔁 Reverse quiz (translation → word)
- ⏰ Daily reminders when words are due
- ☁️ Deploy the bot to run 24/7
- 🐘 Move from SQLite to PostgreSQL