from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = 8995280482:AAGCL2oRXCELgMrrCQTPKfw7skZ8ctsgW-c

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Welcome!\nXAU/USD AI Signal Bot is running."
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
