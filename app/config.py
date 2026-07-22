from pathlib import Path
from dotenv import load_dotenv
import os


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


class Settings:

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///data/research.db"
    )

    RESEARCHER_NAME = os.getenv(
        "RESEARCHER_NAME",
        "Researcher"
    )

    SCHOLAR_ID = os.getenv("SCHOLAR_ID")

    TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

    MIN_RELEVANCE_SCORE = 0.7

    ANALYSIS_LIMIT = 20


settings = Settings()