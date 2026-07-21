from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from app.database import get_top_papers
from app.notifications.formatter import format_report


async def extended(update: Update, context: ContextTypes.DEFAULT_TYPE):

    papers = get_top_papers(limit=10)

    messages = format_report(papers)

    for msg in messages:
        await update.message.reply_text(msg)


def start_bot(token):

    app = Application.builder().token(token).build()

    app.add_handler(
        CommandHandler(
            "extended",
            extended
        )
    )

    app.run_polling()