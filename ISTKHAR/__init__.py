import time
from datetime import datetime

from pyrogram import Client
from config import API_ID, API_HASH, SUDO_USERS, OWNER_ID, BOT_TOKEN, SESSION_STRINGS, MONGO_URL
from ISTKHAR.personal_plugins import personal_plugins

StartTime = time.time()
START_TIME = datetime.now()
CMD_HELP = {}
SUDO_USER = SUDO_USERS
clients = []
ids = []

if OWNER_ID and OWNER_ID not in SUDO_USERS:
    SUDO_USERS.append(OWNER_ID)

# The companion bot serves only its explicitly registered UI handlers.
app = Client(
    name="app",
    api_id=API_ID or None,
    api_hash=API_HASH or None,
    bot_token=BOT_TOKEN or None,
    in_memory=True,
)

for i, session in enumerate(SESSION_STRINGS, start=1):
    if session:
        clients.append(Client(
            name=f"personal_{i}",
            api_id=API_ID or None,
            api_hash=API_HASH or None,
            session_string=session,
            plugins=personal_plugins(bool(MONGO_URL)),
            in_memory=True,
        ))
