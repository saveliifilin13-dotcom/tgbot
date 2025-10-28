import random
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from dotenv import load_dotenv

# 🔹 загружаем токен из .env
load_dotenv()
TOKEN = os.getenv("TOKEN")

FILINS = [
    "мудрый филин 🦉📚",
    "весёлый филин-оптимист 😄🌿",
    "сонный филин-засоня 😴🌙",
    "голодный филин-охотник 🍗👀",
    "загадочный филин-философ 🤔🌌",
    "деловой филин в очках 🧠💼",
    "танцующий филин 💃🕺",
    "филин-интроверт, который просто наблюдает 👁️‍🗨️",
    "филин-эксперт по кофе ☕🦉",
    "филин-супергерой 🦸‍♂️🦉"
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я филин-бот 🦉\n"
        "Напиши /filin — и я скажу, какой ты филин сегодня!"
    )

async def filin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    filin_type = random.choice(FILINS)
    await update.message.reply_text(f"Сегодня ты — {filin_type}!")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("filin", filin))
    print("Бот запущен... 🦉")
    app.run_polling()
