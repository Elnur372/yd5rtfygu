from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes


TOKEN = '8422256654:AAGLeLuEUnVohrjNXIji9auaC9Fm4YIke7s'



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Напиши /photo, /website, /help или /about")


async def send_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with open("image copy.png", "rb") as photo:
        await update.message.reply_photo(photo)


async def open_website(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("https://chatgpt.com/")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        " *Доступные команды:*\n\n"
        "/start  запустить бота\n"
        "/photo  получить фото\n"
        "/website ссылка на сайт\n"
        "/help  список команд\n"
        "/about  информация о боте"
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")



async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Это учебный бот!")


app = ApplicationBuilder().token(TOKEN).build()


app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("photo", send_photo))
app.add_handler(CommandHandler("website", open_website))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("about", about))

app.run_polling()





















































































