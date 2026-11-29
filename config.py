
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-secret-change-me"
    )

    # PostgreSQL connection for Vercel + Neon
    DATABASE_URL = os.environ.get("DATABASE_URL")

    # Keep SQLite available for local development
    DATABASE = os.environ.get(
        "DATABASE",
        str(BASE_DIR / "database.db")
    )

    # Web Push / VAPID configuration
    VAPID_PRIVATE_KEY = os.environ.get(
        "VAPID_PRIVATE_KEY",
        str(BASE_DIR / "vapid_private.pem")
    )

    VAPID_PUBLIC_KEY = os.environ.get(
        "VAPID_PUBLIC_KEY",
        str(BASE_DIR / "vapid_public.txt")
    )

    VAPID_PRIVATE_KEY_CONTENT = os.environ.get(
        "VAPID_PRIVATE_KEY_CONTENT"
    )

    VAPID_PUBLIC_KEY_CONTENT = os.environ.get(
        "VAPID_PUBLIC_KEY_CONTENT"
    )

    VAPID_SUBJECT = os.environ.get(
        "VAPID_SUBJECT",
        "mailto:admin@example.com"
    )

    TIMEZONE = os.environ.get(
        "TIMEZONE",
        "Asia/Kolkata"
    )

    CRON_SECRET = os.environ.get("CRON_SECRET")
