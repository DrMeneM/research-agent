import os
from app.config import settings
from app.notifications.bot import start_bot

TOKEN = os.getenv("TELEGRAM_TOKEN")

start_bot(TOKEN) 
