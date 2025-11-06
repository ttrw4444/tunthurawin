# forward_movie_bot.py
# Telegram Bot to forward movies by keyword
# Version: stable final build

import os
import json
from typing import Dict, Any
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# ---------------- CONFIG ----------------
BOT_TOKEN = os.getenv("TG_BOT_TOKEN")  # Your bot token
ADMIN_ID = 5262389495  # your ID
MAPPING_FILE = "forward_map.json"

CHANNEL_USERNAME = "@habahaak"  # your channel username
REQUIRE_SUBSCRIBE = True  # require users to join channel
# ----------------------------------------

# Default movie keyword mapping
default_map = {
    "ppp-e-153": {
        "type": "forward",
        "from_chat_id": -1002998386576,
        "message_id": 6
    }
}


# ---------------- FILE HANDLING ----------------
def load_map() -> Dict[str, Dict[str, Any]]:
    if os.path.exists(MAPPING_FILE):
        with open(MAPPING_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    with open(MAPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(default_map, f, indent=2, ensure_ascii=False)
    return default_map.copy()


def save_map(m: Dict[str, Dict[str, Any]]):
    with open(MAPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(m, f, indent=2, ensure_ascii=False)


mappings = load_map()


# ---------------- HELPERS ----------------
async def is_member_of_channel(context: ContextTypes.DEFAULT_TYPE, user_id: int) -> bool:
    if not REQUIRE_SUBSCRIBE or not CHANNEL_USERNAME:
        return True
    try:
        member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ("member", "creator", "administrator")
    except Exception as e:
        print("Membership check error:", e)
        return False


# ---------------- COMMANDS ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎬 Welcome to Movie Bot!\n\n"
        "Send a movie code like: ppp-e-153\n"
        "If you’re not subscribed, please join our channel first:\n"
        f"{CHANNEL_USERNAME}\n\n"
        "👮 Admin can use /add <keyword> (reply to a forwarded post)\n"
        "to save new movies."
    )
    await update.message.reply_text(text)


async def list_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not mappings:
        await update.message.reply_text("No movies stored yet.")
        return
    keys = sorted(mappings.keys())
    await update.message.reply_text("🎞 Available movie codes:\n" + "\n".join(keys[:200]))


async def add_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not user or user.id != ADMIN_ID:
        await update.message.reply_text("❌ You’re not authorized.")
        return

    if not update.message.reply_to_message:
        await update.message.reply_text("Reply to a forwarded channel post or file and use:\n/add <keyword>")
        return

    if not context.args:
        await update.message.reply_text("Usage: /add <keyword>")
        return

    keyword = " ".join(context.args).strip().lower()
    target = update.message.reply_to_message

    fchat = getattr(target, "forward_from_chat", None)
    fmsg_id = getattr(target, "forward_from_message_id", None)

    # Case 1: forwarded from channel
    if fchat and fmsg_id:
        mappings[keyword] = {"type": "forward", "from_chat_id": fchat.id, "message_id": fmsg_id}
        save_map(mappings)
        await update.message.reply_text(f"✅ Saved '{keyword}' → from chat {fchat.id} message {fmsg_id}")
        return

    # Case 2: direct file
    if target.video:
        mappings[keyword] = {"type": "file", "file_id": target.video.file_id, "file_type": "video"}
    elif target.document:
        mappings[keyword] = {"type": "file", "file_id": target.document.file_id, "file_type": "document"}
    elif target.photo:
        mappings[keyword] = {"type": "file", "file_id": target.photo[-1].file_id, "file_type": "photo"}
    elif target.audio:
        mappings[keyword] = {"type": "file", "file_id": target.audio.file_id, "file_type": "audio"}
    else:
        await update.message.reply_text("Could not save — please reply to a forwarded message or file.")
        return

    save_map(mappings)
    await update.message.reply_text(f"✅ Saved file for keyword '{keyword}'.")


# ---------------- MESSAGE HANDLING ----------------
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()

    if text in mappings:
        entry = mappings[text]
        if REQUIRE_SUBSCRIBE and not await is_member_of_channel(context, update.effective_user.id):
            await update.message.reply_text(f"❌ Join our channel first: {CHANNEL_USERNAME}")
            return
        await send_entry(update, context, entry)
        return

    await update.message.reply_text("❌ Movie not found. Ask admin or check /list")


async def send_entry(update: Update, context: ContextTypes.DEFAULT_TYPE, entry: Dict[str, Any]):
    chat_id = update.effective_chat.id
    try:
        if entry["type"] == "forward":
            await context.bot.forward_message(
                chat_id=chat_id,
                from_chat_id=entry["from_chat_id"],
                message_id=entry["message_id"]
            )
        elif entry["type"] == "file":
            ftype = entry.get("file_type", "document")
            fid = entry["file_id"]
            if ftype == "video":
                await context.bot.send_video(chat_id=chat_id, video=fid)
            elif ftype == "photo":
                await context.bot.send_photo(chat_id=chat_id, photo=fid)
            elif ftype == "audio":
                await context.bot.send_audio(chat_id=chat_id, audio=fid)
            else:
                await context.bot.send_document(chat_id=chat_id, document=fid)
    except Exception as e:
        print("Send error:", e)
        await update.message.reply_text("⚠️ Failed to send/forward the post.")


# ---------------- MAIN ----------------
def main():
    if not BOT_TOKEN:
        raise RuntimeError("Set TG_BOT_TOKEN before running!")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("list", list_command))
    app.add_handler(CommandHandler("add", add_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    print("🤖 Forward Movie Bot started... Press Ctrl+C to stop.")
    app.run_polling()


if __name__ == "__main__":
    main()
