"""Runtime configuration. Never put account credentials in committed files."""
import os
from os import getenv
from dotenv import load_dotenv

load_dotenv("local.env", override=False)
load_dotenv(".env", override=False)


def _integer(name, default=0):
    raw = getenv(name, "").strip()
    try:
        return int(raw) if raw else default
    except ValueError:
        raise ValueError(f"{name} must be an integer") from None


API_ID = _integer("API_ID")
API_HASH = getenv("API_HASH", "").strip()
try:
    SUDO_USERS = list(dict.fromkeys(int(x) for x in getenv("SUDO_USERS", "").replace(",", " ").split()))
except ValueError:
    raise ValueError("SUDO_USERS must contain numeric Telegram user IDs") from None
OWNER_ID = _integer("OWNER_ID")
MONGO_URL = getenv("MONGO_URL", "").strip()
BOT_TOKEN = getenv("BOT_TOKEN", "").strip()
ALIVE_PIC = getenv("ALIVE_PIC", "https://files.catbox.moe/jr5yta.jpg")
ALIVE_TEXT = getenv("ALIVE_TEXT")
PM_LOGGER = _integer("PM_LOGGER", None)
LOG_GROUP = _integer("LOG_GROUP", None)
GIT_TOKEN = getenv("GIT_TOKEN")
REPO_URL = getenv("REPO_URL", "https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT")
BRANCH = getenv("BRANCH", "main")

STRING_SESSION1 = getenv("STRING_SESSION1", "").strip()
STRING_SESSION2 = getenv("STRING_SESSION2", "").strip()
STRING_SESSION3 = getenv("STRING_SESSION3", "").strip()
STRING_SESSION4 = getenv("STRING_SESSION4", "").strip()
STRING_SESSION5 = getenv("STRING_SESSION5", "").strip()
STRING_SESSION6 = getenv("STRING_SESSION6", "").strip()
STRING_SESSION7 = getenv("STRING_SESSION7", "").strip()
STRING_SESSION8 = getenv("STRING_SESSION8", "").strip()
STRING_SESSION9 = getenv("STRING_SESSION9", "").strip()
STRING_SESSION10 = getenv("STRING_SESSION10", "").strip()
SESSION_STRINGS = [globals()[f"STRING_SESSION{i}"] for i in range(1, 11)]


def validate():
    missing = [name for name in ("API_ID", "API_HASH", "OWNER_ID", "BOT_TOKEN") if not globals()[name]]
    if not any(SESSION_STRINGS):
        missing.append("STRING_SESSION1 (or another personal session)")
    if missing:
        raise ValueError("Missing required settings: " + ", ".join(missing))
    if API_ID <= 0 or OWNER_ID <= 0:
        raise ValueError("API_ID and OWNER_ID must be positive integers.")
