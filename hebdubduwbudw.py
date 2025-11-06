# bot.py
# Auto-send movie from your channel with caption

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import os

# ===== CONFIG =====
BOT_TOKEN = os.getenv("TG_BOT_TOKEN")  # must be exported before run
CHANNEL_ID = -1002998386576  # your channel id
MESSAGE_ID = 6               # the message id of the movie post
CAPTION_TEXT = "ဘတ်မန်းကားအသစ်လေးပါ"
# ===================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """When user sends /start"""
    chat_id = update.effective_chat.id
    await update.message.reply_text("🎬 Welcome! Sending your movie now...")
    try:
        await context.bot.forward_message(
            chat_id=chat_id,
            from_chat_id=CHANNEL_ID,
            message_id=MESSAGE_ID
        )
        await context.bot.send_message(chat_id=chat_id, text=CAPTION_TEXT)
    except Exception as e:
        await update.message.reply_text("⚠️ Failed to send movie.")
        print("Error:", e)

async def handle_any(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """If user sends anything else, send movie too"""
    chat_id = update.effective_chat.id
    try:
        await context.bot.forward_message(
            chat_id=chat_id,
            from_chat_id=CHANNEL_ID,
            message_id=MESSAGE_ID
        )
        await context.bot.send_message(chat_id=chat_id, text=CAPTION_TEXT)
    except Exception as e:
        await update.message.reply_text("⚠️ Failed to send movie.")
        print("Error:", e)

def main():
    if not BOT_TOKEN:
        raise RuntimeError("Set TG_BOT_TOKEN before running!")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL, handle_any))

    print("🤖 Forward Movie Bot started... Press Ctrl+C to stop.")
    app.run_polling()

if __name__ == "__main__":
    main()
