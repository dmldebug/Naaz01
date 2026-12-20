import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["9032693735:AAFwXRTCJaF_ZtdwD_Cp1hrIg54-cwfRpOI"]
CHANNEL_LINK = os.environ["https://t.me/tradernaaz01_bot"]

MESSAGE = "Namaste!  Trader Naaz ke official bot mein swagaat hai.\n\nNeeche Join Now button dabakar hamare Telegram channel se judein."


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("Join Now", url=CHANNEL_LINK)]]
    await update.message.reply_text(
        MESSAGE,
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
