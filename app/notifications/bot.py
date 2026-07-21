from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from app.database import get_top_papers
from app.notifications.formatter import format_report


def prepare_report(limit):

    papers = get_top_papers(limit=limit)

    analyses = []

    for paper in papers:

        analyses.append(
            {
                "paper": {
                    "title": paper["title"],
                    "authors": paper["authors"],
                    "url": paper["url"],
                    "abstract": paper["abstract"]
                },
                "analysis": paper["analysis"]
            }
        )

    return format_report(analyses)


async def top(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # default value
    limit = 5

    # if user writes /top 20
    if context.args:
        try:
            limit = int(context.args[0])
        except ValueError:
            await update.message.reply_text(
                "Usage: /top <number>\nExample: /top 20"
            )
            return

    # avoid huge requests
    if limit > 50:
        limit = 50

    papers = get_top_papers(limit=limit)

    if not papers:
        await update.message.reply_text(
            "No analyzed papers available."
        )
        return

    analyses = []

    for paper in papers:
        analyses.append(
            {
                "paper": {
                    "title": paper["title"],
                    "authors": paper["authors"],
                    "url": paper["url"],
                    "abstract": paper["abstract"]
                },
                "analysis": paper["analysis"]
            }
        )

    messages = format_report(analyses)

    for msg in messages:
        await update.message.reply_text(
            msg,
            disable_web_page_preview=False
        )



async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        """
📚 Research Agent Commands

/top <number>
Show the top N ranked papers

Examples:
/top 10
/top 20
/top 50
"""
    )


def start_bot(token):

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("top", top))
    app.add_handler(CommandHandler("help", help_command))

    app.run_polling()