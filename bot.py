
import os
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = os.environ.get("CHANNEL_ID", "@fxbit_ir")
IMAGE_PATH = os.environ.get("IMAGE_PATH", "fxbit_banner.png")
OWNER_ID = int(os.environ.get("OWNER_ID", "144456542"))

KEYBOARD = InlineKeyboardMarkup([
    [
        InlineKeyboardButton("✈️ تلگرام", url="https://t.me/fxbit_ir"),
        InlineKeyboardButton("📸 اینستاگرام", url="https://www.instagram.com/fxbit.ir"),
    ],
    [
        InlineKeyboardButton("🎬 آپارات", url="https://www.aparat.com/fxbit_ir"),
        InlineKeyboardButton("🔵 بله", url="https://ble.ir/fxbit_ir"),
    ],
])

CAPTION = (
    "🌐 FxBit | ما را در شبکه‌های اجتماعی دنبال کنید\n\n"
    "برای دریافت آموزش‌ها، اخبار بازار و ابزارهای معاملاتی همراه ما باشید.\n\n"
    "🚀 FxBit؛ هوشمندانه معامله کنید."
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ربات انتشار بنر FxBit فعال است.\n"
        "برای ارسال بنر دستور /post را بفرستید."
    )

async def post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("این دستور فقط برای مدیر ربات فعال است.")
        return

    if not os.path.exists(IMAGE_PATH):
        await update.message.reply_text(
            "فایل fxbit_banner.png پیدا نشد."
        )
        return

    try:
        with open(IMAGE_PATH, "rb") as photo:
            await context.bot.send_photo(
                chat_id=CHANNEL_ID,
                photo=photo,
                caption=CAPTION,
                reply_markup=KEYBOARD
            )

        await update.message.reply_text("بنر FxBit منتشر شد ✅")

    except Exception:
        logging.exception("Failed to publish")
        await update.message.reply_text(
            "خطا در ارسال. دسترسی ادمین ربات را بررسی کنید."
        )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("post", post))
    app.run_polling()

if __name__ == "__main__":
    main()
