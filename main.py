import os
import replicate
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")
replicate.client.api_token = REPLICATE_API_TOKEN

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بك في Anilyzerbot ✨\nأرسل لي أي صورة وسأحولها لأنمي.")

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("جارٍ التحويل... انتظر 20 ثانية ⏳")
    try:
        photo = update.message.photo[-1]
        file = await context.bot.get_file(photo.file_id)
        file_url = file.file_path

        output = replicate.run(
            "tencentarc/photomaker:ddfc2b08d209f9fa8c1eca6927128a64a0b2a1a4f5a0d2b4c7e9f8a6b5d4c3e2",
            input={
                "input_image": file_url,
                "prompt": "anime style, studio ghibli, highly detailed",
                "num_outputs": 1
            }
        )
        await msg.delete()
        await update.message.reply_photo(output[0])
    except Exception as e:
        await msg.edit_text(f"خطأ: {e}")

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.run_polling()

if __name__ == "__main__":
    main()
